#!/usr/bin/env node
/**
 * figma-variables-to-tokens.mjs — normalize a Figma Variables export
 * into tokens.figma.json.
 *
 * Usage:
 *   node scripts/figma-variables-to-tokens.mjs  figma-export.json  > tokens/tokens.figma.json
 *   node scripts/figma-variables-to-tokens.mjs  figma-export.json  -o tokens/tokens.figma.json
 *
 * Accepts two input shapes:
 *
 *   (a) Figma REST API GET /v1/files/:key/variables/local response —
 *       { meta: { variables: {...}, variableCollections: {...} } }
 *
 *   (b) Tokens Studio export — a flat { "group/name": { value, type } } map
 *       or nested { group: { name: { value, type } } }.
 *
 * Outputs a shape matching tokens/tokens.figma.json (see tokens/README.md).
 * This file is NOT consumed by <deck-stage> directly; merge it with
 * scripts/merge-tokens.mjs into a deck-consumable tokens.json.
 *
 * Zero dependencies — Node 18+ stdlib only.
 */

import { readFile, writeFile, mkdir } from "node:fs/promises";
import { dirname, resolve } from "node:path";
import process from "node:process";

// ── arg parse ─────────────────────────────────────────────────────────
function parseArgs(argv) {
  const args = { input: null, out: null };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "-o" || a === "--out") args.out = argv[++i];
    else if (a === "-h" || a === "--help") args.help = true;
    else if (!args.input) args.input = a;
  }
  return args;
}

// ── Figma REST shape ──────────────────────────────────────────────────
// The REST response nests:
//   meta.variableCollections[<id>] = { name, modes: [{modeId,name}], ... }
//   meta.variables[<id>] = { name, resolvedType, valuesByMode: {<modeId>: value}, variableCollectionId }
// Values are { r,g,b,a } floats for COLOR, numbers for FLOAT, strings for STRING, bools for BOOLEAN.

function rgbToHex({ r, g, b, a = 1 }) {
  const c = (n) => Math.round(Math.max(0, Math.min(1, n)) * 255).toString(16).padStart(2, "0");
  const hex = `#${c(r)}${c(g)}${c(b)}`.toUpperCase();
  if (a < 1) {
    const ahex = Math.round(a * 255).toString(16).padStart(2, "0").toUpperCase();
    return hex + ahex;
  }
  return hex;
}

function serializeValue(resolvedType, v) {
  if (v == null) return null;
  // Variable alias: { type: "VARIABLE_ALIAS", id: "..." } — emit as a ref string.
  if (typeof v === "object" && v.type === "VARIABLE_ALIAS") return `@${v.id}`;
  if (resolvedType === "COLOR") return typeof v === "object" ? rgbToHex(v) : String(v);
  if (resolvedType === "FLOAT") return typeof v === "number" ? v : Number(v);
  if (resolvedType === "BOOLEAN") return Boolean(v);
  return String(v); // STRING and fallback
}

function fromFigmaRest(json) {
  const meta = json.meta || json;
  const collections = meta.variableCollections || {};
  const variables = meta.variables || {};
  const out = [];
  for (const col of Object.values(collections)) {
    const modeNames = (col.modes || []).map((m) => m.name);
    const modeById = Object.fromEntries((col.modes || []).map((m) => [m.modeId, m.name]));
    const vars = Object.values(variables)
      .filter((v) => v.variableCollectionId === col.id)
      .map((v) => {
        const values = {};
        for (const [modeId, raw] of Object.entries(v.valuesByMode || {})) {
          const modeName = modeById[modeId] || modeId;
          values[modeName] = serializeValue(v.resolvedType, raw);
        }
        return { name: v.name, type: v.resolvedType, values };
      });
    out.push({ name: col.name, modes: modeNames, variables: vars });
  }
  return out;
}

// ── Tokens Studio shape ───────────────────────────────────────────────
// Looks like either:
//   { "color/accent": { "value": "#D97757", "type": "color" }, ... }
// or nested:
//   { color: { accent: { value: "#D97757", type: "color" } } }
// A single mode is assumed — Tokens Studio uses separate "sets" per mode.

function looksLikeTokensStudio(json) {
  if (!json || typeof json !== "object") return false;
  if (json.meta && json.meta.variables) return false; // it's REST
  // Any leaf with both "value" and "type" is a strong signal.
  let hit = false;
  const walk = (o, depth) => {
    if (hit || !o || typeof o !== "object" || depth > 6) return;
    if ("value" in o && "type" in o && typeof o.value !== "object") { hit = true; return; }
    for (const v of Object.values(o)) walk(v, depth + 1);
  };
  walk(json, 0);
  return hit;
}

const STUDIO_TYPE_MAP = {
  color: "COLOR",
  fontFamilies: "STRING",
  fontWeights: "STRING",
  fontSizes: "FLOAT",
  lineHeights: "FLOAT",
  letterSpacing: "FLOAT",
  dimension: "FLOAT",
  spacing: "FLOAT",
  borderRadius: "FLOAT",
  borderWidth: "FLOAT",
  opacity: "FLOAT",
  boolean: "BOOLEAN",
  text: "STRING",
  string: "STRING",
};

function fromTokensStudio(json) {
  // Flatten nested paths to "group/name" keys, then split into collections
  // by the first path segment.
  const flat = {};
  const walk = (o, path) => {
    if (!o || typeof o !== "object") return;
    if ("value" in o && "type" in o && typeof o.value !== "object") {
      flat[path.join("/")] = o;
      return;
    }
    for (const [k, v] of Object.entries(o)) walk(v, [...path, k]);
  };
  walk(json, []);

  const byCollection = new Map();
  for (const [fullPath, entry] of Object.entries(flat)) {
    const [collection, ...rest] = fullPath.split("/");
    const name = rest.join("/") || collection;
    const type = STUDIO_TYPE_MAP[entry.type] || "STRING";
    const group = byCollection.get(collection) || [];
    group.push({ name, type, values: { Default: entry.value } });
    byCollection.set(collection, group);
  }
  return [...byCollection.entries()].map(([name, variables]) => ({
    name,
    modes: ["Default"],
    variables,
  }));
}

// ── main ──────────────────────────────────────────────────────────────
async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help || !args.input) {
    process.stderr.write(
      "Usage: figma-variables-to-tokens.mjs <input.json> [-o out.json]\n",
    );
    process.exit(args.help ? 0 : 2);
  }

  const raw = await readFile(resolve(args.input), "utf8");
  const json = JSON.parse(raw);

  let collections;
  if ((json.meta && (json.meta.variables || json.meta.variableCollections)) ||
      json.variableCollections) {
    collections = fromFigmaRest(json);
  } else if (looksLikeTokensStudio(json)) {
    collections = fromTokensStudio(json);
  } else {
    process.stderr.write(
      "error: could not detect input shape (expected Figma REST export or Tokens Studio JSON)\n",
    );
    process.exit(2);
  }

  const out = {
    _meta: {
      name: "Figma Variables export",
      version: "1.0.0",
      source: args.input,
      note: "Generated by scripts/figma-variables-to-tokens.mjs — Figma-idiomatic shape.",
    },
    collections,
  };

  const blob = JSON.stringify(out, null, 2) + "\n";
  if (args.out) {
    const outPath = resolve(args.out);
    await mkdir(dirname(outPath), { recursive: true });
    await writeFile(outPath, blob, "utf8");
    process.stderr.write(`wrote ${args.out}\n`);
  } else {
    process.stdout.write(blob);
  }
}

main().catch((e) => {
  process.stderr.write(`error: ${e.message}\n`);
  process.exit(1);
});
