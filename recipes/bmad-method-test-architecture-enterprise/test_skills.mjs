// Recipe test: install the skills for Claude Code and for the shared .agents folder in an
// empty project, then start them the way a coding agent does. The same file serves each
// recipe that installs skills, on unix and Windows. Run with
//   node test_skills.mjs <install command and its own flags>
// It reads the network: the skills come from GitHub, at release tags that do not move.
// With SKILLS_PROJECT set and no command, it tests the skills that project already holds.
// With SKILL_SCRIPT set, it also asks that script of a skill for its help, from both folders.
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { existsSync, mkdtempSync, readFileSync, realpathSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'

// {prefix} in a flag stands for the environment's folder, which each shell spells its own way.
const command = process.argv.slice(2).map((word) => word.replace('{prefix}', process.env.CONDA_PREFIX))
const project = realpathSync(process.env.SKILLS_PROJECT ?? mkdtempSync(join(tmpdir(), 'skills-')))
const quote = (word) => (/^[\w@%+=:,./#-]+$/.test(word) ? word : `"${word}"`)
// The conda commands are shell scripts on unix and .bat files on Windows; a shell finds either.
function run(...words) {
  const child = spawnSync(words.map(quote).join(' '), { shell: true, encoding: 'utf8', cwd: project })
  return { ok: child.status === 0, stdout: child.stdout, text: `$ ${words.join(' ')}\nexit ${child.status}\n${child.stdout}${child.stderr}` }
}
function must(...words) {
  const result = run(...words)
  assert.ok(result.ok, result.text)
  return result.stdout
}

if (command.length > 0) {
  must('git', 'init', '--quiet')
  const install = [...command, '-t', 'claude-code,universal', '--no-telemetry']
  let result
  for (let attempt = 1; attempt <= 3; attempt += 1) {
    result = run(...install)
    if (result.ok) break
    console.log(`attempt ${attempt} failed`)
  }
  assert.ok(result.ok, result.text)
}

// Each skill is whole in both folders. .claude/skills holds links or copies, as the system allows.
const names = Object.keys(JSON.parse(readFileSync(join(project, 'skills-lock.json'), 'utf8')).skills)
assert.ok(names.includes('bmad') && names.length > 10, names.join(' '))
const folders = ['.agents', '.claude'].map((folder) => join(project, folder, 'skills'))
const read = (folder, name) => readFileSync(join(folder, name, 'SKILL.md'), 'utf8')
for (const name of names) {
  const [universal, claude] = folders.map((folder) => read(folder, name))
  assert.match(universal, new RegExp(`^name: ['"]?${name}['"]?\\r?$`, 'm'), name)
  assert.equal(claude, universal, name)
}
console.log(`${names.length} skills installed for Claude Code and .agents`)

// `bmad setup`, with the default answer to each question.
const [universal, claude] = folders
const setup = ['uv', 'run', '--no-project', join(claude, 'bmad', 'scripts', 'setup.py'), '--project-root', project]
setup.push('--skill', join(claude, 'bmad'), '--root', claude)
const listed = JSON.parse(must(...setup, '--list-config-questions'))
const answers = {}
for (const { module, key, default: value } of listed.questions ?? listed) (answers[module] ??= {})[key] = String(value ?? '')
const tables = Object.entries(answers).map(
  ([module, keys]) => `[modules."${module}"]\n${Object.entries(keys).map(([key, value]) => `${key} = ${JSON.stringify(value)}\n`).join('')}`,
)
writeFileSync(join(project, 'answers.toml'), tables.join('\n'))
must(...setup, '--module-answers', 'answers.toml')
assert.ok(existsSync(join(project, '_bmad', 'config.toml')))

// The first step of a skill is a script of _bmad/scripts that its SKILL.md names. Run it from both folders.
const scripts = join(project, '_bmad', 'scripts')
let started = 0
for (const folder of [universal, claude]) {
  for (const name of names) {
    const text = read(folder, name)
    if (text.includes('scripts/render_skill.py')) {
      const shown = must('uv', 'run', join(scripts, 'render_skill.py'), '--project-root', project, '--skill', join(folder, name))
      assert.ok(shown.trim() && !/^HALT/m.test(shown), `${name}: ${shown}`)
      started += 1
    } else if (text.includes('scripts/resolve_customization.py')) {
      JSON.parse(must('uv', 'run', join(scripts, 'resolve_customization.py'), '--skill', join(folder, name), '--project-root', project))
      started += 1
    }
  }
}
assert.ok(started > 0)
console.log(`${started} skill starts, from both folders`)

// Skill Forge checks its own setup with a script that setup copied.
const preflight = join(project, '_bmad', 'skf', 'scripts', 'skf-preflight.py')
if (names.includes('skf-forger')) assert.equal(JSON.parse(must('uv', 'run', preflight, '--project-root', project, '--config-only')).status, 'ok')

if (process.env.SKILL_SCRIPT) {
  for (const folder of [universal, claude]) assert.match(must('uv', 'run', join(folder, ...process.env.SKILL_SCRIPT.split('/')), '--help'), /usage:/i)
  console.log(`${process.env.SKILL_SCRIPT} runs, from both folders`)
}

must('bmad-method', 'status', '-d', project)
console.log('bmad setup and bmad-method status pass')
