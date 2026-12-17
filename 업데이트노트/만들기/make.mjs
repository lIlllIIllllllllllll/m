// Renders Meatball 5 screens in jsdom with made-up data and writes their HTML for a screenshot. Made-up names only.
import { writeFileSync } from 'node:fs';
import { setup, chatOf, page, src } from '/home/claude/m5/meatball5/tests/harness.mjs';
const wait = (ms = 60) => new Promise((r) => setTimeout(r, ms));
const which = process.argv[2] ?? 'all';
const dom = page(), d = dom.window.document;
d.head.insertAdjacentHTML('beforeend', '<link id="mb4-win-css">');
d.body.insertAdjacentHTML('beforeend', '<div id="top-bar"></div><div id="sheld"><div id="form_sheld"><textarea id="send_box"></textarea></div></div><div id="extensionsMenu"></div>');
const APPS = ['scene', 'people', 'look', 'bonds', 'heart', 'mind', 'wallet', 'bag', 'stats', 'life', 'mood', 'todo', 'calendar', 'market', 'skills', 'job', 'reward', 'quest'];
const chat = chatOf([
    { user: '"라떼 한 잔이요."' }, { reply: '항구 끝 카페 「물결」. 도윤이 잔을 내려놓는다. "오늘은 하트가 잘 그려졌네요."' },
    { user: '옆 골목 잡화점에 들른다.' }, { reply: '⟦market:바다 잡화점⟧문에 달린 종이 울렸다. 선반마다 등불과 밧줄이 빼곡하다.' },
], '도윤');
const t = await setup({ apps: APPS, chat, user: '하루', char: '도윤' });
t.record(1, [['loc', '항구 마을 > 카페 「물결」'], ['with', '=도윤'], ['time', 'evening'], ['date', '11월 25일 수요일'], ['cash', '=48000'],
    ['got', '따뜻한 라떼 | from 도윤'], ['got', '은빛 열쇠'], ['got', '사과 ×3'], ['got', '손전등'], ['got', '낡은 지도'], ['got', '밧줄'],
    ['move', '도윤>하루=closer / 고마움', '"매일 와 주시는 것만으로도 힘이 돼요."'], ['move', '하루>도윤=closer / 걱정', '"무슨 일 있으면 말해 주세요."'],
    ['felt', '설렘 | 하트 라떼'], ['stat', 'energy=-10'], ['promise', '도윤>하루=일요일 저녁에 장부를 같이 보기', '"일요일 저녁, 마감 뒤에요."']]);
t.record(3, [['loc', '항구 마을 > 바다 잡화점'], ['with', '=none']]);
t.E.envOf('market').store.shops = { '바다 잡화점': [{ name: '등불', price: 12000, kg: 0.8 }, { name: '밧줄', price: 6000, kg: 1 }, { name: '쿠키', price: 2500, kg: 0.1 }, { name: '우산', price: 9000, kg: 0.5 }] };
const s = { meatball5: { v: 1, on: true, asked: true, bundle: 'rp', icons: 'pic', apps: Object.fromEntries(APPS.map((a) => [a, { on: true }])) } };
globalThis.SillyTavern = { getContext: () => ({ extensionSettings: s, saveSettingsDebounced() {}, saveMetadataDebounced() {}, chatMetadata: { meatball5: t.md }, chat: t.chat, name1: '하루', name2: '도윤', getCurrentChatId: () => 'c1', characters: [], getRequestHeaders: () => ({}) }) };
const R = { engine: t.E, isOn: (id) => APPS.includes(id), setApp: async () => '', externals: () => [], active: () => t.E.reg.list(), redrawFrame() {}, tailTodo: () => 0, tailCount: () => 0, fetchApp: async () => true };
const big = await import(src('ui/bigico.js')); const px = await import(src('ui/px.js'));
await big.load(); await px.load(); await wait(200);
const W = await import(src('ui/win.js'));
const out = {};
async function win(to) { await W.open(R, to); await wait(200); big.hydrate(); await wait(50); const el = d.getElementById('mb4-win'); return el ? el.outerHTML : ''; }
if (which === 'all' || which === 'win') {
    out.store = await win('market'); W.close();
    out.bag = await win('app:bag'); W.close();
    out.heart = await win('app:heart'); W.close();
    t.E.setWho({ mode: 'many', people: ['도윤'], noMe: false });
    out.who = await win('set:people'); W.close();
    const { keep } = await import(src('core/world.js'));
    keep(t.md, { money: { unit: '원', pay: 10000 }, jobs: [{ name: '카페 바리스타', icon: '☕', titles: ['수습', '바리스타'] }, { name: '등대지기', icon: '🗼', titles: ['견습'] }], skills: [{ name: '라떼 아트', icon: '🎨', words: ['라떼', 'latte'] }] });
    out.world = await win('set:world'); W.close();
    t.E.setWho({ mode: 'me', people: [], noMe: false });
    out.home = await win('home'); W.close();
}
// chat cards + labels
const F = await import(src('ui/frame.js'));
d.getElementById('chat').innerHTML = chat.map((m, i) => `<div class="mes" mesid="${i}" is_user="${m.is_user}"><div class="mes_block"><div class="ch_name"><span class="name_text">${m.name}</span></div><div class="mes_text"><p>${m.mes}</p></div></div></div>`).join('');
F.mount(t.E); await wait(300); big.hydrate(); await wait(50);
d.querySelector('.mes[mesid="1"] .mb4-mc-sum')?.click(); await wait(150); big.hydrate();
out.chat = d.getElementById('chat').outerHTML;
const P = await import(src('ui/panel.js'));
s.meatball5.panel = { open: true };
P.draw(t.E); await wait(300); big.hydrate();
out.panel = d.getElementById('mb4-panel')?.outerHTML ?? '';
out.head = [...d.head.querySelectorAll('style')].map((x) => x.outerHTML).join('\n');
out.rootClass = d.documentElement.className;
writeFileSync('/home/claude/shots/dump.json', JSON.stringify(out));
console.log(Object.fromEntries(Object.entries(out).map(([k, v]) => [k, v.length])));
process.exit(0);
