#!/usr/bin/env python3
# 미트볼 5 업데이트 노트: 커뮤니티 글꾸 HTML 두 벌을 만들어요.
#   post.html    — 붙여 넣을 글. 사진 자리는 IMG_01 … (커뮤니티에 사진을 올린 뒤 그 주소로 바꿔요)
#   preview.html — 미리 보기. 사진이 글 안에 들어 있어 이 파일 하나로 그대로 보여요.
import base64, pathlib
HERE = pathlib.Path(__file__).parent

CSS = """
.mbn-post{background:#fbfaf7!important;color:#26221f!important;max-width:760px;margin:0 auto;padding:34px 30px 40px;border:1px solid #e6e0d6;border-radius:14px;font-family:'Pretendard','Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif!important;line-height:1.75;font-size:15px;word-break:keep-all}
.mbn-post *{color:#26221f!important;background-color:transparent!important;box-sizing:border-box}
.mbn-post p,.mbn-post li,.mbn-post td,.mbn-post th{font-size:15px!important;line-height:1.75!important}
.mbn-post .mbn-kicker{display:inline-block;font-size:12px!important;font-weight:700;letter-spacing:.08em;color:#c56a4f!important;margin:0 0 6px}
.mbn-post h1{font-size:30px!important;font-weight:800!important;margin:0 0 6px!important;letter-spacing:-.02em;line-height:1.3!important}
.mbn-post .mbn-tagline{font-size:18px!important;font-weight:700!important;margin:0 0 8px!important;color:#c56a4f!important}
.mbn-post .mbn-meta{font-size:13px!important;color:#8a8178!important;margin:0 0 22px!important}
.mbn-post .mbn-meta *{color:#8a8178!important}
.mbn-post .mbn-lead{font-size:16px!important;margin:0 0 20px!important}
.mbn-post h2{font-size:20px!important;font-weight:800!important;margin:40px 0 12px!important;padding:0 0 8px!important;border-bottom:2px solid #26221f;line-height:1.4!important}
.mbn-post h2 .mbn-no{color:#c56a4f!important;margin-right:8px}
.mbn-post h3{font-size:16px!important;font-weight:800!important;margin:26px 0 6px!important;line-height:1.5!important}
.mbn-post figure{margin:16px 0 8px!important;padding:0!important;text-align:center}
.mbn-post figure img{max-width:100%;height:auto;border:1px solid #e6e0d6;border-radius:10px;background-color:#f4f1ec!important}
.mbn-post figure.mbn-half img{max-width:420px;width:100%}
.mbn-post figcaption{font-size:13px!important;color:#8a8178!important;margin-top:6px}
.mbn-post .mbn-box{background-color:#f3efe8!important;border-left:4px solid #e2876b;border-radius:8px;padding:12px 16px!important;margin:14px 0!important}
.mbn-post .mbn-box *{background-color:transparent!important}
.mbn-post ol,.mbn-post ul{padding-left:22px!important;margin:8px 0!important}
.mbn-post li{margin:4px 0!important}
.mbn-post table{width:100%;border-collapse:collapse;margin:10px 0 6px!important}
.mbn-post th,.mbn-post td{border:1px solid #e6e0d6;padding:8px 10px!important;text-align:left;vertical-align:top}
.mbn-post th{background-color:#f3efe8!important;font-weight:700!important;white-space:nowrap}
.mbn-post code{font-family:'D2Coding','Consolas',monospace!important;font-size:13px!important;background-color:#efe9df!important;padding:1px 6px;border-radius:4px}
.mbn-post b,.mbn-post strong{font-weight:800!important}
.mbn-post .mbn-tag{display:inline-block;font-size:12px!important;font-weight:700;padding:1px 8px;border-radius:999px;border:1px solid #d9cfc2;margin-right:4px;background-color:#ffffff!important}
.mbn-post hr{border:0;border-top:1px solid #e6e0d6;margin:30px 0!important}
.mbn-post .mbn-foot{font-size:13px!important;color:#8a8178!important}
.mbn-post .mbn-foot *{color:#8a8178!important}
.mbn-post details{border:1px solid #e6e0d6;border-radius:10px;margin:8px 0!important;padding:0 14px!important;background-color:#ffffff!important}
.mbn-post summary{cursor:pointer;padding:11px 0!important;font-size:15px!important;list-style-position:inside}
.mbn-post .mbn-sub{font-size:13px!important;color:#8a8178!important;font-weight:400}
.mbn-post table.mbn-apps{margin:0 0 12px!important}
.mbn-post table.mbn-apps th{background-color:#faf7f2!important;width:1%}
.mbn-post table.mbn-apps td{font-size:14px!important}
.mbn-post .mbn-ic{width:1%;text-align:center;white-space:nowrap}
.mbn-post a{color:#c56a4f!important;text-decoration:underline}
"""

def apps_html():
    import json
    out = []
    for sh in json.loads((HERE / 'apps.json').read_text(encoding='utf-8')):
        rows = ''.join(f'<tr><td class="mbn-ic">{i}</td><th>{n}</th><td>{d}</td></tr>' for i, n, d in sh['rows'])
        out.append(f'<details><summary><b>{sh["sh"]}</b> <span class="mbn-sub">{sh["hint"]} · {len(sh["rows"])}개</span></summary><table class="mbn-apps">{rows}</table></details>')
    return '\n'.join(out)

def body(img):
    return f"""
<div class="mbn-post">
<p class="mbn-kicker">UPDATE NOTE</p>
<h1>미트볼 5</h1>
<p class="mbn-tagline">😼 무슨 세계관이든 다 데려와 봐, 고양이 한 마리면 끝 🐈</p>
<p class="mbn-meta">2026. 12. · 실리태번 확장 · v5.2.0</p>

<p class="mbn-lead">롤플이 길어지면 날짜, 돈, 가방, 관계 같은 걸 AI가 자꾸 잊어버리죠. <b>미트볼</b>은 답이 올 때마다 무엇이 바뀌었는지 적어 두고, 코드가 더해서 지금 상태를 만들어요. 그 상태를 다음 답에 짧게 알려 줘서 이야기가 앞뒤가 맞게 이어져요.</p>
<p>미트볼 5는 4를 처음부터 다시 정리한 판이에요. 쓰고 싶은 기능만 <b>앱</b>으로 켜고, 안 켠 앱은 AI에 아무것도 보내지 않아요.</p>

<figure><img src="{img('01_hero')}" alt="채팅 옆 미트볼 패널"><figcaption>답 아래에는 읽은 변화가, 옆 패널에는 지금 상태가 보여요.</figcaption></figure>

<h2><span class="mbn-no">01</span>설치</h2>
<p>실리태번 › 확장 › <b>Install extension</b>에 이 주소 하나만 넣으면 돼요.</p>
<div class="mbn-box"><p><code>https://github.com/dfzfs/meatball5</code></p></div>
<p>게임 · 월드 · 대화 · 연출 앱까지 전부 들어 있어요. 앱은 켤 때만 일해요. 업데이트도 실리태번 확장 관리에서 한 번이면 돼요.</p>
<p>미트볼 4를 쓰고 있었다면 처음 열 때 설정과 채팅 기록을 <b>복사해서</b> 이어받아요. 4의 원래 데이터는 그대로 남아요. 둘을 같이 켜 두지는 마세요.</p>

<h2><span class="mbn-no">02</span>처음 쓰는 법</h2>
<ol>
<li><b>묶음 고르기</b> — 미트볼 › 앱스토어 맨 위에서 이야기에 맞는 묶음을 눌러요. 맞는 앱이 한 번에 켜져요.</li>
<li><b>누구를 셀지</b> — 상대 상태도 따로 세고 싶으면 설정 › 👥 인물 › 누구 상태에서 「여럿」을 골라요.</li>
<li><b>그냥 채팅하기</b> — 그다음은 평소처럼 롤플하면 돼요. 답마다 읽는 AI가 한 번 읽어요.</li>
</ol>
<table>
<tr><th>묶음</th><th>이런 이야기에</th></tr>
<tr><td>💕 기본 롤플</td><td>게임 없이 생활 · 기분 · 호감 · 관계 · 날짜만 가볍게</td></tr>
<tr><td>🏠 인생 시뮬</td><td>일하고, 배우고, 돈 벌며 하루하루 사는 이야기</td></tr>
<tr><td>🏝 자급자족</td><td>맨손으로 모으고 만들고 심고 기르는 이야기</td></tr>
<tr><td>🧟 아포칼립스</td><td>다치고, 뒤지고, 막고, 버티는 이야기</td></tr>
<tr><td>⚔ 판타지 RPG</td><td>레벨 · 장비 · 의뢰 · 가게가 있는 모험</td></tr>
</table>
<figure class="mbn-half"><img src="{img('02_bundles')}" alt="앱스토어 묶음"><figcaption>묶음을 켠 뒤에도 앱을 하나씩 끄고 켤 수 있어요.</figcaption></figure>

<h2><span class="mbn-no">03</span>주요 기능</h2>

<h3>👥 누구 상태 — 나 · 한 사람 · 여럿</h3>
<p>가방 · 지갑 · 몸과 마음 같은 상태를 나만 셀지, 상대도 같이 셀지 정해요. 「여럿」이면 나와 최대 세 명이 각자 따로 세져요. 이름을 누르면 그 사람 것이 보여요.</p>
<figure class="mbn-half"><img src="{img('03_who')}" alt="누구 상태 설정"></figure>

<h3>💗 관계와 호감</h3>
<p>누가 누구에게 다가갔는지, 물러섰는지를 대사와 함께 적어서 애정 · 신뢰를 코드가 세요. 고백이나 청혼의 답은 그 점수로 정한 확률로 주사위를 굴려요.</p>
<figure class="mbn-half"><img src="{img('06_heart')}" alt="호감"></figure>

<h3>🌍 세계 읽기</h3>
<p>카드와 최근 이야기를 한 번 읽고, 그 세계의 돈 단위 · 직업 · 재료 · 몬스터 · 위협 같은 이름을 정해 둬요(설정 › 🌍 세계). 그 뒤로 게임 앱들이 그 이름을 써요. 판타지면 「루멘」, 현대면 「원」처럼요.</p>

<h3>🛒 가게 · 🔦 뒤지기</h3>
<p>이야기 속에서 가게에 들어가면 진열대가, 버려진 건물을 뒤지면 남은 물건이 답 아래에 카드로 떠요. 누르면 돈과 물건이 한 번만 셈해지고, 다음 답이 같은 일을 또 적어도 두 번 세지 않아요.</p>
<figure><img src="{img('05_card')}" alt="가게 카드"><figcaption>가게 진열은 처음 한 번만 AI가 정해요.</figcaption></figure>
<figure><img src="{img('07_loot')}" alt="뒤지기 카드"><figcaption>무게를 보고 챙길 것만 골라요.</figcaption></figure>

<h3>🦠 감염</h3>
<p>아포칼립스에서 그 세계의 위협에게 물리거나 긁히면 이야기 시간으로 감염이 진행돼요. 잠복 → 열 → 악화 → 변이. 치료하면 멈춰요.</p>
<figure><img src="{img('08_infect')}" alt="감염 카드"></figure>

<h3>🎒 인벤토리</h3>
<p>가진 물건은 픽셀 그림으로 보여요. 이름을 보고 코드가 그림을 골라요. 마음에 안 들면 물건을 눌러 직접 바꿀 수 있어요. 무게, 들 수 있는 양, 상하는 음식도 세요.</p>
<figure class="mbn-half"><img src="{img('04_bag')}" alt="인벤토리"></figure>

<h3>💼 생활과 성장</h3>
<p>인생 시뮬에서는 일하면 시급이 지갑에 들어오고, 한 일이 기술 경험치가 되고, 성과가 쌓이면 승진해요. 하루의 바람 · 열망 · 업적으로 점수를 모아 보상 상점에서 혜택으로 바꿔요. 자급자족에서는 재료가 실제로 줄며 만들고, 밭에 심은 작물은 물 준 밤에만 자라요.</p>

<h2><span class="mbn-no">04</span>앱 전체 목록</h2>
<p>눌러서 펼쳐 보세요. 앱스토어에서 하나씩 켜고 꺼요.</p>
{apps_html()}

<h2><span class="mbn-no">05</span>알아 두면 좋은 것</h2>
<div class="mbn-box">
<p><b>비용</b> — 답마다 읽는 AI를 한 번 불러요. 앱을 많이 켜도 한 번이에요. 앱스토어의 <span class="mbn-tag">토큰 0</span> <span class="mbn-tag">조금</span> <span class="mbn-tag">누를 때만</span> 표시를 보고 골라요.</p>
</div>
<ul>
<li><b>읽는 AI</b>는 설정 › 🤖 읽는 AI에서 따로 고를 수 있어요. 가볍고 빠른 모델이면 충분해요.</li>
<li>리롤하거나 답을 지워도 상태가 꼬이지 않아요. 채팅 전체를 처음부터 다시 더하기 때문이에요.</li>
<li>틀리게 읽은 줄은 답 아래 이름표를 눌러 빼거나 고칠 수 있어요.</li>
<li>번역 확장과 같이 써도 돼요. 카드가 번역된 글 아래에도 그대로 떠요.</li>
<li>실리태번을 여러 창에 동시에 열어 두면 설정이 서로 덮어써질 수 있어요. 한 창에서 써 주세요.</li>
</ul>

<hr>
<p class="mbn-foot">물건 픽셀 그림: PixelTwemoji (CC BY 4.0) · 선 그림: Lucide (ISC)<br>사진 속 인물과 장소는 시험용으로 지어낸 거예요.</p>
</div>
"""

def page(img, title):
    return f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><title>{title}</title>
<style>{CSS}</style></head>
<body style="margin:0;padding:24px 12px;background:#ece8e1">
{body(img)}
</body></html>
"""

def as_data(name):
    b = (HERE / 'img' / f'{name}.png').read_bytes()
    return 'data:image/png;base64,' + base64.b64encode(b).decode()

nums = {n: i for i, n in enumerate(['01_hero', '02_bundles', '03_who', '04_bag', '05_card', '06_heart', '07_loot', '08_infect'], 1)}
# the paste version: only the post itself (the <style> and the box), the pictures as IMG_01 …
paste = f"<style>{CSS}</style>\n{body(lambda n: f'IMG_{nums[n]:02d}')}"
(HERE / 'post.html').write_text(paste, encoding='utf-8')
(HERE / 'preview.html').write_text(page(as_data, '미트볼 5 업데이트 노트 (미리 보기)'), encoding='utf-8')
print('ok')
