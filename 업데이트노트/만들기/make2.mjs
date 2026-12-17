// A made-up apocalypse scene: a search card and the infection card under replies. Made-up names only.
import { writeFileSync, readFileSync } from 'node:fs';
import { setup, chatOf, page, src } from '/home/claude/m5/meatball5/tests/harness.mjs';
const wait = (ms = 60) => new Promise((r) => setTimeout(r, ms));
const dom = page(), d = dom.window.document;
d.body.insertAdjacentHTML('beforeend', '<div id="top-bar"></div><div id="sheld"><div id="form_sheld"><textarea id="send_box"></textarea></div></div><div id="extensionsMenu"></div>');
const APPS = ['scene', 'stats', 'bag', 'loot', 'infect', 'skills'];
const chat = chatOf([
    { user: '셔터 틈으로 철물점에 들어가 안을 뒤져 본다.' }, { reply: '⟦loot:철물점⟧녹슨 진열대 사이로 먼지가 내려앉아 있다. 밖에서는 안개가 소리를 삼킨다.' },
], '리오');
const more = chatOf([{ user: '나가려는데 안개걸음이 하나가 덤벼든다. 쇠지렛대로 내려친다.' }, { reply: '놈은 쓰러졌지만, 팔에 긁힌 자국이 남았다. 리오가 얼굴이 하얗게 질린다. "긁혔어? 보여 줘."' }], '리오');
const t = await setup({ apps: APPS, chat, user: '하루', char: '리오' });
const { keep } = await import(src('core/world.js'));
keep(t.md, { threat: { name: '안개걸음이', words: ['안개걸음이', 'walker'], infects: true, infection: '잿열', symptoms: 'high fever, grey veins', hours: 72 } });
t.record(1, [['loc', '잿빛 도시 > 철물점'], ['with', '=리오'], ['got', '쇠지렛대']]);
const fp = t.fingerprint(chat[1]);
t.E.envOf('loot').store.found = { [`${fp}:철물점`]: [{ name: '청테이프', n: 1, kg: 0.2 }, { name: '방진 마스크', n: 2, kg: 0.05 }, { name: '손전등', n: 1, kg: 0.3 }, { name: '건전지', n: 4, kg: 0.02 }] };
t.E.envOf('loot').store.took = { [`${fp}:철물점`]: ['손전등'] };
const s = { meatball5: { v: 1, on: true, asked: true, icons: 'pic', apps: Object.fromEntries(APPS.map((a) => [a, { on: true }])) } };
globalThis.SillyTavern = { getContext: () => ({ extensionSettings: s, saveSettingsDebounced() {}, saveMetadataDebounced() {}, chatMetadata: { meatball5: t.md }, chat: t.chat, name1: '하루', name2: '리오', getCurrentChatId: () => 'c2', characters: [], getRequestHeaders: () => ({}) }) };
const big = await import(src('ui/bigico.js')); const px = await import(src('ui/px.js'));
await big.load(); await px.load(); await wait(200);
const F = await import(src('ui/frame.js'));
d.getElementById('chat').innerHTML = chat.map((m, i) => `<div class="mes" mesid="${i}" is_user="${m.is_user}"><div class="mes_block"><div class="ch_name"><span class="name_text">${m.name}</span></div><div class="mes_text"><p>${m.mes}</p></div></div></div>`).join('');
// the loot card shows on the newest reply only: pretend reply 1 is the newest while drawing it
F.mount(t.E); await wait(300); big.hydrate(); await wait(50);
const out = JSON.parse(readFileSync('/home/claude/shots/dump.json', 'utf8'));
out.loot = d.getElementById('chat').outerHTML;
chat.push(...more); t.record(3, [['fight', 'defeated 1 안개걸음이'], ['stat', 'hp=-8'], ['infect', 'scratched by 안개걸음이']]);
d.getElementById('chat').innerHTML = chat.map((m, i) => `<div class="mes" mesid="${i}" is_user="${m.is_user}"><div class="mes_block"><div class="ch_name"><span class="name_text">${m.name}</span></div><div class="mes_text"><p>${m.mes}</p></div></div></div>`).join('');
F.draw(); await wait(300); big.hydrate(); await wait(50);
out.apoc = d.getElementById('chat').outerHTML;
out.head2 = [...d.head.querySelectorAll('style')].map((x) => x.outerHTML).join('\n');
writeFileSync('/home/claude/shots/dump.json', JSON.stringify(out));
console.log(out.apoc.length, (out.apoc.match(/mb5-card/g) || []).length);
process.exit(0);
