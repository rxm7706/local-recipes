// Concatenate the license files of every production npm dependency into
// ThirdPartyLicenses.txt, so the bundled node_modules ship their licenses.
// Run from SRC_DIR after `npm ci --omit=dev`.
import { execFileSync } from 'node:child_process'
import { readdirSync, readFileSync, writeFileSync } from 'node:fs'
import { join, relative } from 'node:path'

const root = process.cwd()
const npm = process.platform === 'win32' ? 'npm.cmd' : 'npm'
const out = execFileSync(npm, ['ls', '--omit=dev', '--all', '--parseable'], {
  encoding: 'utf8',
  shell: process.platform === 'win32',
})
const dirs = [...new Set(out.split(/\r?\n/).filter(Boolean))].filter((d) => d !== root)

const sections = []
const missing = []
for (const dir of dirs.sort()) {
  const pkg = JSON.parse(readFileSync(join(dir, 'package.json'), 'utf8'))
  const files = readdirSync(dir).filter((f) => /^(licen[cs]e|copying|notice|thirdpartynotice)/i.test(f))
  if (files.length === 0) {
    missing.push(`${pkg.name}@${pkg.version}`)
    continue
  }
  for (const f of files.sort()) {
    const header = `${pkg.name}@${pkg.version} (${pkg.license}) ${relative(root, join(dir, f)).replaceAll('\\', '/')}`
    sections.push(`${'='.repeat(78)}\n${header}\n${'='.repeat(78)}\n\n${readFileSync(join(dir, f), 'utf8').trim()}\n`)
  }
}

if (missing.length) {
  console.error(`No license file found for: ${missing.join(', ')}`)
  process.exit(1)
}
writeFileSync(join(root, 'ThirdPartyLicenses.txt'), sections.join('\n'))
console.log(`Collected ${sections.length} license files from ${dirs.length} packages`)
