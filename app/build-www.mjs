/* Builds app/www, the folder that goes inside the phone app: the store build of the web app with the native layer in front of it. */
import { cpSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
const here = dirname(fileURLToPath(import.meta.url)), web = join(here, '..', 'web'), out = join(here, 'www');
execFileSync('python3', ['build.py', 'store'], { cwd: join(web, 'source'), stdio: 'inherit' });
let html = readFileSync(join(web, 'store.html'), 'utf8');
if (!html.includes('const TRIAL=false')) throw new Error('this is not the store build');
if (/https?:\/\/(?!www\.w3\.org)/.test(html)) throw new Error('the page asks for something from the internet');
const at = html.indexOf('<style>'); if (at < 0) throw new Error('page head not found');
html = html.slice(0, at) + '<script src="capacitor.js"></script>\n<script src="config.js"></script>\n<script src="native.js"></script>\n' + html.slice(at);
rmSync(out, { recursive: true, force: true }); mkdirSync(out);
writeFileSync(join(out, 'index.html'), html);
for (const f of ['config.js', 'native.js']) cpSync(join(here, 'native', f), join(out, f));
cpSync(join(here, '..', 'docs', 'privacy.html'), join(out, 'privacy.html'));
cpSync(join(here, 'node_modules', '@capacitor', 'core', 'dist', 'capacitor.js'), join(out, 'capacitor.js'));
console.log('www built:', html.length, 'characters');

/* The ad plugin 8.1.0 on iPhone learns which screen it stands on only in initialize, yet the consent form has to come before that, so where the
   law asks for the form it always failed and no ad ever came. The plugin's version 9 (for Capacitor 9) mends it with this same line in load(). */
const swift = join(here, 'node_modules', '@capacitor-community', 'admob', 'ios', 'Sources', 'AdMobPlugin', 'AdMobPlugin.swift');
let plugin = readFileSync(swift, 'utf8');
if (!/func load\(\)/.test(plugin)) {
  const line = '    private let consentExecutor = ConsentExecutor()\n';
  if (plugin.split(line).length !== 2) throw new Error('the ad plugin changed: look again at its consent form on iPhone');
  plugin = plugin.replace(line, line + '\n    override public func load() {\n        self.consentExecutor.plugin = self\n    }\n');
  writeFileSync(swift, plugin);
  console.log('ad plugin: consent form on iPhone mended');
}
