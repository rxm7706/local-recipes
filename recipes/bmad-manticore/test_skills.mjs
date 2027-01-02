// Recipe test: install the skills for Claude Code and for the shared .agents folder in an
// empty project, then start them the way a coding agent does. The same file serves each
// recipe that installs skills, on unix and Windows. Run with
//   node test_skills.mjs <install command and its own flags>
// It reads the network. The module's skills are at a fixed release or commit; BMad's core
// tools, which bmad-method adds to each install, are the newest unless the command pins them.
// EXPECTED_SKILLS says what the command must bring: "mc-:15" is at least 15 skills whose name
// starts with mc-. With SKILLS_PROJECT set and no command, it tests the skills that project
// holds. With SKILL_SCRIPT set, it also asks those scripts of skills for their help.
// No skill goes untested: a module's own record lists its skills, each of them must be there
// with the files it names, and each must start. Where a skill at a fixed release fails that,
// the test fails; for one from a default branch it is only reported, so that a new skill there
// does not stop a build here. A start script that fails stops the test in both cases.
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { existsSync, mkdtempSync, readdirSync, readFileSync, realpathSync, statSync, writeFileSync } from 'node:fs'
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
const lock = JSON.parse(readFileSync(join(project, 'skills-lock.json'), 'utf8')).skills
const names = Object.keys(lock)
const fixed = (name) => lock[name].sourceType === 'local' || /^(v\d|[0-9a-f]{40}$)/.test(lock[name].ref ?? '')
assert.ok(names.includes('bmad'), names.join(' '))
const expected = (process.env.EXPECTED_SKILLS ?? '').split(' ').filter(Boolean).map((word) => word.split(':'))
assert.ok(expected.length > 0, 'EXPECTED_SKILLS names no skill')
for (const [start, least] of expected) {
  const found = names.filter((name) => name.startsWith(start)).length
  assert.ok(Number(least) > 0 && found >= Number(least), `${found} skills start with ${start}, not ${least}: ${names.join(' ')}`)
}
const folders = ['.agents', '.claude'].map((folder) => join(project, folder, 'skills'))
const read = (folder, name) => readFileSync(join(folder, name, 'SKILL.md'), 'utf8')
// Each file of a folder with its content, through links. uv and Python leave a cache behind.
function content(folder, at = '') {
  return readdirSync(join(folder, at)).filter((name) => name !== '__pycache__').flatMap((name) => {
    const path = at ? `${at}/${name}` : name
    return statSync(join(folder, path)).isDirectory() ? content(folder, path) : [[path, readFileSync(join(folder, path), 'base64')]]
  })
}
for (const name of names) {
  assert.match(read(folders[0], name), new RegExp(`^name: ['"]?${name}['"]?\\r?$`, 'm'), name)
  const [universal, claude] = folders.map((folder) => new Map(content(join(folder, name))))
  assert.deepEqual([...claude.keys()].sort(), [...universal.keys()].sort(), name)
  for (const [path, bytes] of universal) assert.ok(claude.get(path) === bytes, `${name}/${path} differs in the two folders`)
}
console.log(`${names.length} skills installed for Claude Code and .agents`)

// The record of a module is the skill whose bmod.toml has a [bmod] table. It lists the module's skills, or is the one skill.
const records = new Map()
for (const name of names) {
  const file = join(folders[0], name, 'bmod.toml')
  const record = existsSync(file) ? readFileSync(file, 'utf8') : ''
  if (!/^\[bmod\]\r?$/m.test(record)) continue
  const list = /^skills = \[([^\]]*)\]/m.exec(record)
  records.set(name, list ? [...list[1].matchAll(/"([^"]+)"/g)].map((match) => match[1]) : [name])
}
const listed = new Set([...records.values()].flat())
const problems = []
for (const [record, skills] of records) {
  const absent = skills.filter((name) => !names.includes(name))
  if (absent.length > 0) problems.push([record, `its module lists ${absent.join(' ')}, which the install did not bring`])
}
for (const name of names) {
  // A skill names its record: bmod = "bmod-tea" in the [skill] table. bmad-loop's and the studio modules' name none.
  const file = join(folders[0], name, 'bmod.toml')
  const own = existsSync(file) ? /^bmod = "([^"]+)"/m.exec(readFileSync(file, 'utf8'))?.[1] : undefined
  if (own && !records.has(own)) problems.push([name, `its module's record ${own} is not there`])
  else if (!records.has(name) && !listed.has(name) && !expected.some(([start]) => name.startsWith(start))) problems.push([name, 'no module record lists it'])
  // The files of its own folder that SKILL.md names. An assets/ path can be one that the skill writes into a project.
  const files = read(folders[0], name).matchAll(/(?<![\w/{}.~-])(?:\.\/|\{skill-root\}\/)?((?:references|scripts)\/[\w./-]*\.\w+|(?<=\.\/|\{skill-root\}\/)[\w-]+\.md)/g)
  const gone = [...new Set([...files].map((match) => match[1]))].filter((path) => !existsSync(join(folders[0], name, path)))
  if (gone.length > 0) problems.push([name, `it names ${gone.join(' ')}, which its folder lacks`])
}

// `bmad setup`, with the default answer to each question.
const [universal, claude] = folders
const setup = ['uv', 'run', '--no-project', join(claude, 'bmad', 'scripts', 'setup.py'), '--project-root', project]
setup.push('--skill', join(claude, 'bmad'), '--root', claude)
const questions = JSON.parse(must(...setup, '--list-config-questions'))
const answers = {}
for (const { module, key, default: value } of questions.questions ?? questions) (answers[module] ??= {})[key] = String(value ?? '')
const tables = Object.entries(answers).map(
  ([module, keys]) => `[modules."${module}"]\n${Object.entries(keys).map(([key, value]) => `${key} = ${JSON.stringify(value)}\n`).join('')}`,
)
writeFileSync(join(project, 'answers.toml'), tables.join('\n'))
must(...setup, '--module-answers', 'answers.toml')
assert.ok(existsSync(join(project, '_bmad', 'config.toml')))

// The first step of a skill is a script of _bmad/scripts that its SKILL.md names. Run it from both folders.
// Skill Forge names the customization script by a variable, {resolveCustomizationHelper}.
const scripts = join(project, '_bmad', 'scripts')
function start(folder, name) {
  const text = read(folder, name)
  const skill = ['--project-root', project, '--skill', join(folder, name)]
  if (text.includes('scripts/render_skill.py')) {
    const shown = must('uv', 'run', join(scripts, 'render_skill.py'), ...skill)
    assert.ok(shown.trim() && !/^HALT/m.test(shown), `${name}: ${shown}`)
  } else if (/resolve_?customization/i.test(text) && existsSync(join(folder, name, 'customize.toml'))) {
    JSON.parse(must('uv', 'run', join(scripts, 'resolve_customization.py'), ...skill))
  } else if (text.includes('scripts/resolve_config.py')) {
    JSON.parse(must('uv', 'run', join(scripts, 'resolve_config.py'), '--project-root', project, '--key', 'core'))
  } else return false
  return true
}
const started = names.filter((name) => [universal, claude].map((folder) => start(folder, name)).every(Boolean))
// A bmod- skill is a module's record alone. These two read what a running bmad-loop hands them, and have no script.
const inTheLoop = ['bmad-loop-resolve', 'bmad-loop-sweep']
const helpful = (process.env.SKILL_SCRIPT ?? '').split(' ').filter(Boolean)
const silent = names.filter((name) => !started.includes(name))
for (const name of silent) {
  const explained = name.startsWith('bmod-') ? records.has(name) : inTheLoop.includes(name) || helpful.some((script) => script.startsWith(`${name}/`))
  if (!explained) problems.push([name, 'it names no start script, so nothing here runs it'])
}
console.log(`${started.length} skills start, from both folders. No start script: ${silent.join(' ') || 'none'}`)
for (const [name, problem] of problems) console.log(`${fixed(name) ? 'FAILED' : 'note, from a default branch'}: ${name}: ${problem}`)
assert.ok(!problems.some(([name]) => fixed(name)), 'a skill at a fixed release is missing or untested')
// SKILL_SCRIPT stands for the start of a module whose one skill names none.
for (const [first] of expected) assert.ok([...started, ...helpful].some((name) => name.startsWith(first)), `no ${first} skill starts`)

// Skill Forge checks its own setup with a script that setup copied.
const preflight = join(project, '_bmad', 'skf', 'scripts', 'skf-preflight.py')
if (names.includes('skf-forger')) assert.equal(JSON.parse(must('uv', 'run', preflight, '--project-root', project, '--config-only')).status, 'ok')

for (const script of helpful) {
  for (const folder of [universal, claude]) assert.match(must('uv', 'run', join(folder, ...script.split('/')), '--help'), /usage:/i)
  console.log(`${script} runs, from both folders`)
}

must('bmad-method', 'status', '-d', project)
console.log('bmad setup and bmad-method status pass')
