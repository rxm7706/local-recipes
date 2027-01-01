#!/usr/bin/env node
// Install every BMad module for every coding agent bmad-method supports:
//   bmad-method install -m <modules> -t <agent ids> -y [flags]
// Both lists are read from the installed package (modules.yaml, agents.json),
// so they follow the packaged bmad-method version. A plain module name installs
// the module's default branch; --pinned names a release of each module instead.
// bmad-loop is skills and a program. When the bmad-loop conda package is in the
// environment, its bmad-loop-install command then brings the program to match.
import { spawnSync } from 'node:child_process'
import { existsSync, readFileSync } from 'node:fs'
import { delimiter, dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'

const pkgDir = join(dirname(fileURLToPath(import.meta.url)), '..')
const cli = join(pkgDir, 'bin', 'bmad-method.js')
const DEFAULT_MODULES = ['method', 'toolsmith', 'founder', 'creative', 'tea', 'bmad-loop']
// What --pinned installs for the modules that live outside BMAD-METHOD. The
// others are released with bmad-method, under the same version.
const PINNED = {
  tea: 'tea#v5.0.0',
  // The skills of the bmad-loop 0.13.2 program. That tag keeps them inside the
  // Python package and has no top-level skills folder, so the path is spelled out.
  'bmad-loop': 'bmad-code-org/bmad-loop/src/bmad_loop/data/skills#v0.13.2',
}

function fail(message) {
  console.error(`bmad-install-all: ${message}`)
  process.exit(1)
}

// agents.json is `{ agents: [{ id, ... }] }`. A bare array and an object keyed
// by agent id are read too, should the file change shape.
function agentIds(file) {
  let data
  try {
    data = JSON.parse(readFileSync(file, 'utf8'))
  } catch (err) {
    fail(`cannot read ${file}: ${err.message}`)
  }
  const agents = Array.isArray(data) ? data : (data?.agents ?? data)
  const ids = Array.isArray(agents)
    ? agents.map((agent) => (typeof agent === 'string' ? agent : agent?.id))
    : Object.entries(agents ?? {})
        .filter(([, agent]) => agent !== null && typeof agent === 'object')
        .map(([key, agent]) => (typeof agent.id === 'string' ? agent.id : key))
  const found = [...new Set(ids.filter((id) => typeof id === 'string' && id.trim() !== '').map((id) => id.trim()))]
  if (found.length === 0) fail(`no agent ids found in ${file}`)
  return found
}

// modules.yaml is a flat list of `- code: <id>` entries. `always` modules come
// with any install and need no naming; deprecated ones are left out. The
// wrapper has no YAML parser, so the file is read line by line, and
// DEFAULT_MODULES stands in when it is missing or yields nothing.
function moduleCodes(file) {
  let text
  try {
    text = readFileSync(file, 'utf8')
  } catch {
    return { picked: DEFAULT_MODULES, always: [] }
  }
  const modules = []
  for (const line of text.split(/\r?\n/)) {
    const entry = /^\s*-\s+code:\s*["']?([^\s"'#]+)/.exec(line)
    if (entry) modules.push({ code: entry[1], always: false, deprecated: false })
    else if (modules.length > 0 && /^\s+always:\s*true\b/.test(line)) modules.at(-1).always = true
    else if (modules.length > 0 && /^\s+deprecated:/.test(line)) modules.at(-1).deprecated = true
  }
  const picked = modules.filter((module) => !module.always && !module.deprecated).map((module) => module.code)
  return {
    picked: picked.length > 0 ? picked : DEFAULT_MODULES,
    always: modules.filter((module) => module.always).map((module) => module.code),
  }
}

// BMAD_INSTALLER_SOURCE_OVERRIDE (set by the bmad-method-skills package) makes the
// installer read BMAD-METHOD's modules from a folder. The folder is one release
// already, and a ref on the module would name a folder that does not exist.
function pinnedModule(code) {
  if (PINNED[code]) return PINNED[code]
  if (process.env.BMAD_INSTALLER_SOURCE_OVERRIDE) return code
  const { version } = JSON.parse(readFileSync(join(pkgDir, 'package.json'), 'utf8'))
  return `${code}#v${version}`
}

// Quotes an argument for display only; the child is started without a shell.
function shellWord(word) {
  return /^[\w@%+=:,./#~-]+$/.test(word) ? word : `'${word.replaceAll("'", "'\\''")}'`
}

// The value of -m or --modules, in each form bmad-method reads, or null.
function modulesGiven(words) {
  let given = null
  words.forEach((word, i) => {
    const joined = /^(?:-[yhv]*m|--modules=)(.+)$/.exec(word)
    if (joined) given = joined[1].replace(/^=/, '')
    else if (/^(?:-[yhv]*m|--modules)$/.test(word)) given = words[i + 1] ?? ''
  })
  return given
}

function onPath(name) {
  const names = process.platform === 'win32' ? [`${name}.exe`, `${name}.bat`] : [name]
  const dirs = (process.env.PATH ?? '').split(delimiter).filter(Boolean)
  return dirs.flatMap((dir) => names.map((file) => join(dir, file))).find((file) => existsSync(file))
}

const args = process.argv.slice(2)
const pinned = args.includes('--pinned')
const forwarded = args.filter((arg) => arg !== '--dry-run' && arg !== '--pinned')
const toolIds = agentIds(join(pkgDir, 'agents.json'))
const { picked, always } = moduleCodes(join(pkgDir, 'modules.yaml'))
const allModules = (pinned ? [...always, ...picked].map(pinnedModule) : picked).join(',')

if (args.includes('--help') || args.includes('-h')) {
  console.log(`bmad-install-all [--pinned] [--dry-run] [bmad-method install flags]

Installs every BMad module for every coding agent bmad-method supports. Runs:
  bmad-method install -m <modules> -t <agent ids> -y [flags]

Flags
      --pinned     Install a release of each module, not its default branch.
                   Names the modules itself, so it takes no -m. A skill
                   that the release lacks stays, if the project has it
      --dry-run    Print that command and exit without running it
  -h, --help       Show this help
Every other flag goes to bmad-method install as given, e.g. -d <path>, --copy,
--no-telemetry, --debug. A -m or -t given here replaces the list below.

When the bmad-loop conda package is in the environment, bmad-loop-install then
brings the bmad-loop program to match: the newest code of its default branch, or
the packaged release with --pinned.

Modules (${picked.length}): ${picked.join(',')}${always.length > 0 ? `\n  installed with any of them: ${always.join(',')}` : ''}
Agents: ${toolIds.length}, from ${join(pkgDir, 'agents.json')}
  bmad-method --list-tools lists them`)
  process.exit(0)
}

// -y, -h and -v take no value, so -m can follow one of them, as in -ym.
if (pinned && forwarded.some((arg) => /^(-[yhv]*m|--modules(=|$))/.test(arg))) {
  fail('--pinned names the modules itself; to pick modules, leave it out and give -m a ref, e.g. -m method#v7.3.0')
}

// A -m with its own refs or sources chooses its own loop, so only the plain name counts.
const loopWanted = (modulesGiven(forwarded) ?? 'bmad-loop').split(',').some((code) => ['bmad-loop', 'loop'].includes(code.trim()))
const loopProgram = loopWanted ? onPath('bmad-loop-install') : undefined
const loopArgs = pinned ? ['--pinned'] : []
const command = ['install', '-m', allModules, '-t', toolIds.join(','), '-y', ...forwarded]

if (args.includes('--dry-run')) {
  console.log(['bmad-method', ...command].map(shellWord).join(' '))
  console.error(`dry run, nothing executed; runs as ${shellWord(process.execPath)} ${shellWord(cli)} with the arguments above`)
  if (loopProgram) console.error(['then:', 'bmad-loop-install', ...loopArgs].join(' '))
  process.exit(0)
}

const child = spawnSync(process.execPath, [cli, ...command], { stdio: 'inherit' })
if (child.error) fail(`cannot run ${cli}: ${child.error.message}`)
if (child.status !== 0 || !loopWanted) process.exit(child.status ?? 1)
if (!loopProgram) {
  console.log('The bmad-loop skills are installed. Their program is the bmad-loop conda package, which is not in this environment.')
  process.exit(0)
}
const loop = spawnSync(loopProgram, loopArgs, { stdio: 'inherit' })
if (loop.error) fail(`cannot run ${loopProgram}: ${loop.error.message}`)
process.exit(loop.status ?? 1)
