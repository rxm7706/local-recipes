// Recipe test for bmad-method. One file for unix and Windows: run with
//   node --test run_test.mjs
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { existsSync, mkdtempSync, readdirSync, readFileSync } from 'node:fs'
import { createRequire } from 'node:module'
import { tmpdir } from 'node:os'
import { delimiter, isAbsolute, join, relative } from 'node:path'
import { test } from 'node:test'

const prefix = process.env.CONDA_PREFIX ?? process.env.PREFIX
const pkgDir = join(prefix, 'lib', 'node_modules', 'bmad-method')
const readJson = (name) => JSON.parse(readFileSync(join(pkgDir, name), 'utf8'))
const pkg = readJson('package.json')

// The entry points are a bash script on unix and a .bat on Windows; a shell
// finds either. One command string, because shell + argv array is deprecated.
function run(...words) {
  const child = spawnSync(words.join(' '), { shell: true, encoding: 'utf8' })
  return { status: child.status, stdout: child.stdout.trim(), text: `${child.stdout}${child.stderr}` }
}

const emptyDir = () => mkdtempSync(join(tmpdir(), 'bmad-test-'))
const loadFailure = /ERR_MODULE_NOT_FOUND|Cannot find (module|package)|SyntaxError/

test('the CLI reports the packaged version', () => {
  const { status, stdout } = run('bmad-method', '--version')
  assert.equal(status, 0)
  assert.equal(stdout, pkg.version)
  if (process.env.BMAD_EXPECTED_VERSION) assert.equal(stdout, process.env.BMAD_EXPECTED_VERSION)
})

test('node satisfies the engines floor of package.json', () => {
  const floor = Number(/(\d+)/.exec(pkg.engines.node)[1])
  assert.ok(Number(process.versions.node.split('.')[0]) >= floor, `node ${process.versions.node} < ${pkg.engines.node}`)
})

test('git and python come with this environment', () => {
  // The skills CLI runs `git clone`, and `uv run` needs an interpreter. A copy
  // elsewhere on the machine does not count: the package has to bring its own.
  const names = (tool) => (process.platform === 'win32' ? ['.exe', '.cmd', '.bat'].map((ext) => tool + ext) : [tool])
  const inPrefix = (dir) => !relative(prefix, dir).startsWith('..') && !isAbsolute(relative(prefix, dir))
  const pathDirs = process.env.PATH.split(delimiter).filter((dir) => dir && inPrefix(dir))
  for (const tool of ['git', 'python']) {
    const found = pathDirs.some((dir) => names(tool).some((name) => existsSync(join(dir, name))))
    assert.ok(found, `${tool} is not on PATH inside ${prefix}`)
  }
})

test('status runs offline in an empty project and writes nothing', () => {
  const dir = emptyDir()
  const { status, text } = run('bmad-method', 'status', '-d', `"${dir}"`)
  assert.ok([0, 1].includes(status), `status exited ${status}: ${text}`)
  assert.doesNotMatch(text, loadFailure)
  assert.deepEqual(readdirSync(dir), [])
})

test('the bundled skills CLI starts and is the pinned version', () => {
  const cli = join(pkgDir, 'node_modules', 'skills', 'bin', 'cli.mjs')
  const { status, text } = run('node', `"${cli}"`, '--version')
  assert.equal(status, 0, text)
  assert.ok(text.includes(readJson('agents.json').skillsVersion), text)
})

test('bmad-install-all names every module and every agent the CLI accepts', () => {
  const { status, stdout } = run('bmad-install-all', '--dry-run', '-d', 'proj', '--copy')
  assert.equal(status, 0)
  const words = stdout.split(' ')
  const listOf = (flag) => words[words.indexOf(flag) + 1].split(',')
  assert.deepEqual(words.slice(0, 2), ['bmad-method', 'install'])
  assert.deepEqual(words.slice(-4), ['-y', '-d', 'proj', '--copy'])

  // Modules: checked against a real YAML parse, so a modules.yaml the wrapper's
  // line reader cannot read fails here instead of falling back to its defaults.
  const { parse } = createRequire(join(pkgDir, 'package.json'))('yaml')
  const { modules } = parse(readFileSync(join(pkgDir, 'modules.yaml'), 'utf8'))
  const expected = modules.filter((module) => !module.always && !module.deprecated).map((module) => module.code)
  assert.deepEqual(listOf('-m'), expected)

  // Agents: checked against what the CLI itself lists.
  const listed = run('bmad-method', '--list-tools').stdout.split(/\r?\n/).map((line) => line.trim().split(/\s+/)[0])
  assert.deepEqual(listOf('-t').toSorted(), listed.filter(Boolean).toSorted())
})

test('bmad-install-all starts the real CLI and passes its exit status on', () => {
  // An unknown flag makes bmad-method stop at argument parsing: no network.
  const dir = emptyDir()
  const { status, text } = run('bmad-install-all', '-d', `"${dir}"`, '--no-such-flag')
  assert.equal(status, run('bmad-method', '--no-such-flag').status)
  assert.notEqual(status, 0)
  assert.match(text, /--no-such-flag/)
  assert.doesNotMatch(text, loadFailure)
  assert.deepEqual(readdirSync(dir), [])
})
