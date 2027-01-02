// Recipe test for bmad-method-test-architecture-enterprise, the same checks on unix and
// Windows. Run with
//   node --test run_test.mjs
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { existsSync, mkdtempSync, readdirSync, readFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { test } from 'node:test'

const prefix = process.env.CONDA_PREFIX ?? process.env.PREFIX
const pkgDir = join(prefix, 'lib', 'node_modules', 'bmad-method-test-architecture-enterprise')
const pkg = JSON.parse(readFileSync(join(pkgDir, 'package.json'), 'utf8'))
// It has no --help; the empty project below runs it.
const MIGRATE = 'tea-migrate-customizations'
// The commands are shell scripts on unix and .bat files on Windows; a shell finds either.
function run(...words) {
  const child = spawnSync(words.join(' '), { shell: true, encoding: 'utf8' })
  return { status: child.status, text: `${child.stdout}${child.stderr}` }
}

test('the package is the version the recipe names', () => {
  assert.equal(pkg.version, process.env.PACKAGED_VERSION)
})

test('every command of package.json starts', () => {
  // Read from the package, so a command that upstream adds is tested without an edit here. The number is that of
  // 5.0.0: with fewer, upstream dropped a command that a user may call.
  const commands = Object.keys(pkg.bin)
  assert.ok(commands.length >= 20, `${commands.length} commands: ${commands.join(' ')}`)
  for (const command of commands.filter((name) => name !== MIGRATE)) {
    const { status, text } = run(command, '--help')
    assert.equal(status, 0, `${command}: ${text}`)
    assert.notEqual(text.trim(), '', command)
  }
})

test('the customization check runs on an empty project and writes nothing', () => {
  const dir = mkdtempSync(join(tmpdir(), 'tea-'))
  const { status, text } = run(MIGRATE, '--project-root', `"${dir}"`, '--check')
  assert.equal(status, 0, text)
  assert.deepEqual(readdirSync(dir), [])
})

test('every skill the module record lists is whole', () => {
  const skills = join(pkgDir, 'skills')
  const record = readFileSync(join(skills, 'bmod-tea', 'bmod.toml'), 'utf8')
  assert.ok(record.includes(`version = "${pkg.version}"`))
  const listed = [.../^skills = \[([^\]]*)\]/m.exec(record)[1].matchAll(/"([^"]+)"/g)].map((match) => match[1])
  assert.ok(listed.length > 0)
  for (const name of listed) {
    const file = join(skills, name, 'SKILL.md')
    assert.ok(existsSync(file), file)
    assert.match(readFileSync(file, 'utf8'), new RegExp(`^name: ['"]?${name}['"]?\\r?$`, 'm'))
  }
})
