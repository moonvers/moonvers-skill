import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { buildKit } from '../build.mjs';

const read = path => readFileSync(new URL('../' + path, import.meta.url), 'utf8');
const json = path => JSON.parse(read(path));
const revision = read('VERSION').trim();
const version = '1.' + revision.slice(1) + '.0';
const endpoint = 'https://mcp.moonvers.com';

test('consistent plugin and marketplace names', () => {
  assert.match(revision, /^r[0-9]+$/);
  for (const path of ['plugin.json','.claude-plugin/plugin.json','.cursor-plugin/plugin.json','gemini-extension.json']) {
    const manifest = json(path);
    assert.equal(manifest.name, 'moonvers', path);
    assert.equal(manifest.version, version, path);
  }
  for (const dir of ['.agents/plugins','.claude-plugin']) {
    const market = json(dir + '/marketplace.json');
    assert.equal(market.name, 'moonvers');
    assert.equal(market.plugins[0].name, market.name);
  }
  assert.equal(json('.agents/plugins/marketplace.json').plugins[0].source.url, 'https://github.com/moonvers/moonvers-skill.git');
  assert.ok(read('README.md').includes('moonvers@moonvers'));
});

test('connector identity is separate from the Skill revision', () => {
  const listing = json('lhm.plugin.json');
  assert.equal(listing.identifier, 'moonvers-skill');
  assert.equal(listing.cloudEndpoint, endpoint);
  assert.equal(json('mcp.json').mcpServers.moonvers.url, endpoint);
});

test('published files match the build and adapter paths', () => {
  const kit = buildKit();
  assert.equal(read('moonvers/SKILL.md'), read('skills/moonvers/SKILL.md'));
  const files = {'AGENTS.md':'AGENTS.md', 'CLAUDE-snippet.md':'CLAUDE.md',
    'chatgpt-instructions.txt':'chatgpt/instructions.txt','copilot-instructions.md':'.github/copilot-instructions.md',
    'gemini-gem-instructions.md':'gemini/gem-instructions.md','moonvers.mdc':'.cursor/rules/moonvers.mdc'};
  assert.deepEqual(readdirSync(new URL('../dist/', import.meta.url)).sort(), Object.keys(files).sort());
  for (const [file, key] of Object.entries(files)) assert.ok(read('dist/'+file) === kit[key], file);
  assert.ok(read('moonvers-guide.md') === kit['moonvers-guide.md']);
  for (const {kitPath} of json('adapters.json').adapters)
    assert.ok(kitPath === 'moonvers/' || Object.hasOwn(kit,kitPath), kitPath);
});
