#!/usr/bin/env node
// Install the Skill Forge skills into a project, at the release this package holds:
//   bmad-method install -m armelhbobdad/bmad-module-skill-forge/skills#v<version> -y [flags]
// The npm package holds Skill Forge's helper program and no skill. The skills come
// from its GitHub repository, at the tag of the packaged version.
import { spawnSync } from 'node:child_process'
import { existsSync, readFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'

const name = 'bmad-skill-forge-install'
const pkgDir = dirname(fileURLToPath(import.meta.url))
const { version } = JSON.parse(readFileSync(join(pkgDir, 'package.json'), 'utf8'))
const source = `armelhbobdad/bmad-module-skill-forge/skills#v${version}`

function fail(message) {
  console.error(`${name}: ${message}`)
  process.exit(1)
}

// npm puts this package in <prefix>/lib/node_modules on unix and <prefix>/node_modules
// on Windows; the bmad-method package uses lib/node_modules on both.
const cli = [join(pkgDir, '..'), join(pkgDir, '..', '..', 'lib', 'node_modules')]
  .map((dir) => join(dir, 'bmad-method', 'bin', 'bmad-method.js'))
  .find((file) => existsSync(file))

const args = process.argv.slice(2)
if (args.includes('--help') || args.includes('-h')) {
  console.log(`${name} [--dry-run] [bmad-method install flags]

Installs the Skill Forge ${version} skills into a project. Runs:
  bmad-method install -m ${source} -y [flags]

Flags
      --dry-run    Print that command and exit without running it
  -h, --help       Show this help
Every other flag goes to bmad-method install as given, e.g. -t <agent ids>,
-d <path>, --no-telemetry.

The release is the one of this package, so updating the package and running this
again updates the skills.`)
  process.exit(0)
}
if (!cli) fail('the bmad-method package is not in this environment')
// -y, -h and -v take no value, so -m can follow one of them, as in -ym.
if (args.some((arg) => /^(-[yhv]*m|--modules(=|$))/.test(arg))) {
  fail('it installs Skill Forge alone; for other modules, run bmad-method install')
}

const command = ['install', '-m', source, '-y', ...args.filter((arg) => arg !== '--dry-run')]
if (args.includes('--dry-run')) {
  console.log(['bmad-method', ...command].join(' '))
  process.exit(0)
}

console.log(`Skill Forge is not an official BMad module. Its security review: https://skills.sh/armelhbobdad/bmad-module-skill-forge`)
const child = spawnSync(process.execPath, [cli, ...command], { stdio: 'inherit' })
if (child.error) fail(`cannot run ${cli}: ${child.error.message}`)
if (child.status === 0) console.log('Next, ask your coding agent to run `bmad setup skf`.')
process.exit(child.status ?? 1)
