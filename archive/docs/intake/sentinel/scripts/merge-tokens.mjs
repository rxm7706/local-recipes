#!/usr/bin/env node
/**
 * merge-tokens.mjs — merge tokens.pptx.json / tokens.figma.json / extras
 * into the flat CSS-custom-property map that <deck-stage> consumes.
 *
 * Usage:
 *   node scripts/merge-tokens.mjs  tokens/tokens.pptx.json  > tokens/tokens.json
 *   node scripts/merge-tokens.mjs  tokens/tokens.figma.json -o tokens/tokens.json
 *   node scripts/merge-tokens.mjs  tokens/tokens.pptx.json  tokens/tokens.figma.json  extras.json
 *       --figma-mode Default  --pptx-map mapping/sentinel.json
 *
 * Sources are merged left-to-right; later keys override earlier.
 *
 * Detection: each input's _meta.source + top-level keys decides its shape.
 *   - {clrScheme, fontScheme}   → PowerPoint
 *   - {collections: [...]}      → Figma variables
 *   - flat { "--k": "v" }       → already-merged, pass through
 *
 * Zero dependencies — Node 18+ stdlib only.
 */

import { readFile, writeFile, mkdir } from "node:fs/promises";
import { dirname, resolve } from "node:path";
import process from "node:process";

// ── PowerPoint → CSS mapping ──────────────────────────────────────────
//
// Mirrors the decisions documented in tokens/README.md. Tweak by passing
// --pptx-map <json> to remap the PPT color slots to CSS tokens.
const DEFAULT_PPTX_MAP = {
  "clrScheme.tx1":     "--ink",
  "clrScheme.tx2":     "--ink2",
  "clrScheme.accent5": "--muted",
  "clrScheme.accent6": "--line",
  "clrScheme.bg1":     "--bg",
  "clrScheme.bg2":     "--paper",
  "clrScheme.accent1": "--accent",
  "clrScheme.accent2": "--green",
  "clrScheme.accent3": "--red",
  "clrScheme.accent4": "--amber",
  // line2 and accent-soft have no direct PPT slot — derive or supply via extras.
  "fontScheme.majorFont.latin": "--font-serif",
  "fontScheme.minorFont.latin": "--font-sans",
};

function hexToCss(hex) {
  if (!hex) return null;
  return hex.startsWith("#") ? hex : `#${hex}`;
}

function getPath(obj, path) {
  return path.split(".").reduce((o, k) => (o == null ? o : o[k]), obj);
}

function fromPptx(json, pptxMap) {
  const out = {};
  for (const [source, cssKey] of Object.entries(pptxMap)) {
    const raw = getPath(json, source);
    if (raw == null) continue;
    // Fonts are strings; colors are 6-char hex.
    if (source.startsWith("clrScheme.")) {
      out[cssKey] = hexToCss(String(raw));
    } else {
      // Wrap font-family in a stack with sensible fallbacks.
      const face = String(raw);
      if (cssKey === "--font-sans") {
        out[cssKey] = `"${face}", -apple-system, BlinkMacSystemFont, Arial, sans-serif`;
      } else if (cssKey === "--font-serif") {
        out[cssKey] = `"${face}", Georgia, serif`;
      } else {
        out[cssKey] = face;
      }
    }
  }
  return out;
}

// ── Figma → CSS mapping ───────────────────────────────────────────────
//
// Conventions: use the `Color` and `Type` collection names (or the first
// collection of each if absent). Variable names are used as token names
// directly, prefixed with `--`.
function fromFigma(json, modeName) {
  const out = {};
  const collections = json.collections || [];
  for (const col of collections) {
    const picked = modeName && col.modes?.includes(modeName)
      ? modeName
      : (col.modes?.[0] || "Default");
    for (const v of col.variables || []) {
      const key = v.name.startsWith("--") ? v.name : `--${v.name}`;
      const val = v.values?.[picked];
      if (val == null) continue;
      // Figma COLOR values are already hex; STRING/FLOAT we stringify.
      out[key] = typeof val === "string" ? val : String(val);
    }
  }
  return out;
}

function isFlatMap(json) {
  if (!json || typeof json !== "object") return false;
  // Must have at least one key starting with `--` and no structural markers.
  if (json.clrScheme || json.collections) return false;
  return Object.keys(json).some((k) => k.startsWith("--"));
}

function detectShape(json) {
  if (!json || typeof json !== "object") return "unknown";
  if (json.clrScheme || json.fontScheme) return "pptx";
  if (Array.isArray(json.collections)) return "figma";
  if (isFlatMap(json)) return "flat";
  return "unknown";
}

function stripMeta(obj) {
  const { _meta, ...rest } = obj;
  return rest;
}

// ── arg parse ─────────────────────────────────────────────────────────
function parseArgs(argv) {
  const inputs = [];
  const opts = { out: null, figmaMode: null, pptxMapPath: null, help: false };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "-o" || a === "--out") opts.out = argv[++i];
    else if (a === "--figma-mode") opts.figmaMode = argv[++i];
    else if (a === "--pptx-map") opts.pptxMapPath = argv[++i];
    else if (a === "-h" || a === "--help") opts.help = true;
    else inputs.push(a);
  }
  return { inputs, opts };
}

// ── main ──────────────────────────────────────────────────────────────
async function main() {
  const { inputs, opts } = parseArgs(process.argv.slice(2));
  if (opts.help || inputs.length === 0) {
    process.stderr.write(
      "Usage: merge-tokens.mjs <file...> [--figma-mode NAME] [--pptx-map JSON] [-o out.json]\n",
    );
    process.exit(opts.help ? 0 : 2);
  }

  let pptxMap = DEFAULT_PPTX_MAP;
  if (opts.pptxMapPath) {
    pptxMap = JSON.parse(await readFile(resolve(opts.pptxMapPath), "utf8"));
  }

  const merged = {};
  const sources = [];
  for (const path of inputs) {
    const raw = await readFile(resolve(path), "utf8");
    const json = JSON.parse(raw);
    const shape = detectShape(json);
    let flat;
    if (shape === "pptx") flat = fromPptx(json, pptxMap);
    else if (shape === "figma") flat = fromFigma(json, opts.figmaMode);
    else if (shape === "flat") flat = stripMeta(json);
    else {
      process.stderr.write(`warn: ${path} has unknown shape, skipping\n`);
      continue;
    }
    Object.assign(merged, flat);
    sources.push({ path, shape, keys: Object.keys(flat).length });
  }

  const out = {
    _meta: {
      name: "Merged tokens",
      version: "1.0.0",
      generated_by: "scripts/merge-tokens.mjs",
      sources,
    },
    ...merged,
  };
  const blob = JSON.stringify(out, null, 2) + "\n";
  if (opts.out) {
    const p = resolve(opts.out);
    await mkdir(dirname(p), { recursive: true });
    await writeFile(p, blob, "utf8");
    process.stderr.write(`wrote ${opts.out} (${Object.keys(merged).length} tokens from ${sources.length} source(s))\n`);
  } else {
    process.stdout.write(blob);
  }
}

main().catch((e) => {
  process.stderr.write(`error: ${e.message}\n`);
  process.exit(1);
});
