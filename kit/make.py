"""紙面を組み立てて画像とPDFにし、はみ出しを検査する。
使い方: python3 kit/make.py [YYYY-MM-DD]   (省略時は日本時間の今日)
入力 kit/pages.html → 出力 out/page1〜5.png, out/news.pdf, 確認用の小さな画像 /tmp/news/"""
import json, re, sys, os, glob, datetime as dt
from html import escape
from playwright.sync_api import sync_playwright
K = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(os.path.dirname(K), 'out')
rd = lambda f: open(os.path.join(K, f), encoding='utf-8').read()
JST = dt.timezone(dt.timedelta(hours=9))
D = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.datetime.now(JST).date()
COL = [('月','#27357e','#e6e8f5'),('火','#b0400b','#fae9df'),('水','#1565b3','#e1eefa'),('木','#00694f','#dcefe7'),
       ('金','#75570a','#f5eeda'),('土','#66389c','#eee6f7'),('日','#9a1f60','#f8e5ef')]
W, MAIN, TINT = COL[D.weekday()]
LIB, ICON = json.loads(rd('illust.json')), json.loads(rd('section_icons.json')); bad = []; NEAR = []

def art(m):
    k = m.group(1)
    if k not in LIB: bad.append(f'イラスト名がない: {k}'); return ''
    return f'<svg class="il k-{k}" viewBox="{LIB[k]["vb"]}">{LIB[k]["svg"]}</svg>'

def chart(m):
    a = dict(re.findall(r'(\w+)="([^"]*)"', m.group(1)))
    try:
        P = [(x.rsplit('=', 1)[0].strip(), float(x.rsplit('=', 1)[1].replace(',', ''))) for x in a['data'].split(';') if x.strip()]
        n = int(a.get('fmt', 0)); assert 2 <= len(P) <= 8
    except Exception: bad.append('chart の data は「名前=数値;名前=数値」で2〜8個、fmt は小数の桁数'); return ''
    v = [y for _, y in P]; f = lambda y: f'{y:,.{n}f}{a.get("unit","")}'; o = ''; c = len(P); step = 196 / c
    line = a.get('type') == 'line'
    if not line and min(v) > 0 and min(v) / max(v) > .95 and max(v) != min(v): NEAR.append(a.get('title', ''))
    if min(v) < 0 and not line: bad.append('負の値がある chart は type="line" にする'); return ''
    if line:
        lo, hi = min(v), max(v); q = [(6 + step * (i + .5), 88 - 56 * (y - lo) / ((hi - lo) or 1)) for i, y in enumerate(v)]
        o = f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in q)}" fill="none" stroke="var(--d)" stroke-width="2.5" stroke-linejoin="round"/>'
        for i, (x, y) in enumerate(q):
            show = i in (0, c - 1) or v[i] in (lo, hi)
            o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="var(--d)" stroke="#fff" stroke-width="2"/>'
            if show: o += f'<text x="{x:.1f}" y="{y+18 if v[i]==lo and i not in (0,c-1) else y-9:.1f}" text-anchor="middle" class="v" style="font-size:14px">{f(v[i])}</text>'
    else:
        w = min(60, step - 8); fs = 17 if c <= 3 else 12.5
        for i, y in enumerate(v):
            x = 6 + step * (i + .5); h = max(4, 74 * y / (max(v) or 1)); fill = 'var(--d)' if i == c - 1 else 'color-mix(in srgb,var(--d) 32%,#fff)'
            o += f'<path d="M{x-w/2:.1f} 108V{112-h:.1f}q0-4 4-4h{w-8:.1f}q4 0 4 4V108z" fill="{fill}"/><text x="{x:.1f}" y="{102-h:.1f}" text-anchor="middle" class="v" style="font-size:{fs}px">{f(y)}</text>'
    o += ''.join(f'<text x="{6+step*(i+.5):.1f}" y="123" text-anchor="middle" class="x" style="font-size:{11 if c<=4 else 8.5}px">{escape(l)}</text>' for i, (l, _) in enumerate(P))
    base = '' if line else '<path d="M6 108h196" stroke="#8a9490"/>'
    return f'<figure class="ch"><figcaption>{escape(a.get("title",""))}</figcaption><svg viewBox="0 0 208 128">{base}{o}</svg></figure>'

def sec(m):
    k = m.group(1).split(); s = next((ICON[x] for x in k if ICON.get(x)), '')
    return m.group(0) + (f'<svg viewBox="0 0 24 24" fill="none" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round">{s}</svg>' if s else '')

src = rd('pages.html'); parts = re.split(r'<!--PAGE (\d+)\s*(.*?)-->', src)[1:]
total = len(parts) // 3; date = f'{D.year}年{D.month}月{D.day}日 {W}曜日'; body = ''
for i in range(total):
    lab, h = parts[i*3+1], parts[i*3+2]; n = i + 1; cnt = [0]
    h = re.sub(r'<i il="([^"]*)"></i>', art, h); h = re.sub(r'<chart ([^>]*)></chart>', chart, h)
    h = h.replace('<i ar></i>', '<svg class="ar" viewBox="0 0 26 20" fill="none" stroke="var(--d)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 10h21M16 3l7 7-7 7"/></svg>')
    h = re.sub(r'<section class="([^"]*)">\s*<h2>', sec, h)
    def num(m): cnt[0] += 1; return f'<article class="big"><h3 data-n="{cnt[0]}">'
    h = re.sub(r'<article class="big">\s*<h3>', num, h)
    if n == 1:
        j = h.find('</section>') + 10
        body += f'<div class="page p1"><div class="top"><div class="day">{D.day}</div><header class="mast"><h1>Daily News</h1><p>{date}　{escape(lab)}</p></header>{h[:j]}</div><div class="in">{h[j:]}</div></div>'
    else:
        body += f'<div class="page np p{n}"><header class="mast"><h1>Daily News</h1><div class="day">{D.day}</div><p>{date}　{n} / {total}</p></header>{h}</div>'
html = f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>Daily News {D}</title><link rel="stylesheet" href="fonts.css"><link rel="stylesheet" href="style.css"><style>:root{{--d:{MAIN};--t:{TINT}}}</style></head><body>{body}</body></html>'
tmp = os.path.join(K, '_build.html'); open(tmp, 'w', encoding='utf-8').write(html)
os.makedirs(OUT, exist_ok=True); os.makedirs('/tmp/news', exist_ok=True)
for f in glob.glob(OUT + '/page*.png') + glob.glob('/tmp/news/*'): os.remove(f)
FIX = '''()=>document.querySelectorAll('.items').forEach(b=>{const a=[...b.children];a.forEach((x,i)=>{const n=a[i+1];if(!n||n.getBoundingClientRect().left>x.getBoundingClientRect().left+20)x.style.borderBottom=0})})'''
SIZE = '''e=>{const r=e.getBoundingClientRect();let m=0,wide=[];e.querySelectorAll('p,td,th,h1,h2,h3,figure').forEach(x=>{const b=x.getBoundingClientRect();if(!x.closest('.refs'))m=Math.max(m,b.bottom-r.top);if(b.right>r.right-20&&!x.closest('.top')&&!x.closest('.mast'))wide.push(x.textContent.slice(0,20))});const f=e.querySelector('.refs');return[Math.round(m),f?Math.round(f.getBoundingClientRect().top-r.top):1123,wide]}'''
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={'width': 794, 'height': 1123}, device_scale_factor=2)
    g.goto('file://' + tmp); g.evaluate('document.fonts.ready'); g.wait_for_timeout(500); g.evaluate(FIX)
    if not g.evaluate('''()=>[...document.fonts].some(f=>f.status=="loaded"&&f.family.includes("Zen"))'''): bad.append('フォントが読み込めていない')
    for i, e in enumerate(g.query_selector_all('.page'), 1):
        m, lim, wide = e.evaluate(SIZE); lim = lim - 4 if lim < 1123 else 1105; d = m - lim
        if d > 0: bad.append(f'{i}ページ目が {d}px はみ出し(約{-(-d//17)}行分を削る)')
        elif d < -130: bad.append(f'{i}ページ目の下に {-d}px の余白(約{-d//17}行分を足す。任意)')
        if wide: bad.append(f'{i}ページ目で横にはみ出し: {wide[:3]}')
        e.screenshot(path=f'{OUT}/page{i}.png')
    g.pdf(path=OUT + '/news.pdf', width='794px', height='1123px', print_background=True)
    s = b.new_page(viewport={'width': 794, 'height': 1123}); s.goto('file://' + tmp); s.evaluate('document.fonts.ready'); s.wait_for_timeout(400); s.evaluate(FIX)
    for i, e in enumerate(s.query_selector_all('.page'), 1): e.screenshot(path=f'/tmp/news/{i}.png')
    b.close()
# --- 量と中身の検査 ---
MIN = {1: 1500, 2: 1650, 3: 1200, 4: 1650, 5: 1300}
NEED = {'world': (3, '世界情勢と経済'), 'jp': (5, '日本の主要ニュース'), 'ai': (4, 'AIニュース'), 'semi': (4, '半導体・電気電子'), 'spc': (1, '宇宙開発ニュース'), 'tr': (2, '旅行')}
EMPTY = re.compile('取得できず|確認できず|見つから|見つけられ|更新なし|動きなし|復習')
for i in range(total):
    n, h = i + 1, parts[i*3+2]; c = len(re.sub(r'\s|<[^>]*>', '', h))
    if c < MIN.get(n, 0): bad.append(f'【量不足】{n}ページ目は{c}字(最低{MIN[n]}字)')
    for k, s in re.findall(r'<section class="sec (\w+)">(.*?)</section>', h, re.S):
        a = [x for x in re.findall(r'<article class="item(?! sched)[^"]*">(.*?)</article>', s, re.S)]
        t = [re.sub(r'<[^>]*>', '', (re.findall(r'<h3>(.*?)</h3>', x, re.S) or [''])[0]) for x in a]
        empty = [x for x in t if EMPTY.search(x)]
        if empty and k != 'mus': bad.append(f'【中身なし】{n}ページ目「{empty[0]}」を、調べ直して実際の話題に差し替える')
        if k in NEED and len(a) - len(empty) < NEED[k][0]: bad.append(f'【本数不足】{NEED[k][1]}は{len(a)-len(empty)}本(最低{NEED[k][0]}本)')
    if n == 1 and D.weekday() != 6 and EMPTY.search(''.join(re.findall(r'<p class="one">(.*?)</p>|<!--', h)[:1])): bad.append('【中身なし】1ページ目が論文の紹介になっていない。kit/papers.md の在庫から選ぶ')
if NEAR and len(NEAR) == body.count('<figure class="ch">'): bad.append(f'【グラフ】どの棒グラフも高さがほぼ同じで、差が見えない: {NEAR}。差が見える数値にするか、5か月分以上の推移を type="line" で見せる')
for f in re.findall(r'<section class="flow">.*?</section>', src, re.S):
    if 'il="pinhole"' in f: bad.append('【イラスト】pinhole は文字が入った横長の図なので、3コマの絵には使わない(基礎知識だけ)')
if total != 5: bad.append(f'ページ数が {total}(5ページにする)')
size = sum(os.path.getsize(f) for f in glob.glob(OUT + '/page*.png') + [OUT + '/news.pdf']) / 1e6
print(date, f'{total}ページ 合計{size:.1f}MB'); print('\n'.join('・' + x for x in bad) if bad else '検査OK')
