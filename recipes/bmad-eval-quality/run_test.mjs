// Recipe test for bmad-eval-quality, the same checks on unix and Windows. Run with
//   node --test run_test.mjs
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { mkdtempSync, readFileSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { test } from 'node:test'

const prefix = process.env.CONDA_PREFIX ?? process.env.PREFIX
const pkgDir = join(prefix, 'lib', 'node_modules', 'eval-quality')
const contracts = join(pkgDir, 'corpus', 'dev', 'contracts')
// The commands are shell scripts on unix and .bat files on Windows; a shell finds either.
function run(...words) {
  const child = spawnSync(words.join(' '), { shell: true, encoding: 'utf8' })
  return { status: child.status, stdout: child.stdout.trim(), text: `${child.stdout}${child.stderr}` }
}

test('the command reports the packaged version', () => {
  const { status, stdout } = run('eval-quality', '--version')
  assert.equal(status, 0)
  assert.equal(stdout, process.env.PACKAGED_VERSION)
})

test('both commands print their usage', () => {
  assert.match(run('eval-quality', '--help').stdout, /eval-quality score/)
  assert.match(run('eval-quality-gates', '--help').stdout, /eval-quality-gates <gate>/)
})

test('a contract compiles and seals', () => {
  const out = mkdtempSync(join(tmpdir(), 'eval-quality-'))
  const compiled = join(out, 'compiled.json')
  const sealed = join(out, 'sealed.json')
  const compile = run('eval-quality', 'compile', '--in', `"${join(contracts, 'satisfied-declarations.json')}"`, '--out', `"${compiled}"`)
  assert.equal(compile.status, 0, compile.text)
  const seal = run('eval-quality', 'seal', '--in', `"${compiled}"`, '--out', `"${sealed}"`)
  assert.equal(seal.status, 0, seal.text)
  const ids = (file) => JSON.parse(readFileSync(file, 'utf8')).behaviors.map((behavior) => behavior.id)
  assert.ok(ids(compiled).length > 0)
  assert.deepEqual(ids(sealed), ids(compiled))
})

test('a bad input and a bad command fail', () => {
  const bad = join(mkdtempSync(join(tmpdir(), 'eval-quality-')), 'bad.json')
  writeFileSync(bad, '{}')
  assert.notEqual(run('eval-quality', 'compile', '--in', `"${bad}"`).status, 0)
  assert.equal(run('eval-quality', 'no-such-command').status, 64)
})
