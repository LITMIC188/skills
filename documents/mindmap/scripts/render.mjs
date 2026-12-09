// Shared source copied into each independently distributable CLI skill.
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';

const skillRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const isRender = path.basename(fileURLToPath(import.meta.url)) === 'render.mjs';
const packageName = isRender ? 'markmap-cli' : 'defuddle';
const exactVersion = isRender ? '0.18.12' : '0.19.4';

function fail(message, code = 2) {
  process.stderr.write(`${message}\n`);
  process.exit(code);
}

const positional = [];
const options = {};
const args = process.argv.slice(2);
for (let i = 0; i < args.length; i++) {
  const arg = args[i];
  if (arg === '--help') {
    process.stdout.write(isRender
      ? 'render.mjs <input.md> [--output <output.html>] [--runtime-dir <directory>]\n'
      : 'extract.mjs <http(s)-url-or-local-html> [--output <output.md>] [--property title|description|domain] [--runtime-dir <directory>]\n');
    process.exit(0);
  }
  if (arg.startsWith('--')) {
    if (!['--output', '--runtime-dir', ...(isRender ? [] : ['--property'])].includes(arg)) fail(`Unknown option: ${arg}`);
    if (options[arg] || !args[i + 1] || args[i + 1].startsWith('--')) fail(`Missing or repeated value: ${arg}`);
    options[arg] = args[++i];
  } else positional.push(arg);
}
if (positional.length !== 1) fail('Provide exactly one input; use --help for usage');
if (options['--property'] && !['title', 'description', 'domain'].includes(options['--property'])) fail('Unsupported metadata property');
if (options['--property'] && options['--output']) fail('Metadata mode writes to stdout; do not combine --property with --output');
if (Number(process.versions.node.split('.')[0]) < 18) fail('Node.js 18+ is required', 3);

let input = positional[0];
const isUrl = /^https?:\/\//i.test(input);
if (isRender || !isUrl) {
  input = path.resolve(input);
  if (!fs.existsSync(input) || !fs.statSync(input).isFile()) fail('Input file not found');
  if (isRender && path.extname(input).toLowerCase() !== '.md') fail('Render input must be Markdown');
} else {
  let url;
  try { url = new URL(input); } catch { fail('Invalid URL'); }
  if (!['http:', 'https:'].includes(url.protocol) || url.username || url.password) fail('Use an HTTP(S) URL without embedded credentials');
}

const runtime = path.resolve(options['--runtime-dir'] || skillRoot);
const packageRoot = path.join(runtime, 'node_modules', packageName);
let metadata;
try { metadata = JSON.parse(fs.readFileSync(path.join(packageRoot, 'package.json'), 'utf8')); }
catch { fail(`Missing pinned ${packageName} runtime. Prepare a local directory with the skill's package.json and package-lock.json using npm ci --ignore-scripts --no-audit --no-fund. No packages were installed.`, 3); }
if (metadata.version !== exactVersion) fail(`Expected ${packageName} ${exactVersion}, found ${metadata.version}; no install was attempted`, 3);
const binValue = typeof metadata.bin === 'string' ? metadata.bin : metadata.bin?.[isRender ? 'markmap' : 'defuddle'];
if (!binValue) fail('Pinned package has no expected CLI entry', 3);
const cli = path.resolve(packageRoot, binValue);
const relative = path.relative(packageRoot, cli);
if (relative.startsWith('..') || path.isAbsolute(relative) || !fs.existsSync(cli)) fail('Invalid CLI entry', 3);

const target = isRender ? path.resolve(options['--output'] || input.replace(/\.md$/i, '.html'))
  : options['--output'] ? path.resolve(options['--output']) : null;
if (target === input) fail('Output must differ from input');
if (target && path.extname(target).toLowerCase() !== (isRender ? '.html' : '.md')) fail('Unexpected output extension');
const temporaryRoot = target ? path.dirname(target) : os.tmpdir();
if (target) fs.mkdirSync(temporaryRoot, { recursive: true });
const workDir = fs.mkdtempSync(path.join(temporaryRoot, '.skill-cli-'));
const temporary = path.join(workDir, isRender ? 'result.html' : 'result.md');
try {
  const cliArgs = isRender ? [cli, input, '-o', temporary, '--no-open', '--offline']
    : [cli, 'parse', input, ...(options['--property'] ? ['-p', options['--property']] : ['--md'])];
  const result = spawnSync(process.execPath, cliArgs, { encoding: 'utf8', shell: false, windowsHide: true,
    timeout: 120000, maxBuffer: 32 * 1024 * 1024 });
  if (result.stderr) process.stderr.write(result.stderr);
  if (result.error || result.status !== 0) throw new Error(result.error?.message || `CLI failed (${result.status})`);
  if (!isRender) {
    if (!result.stdout.trim()) throw new Error('No extracted content returned');
    if (!target) { process.stdout.write(result.stdout); }
    else fs.writeFileSync(temporary, result.stdout, { encoding: 'utf8', flag: 'wx' });
  }
  if (target) {
    if (!fs.existsSync(temporary) || fs.statSync(temporary).size === 0) throw new Error('CLI produced no output file');
    const parsed = path.parse(target);
    for (let counter = 1; ; counter++) {
      const candidate = counter === 1 ? target : path.join(parsed.dir, `${parsed.name}-${counter}${parsed.ext}`);
      try { fs.linkSync(temporary, candidate); process.stdout.write(`${candidate}\n`); break; }
      catch (error) { if (error.code !== 'EEXIST') throw error; }
    }
  }
} catch (error) { process.stderr.write(`${error.message}\n`); process.exitCode = 4; }
finally {
  // Remove only the exact files and empty directory this invocation created.
  if (fs.existsSync(temporary)) fs.unlinkSync(temporary);
  fs.rmdirSync(workDir);
}
