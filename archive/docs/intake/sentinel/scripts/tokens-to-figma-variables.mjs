#!/usr/bin/env node
/**
 * tokens-to-figma-variables.mjs — emit Figma Variables JSON from tokens.json.
 *
 * Usage:
 *   node scripts/tokens-to-figma-variables.mjs  tokens/tokens.json  > figma-import.json
 *   node scripts/tokens-to-figma-variables.mjs  tokens/tokens.figma.json -o figma-import.json
 *
 * Output matches the shape the Tokens Studio plugin imports natively:
 *   { "Color": { "ink": { value: "#0E1116", type: "color" }, ... },
 *     "Type":  { "font-sans": { value: "...", type: "fontFamilies" }, ... } }
 *
 * This shape is also what the Figma Variables panel's "Import" action
 * accepts. If your input is already tokens.figma.json it's passed through
 * into the Tokens Studio shape; if it's the flat tokens.json the keys are
 * split into Color / Type collections by value heuristics.
 *
 * Zero dependencies — Node 18+ stdlib only.
 */

import { readFile, writeFile, mkdir } from "node:fs/promises";
import { dirname, resolve } from "node:path";
import process from "node:process";

const FONT_KEYS = new Set(["--font-sans", "--font-serif", "--mono", "--font-mono"]);
const HEX_RE = /^#[0-9A-Fa-f]{3,8}$/;

function classify(key, value) {
  if (FONT_KEYS.has(key)) return "fontFamilies";
  if (typeof value === "string" && HEX_RE.test(value)) return "color";
  if (typeof value === "number" || /^-?\d+(\.\d+)?(px|rem|em|%)?$/.test(value)) return "dimension";
  return "other";
}

function fromFlat(tokens) {
  const out = { Color: {}, Type: {}, Other: {} };
  for (const [k, v] of Object.entries(tokens)) {
    if (k === "_meta" || v == null) continue;
    const name = k.replace(/^--/, "");
    const kind = classify(k, v);
    const entry = { value: String(v), type: kind };
    if (kind === "color") out.Color[name] = entry;
    else if (kind === "fontFamilies") out.Type[name] = entry;
    else out.Other[name] = entry;
  }
  // Drop empty collections for cleanliness.
  for (const k of Object.keys(out)) {
    if (!Object.keys(out[k]).length) delete out[k];
  }
  return out;
}

function fromFigmaShape(json) {
  const out = {};
  for (const col of json.collections || []) {
    const collection = (out[col.name] = {});
    const mode = col.modes?.[0] || "Default";
    const typeMap = { COLOR: "color", STRING: "fontFamilies", FLOAT: "dimension", BOOLEAN: "boolean" };
    for (const v of col.variables || []) {
      const val = v.values?.[mode];
      if (val == null) continue;
      collection[v.name] = { value: String(val), type: typeMap[v.type] || "other" };
    }
  }
  return out;
}

function parseArgs(argv) {
  const opts = { input: null, out: null, help: false };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "-o" || a === "--out") opts.out = argv[++i];
    else if (a === "-h" || a === "--help") opts.help = true;
    else if (!opts.input) opts.input = a;
  }
  return opts;
}

async function main() {
  const opts = parseArgs(process.argv.slice(2));
  if (opts.help || !opts.input) {
    process.stderr.write("Usage: tokens-to-figma-variables.mjs <tokens.json> [-o out.json]\n");
    process.exit(opts.help ? 0 : 2);
  }
  const raw = await readFile(resolve(opts.input), "utf8");
  const json = JSON.parse(raw);
  const output = Array.isArray(json.collections) ? fromFigmaShape(json) : fromFlat(json);
  const blob = JSON.stringify(output, null, 2) + "\n";
  if (opts.out) {
    const p = resolve(opts.out);
    await mkdir(dirname(p), { recursive: true });
    await writeFile(p, blob, "utf8");
    process.stderr.write(`wrote ${opts.out}\n`);
  } else {
    process.stdout.write(blob);
  }
}

main().catch((e) => {
  process.stderr.write(`error: ${e.message}\n`);
  process.exit(1);
});
