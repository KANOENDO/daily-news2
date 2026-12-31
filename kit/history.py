"""履歴の確認と追記。history.json 全体を読まずに済ませるための道具。
python3 kit/history.py             … 重複チェックに必要な分だけ表示
python3 kit/history.py add f.json  … 今日(日本時間)の分を追記。f.json は {"papers":[…],"netflix":[…],"headlines":[…]}"""
import json, sys, os, datetime as dt
F = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'history.json')
H = json.load(open(F, encoding='utf-8')); T = dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).date()
if sys.argv[1:2] == ['add']:
    n = json.load(open(sys.argv[2], encoding='utf-8')); d = H.setdefault(str(T), {})
    for k in ('papers', 'netflix', 'headlines'):
        if k in n: assert isinstance(n[k], list), k + ' は配列にする'; old = d.get(k, []); d[k] = old + [x for x in n[k] if x not in old]
    json.dump(H, open(F, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('追記しました', T)
else:
    H.pop(str(T), None)  # 同じ日に作り直すとき、今日の分は重複とみなさない
    age = lambda k: (T - dt.date.fromisoformat(k)).days; P = [(k, p) for k in sorted(H) for p in H[k].get('papers', [])]
    print(f'■ 紹介済みの論文 {len(P)}本')
    for k, p in P: print(k, p.get('lab', ''), p['title'], p.get('url', ''), ('/ ' + p.get('talk', '')) if age(k) <= 7 else '')
    print('■ Netflix(60日以内)', '、'.join(x for k in sorted(H) if age(k) <= 60 for x in H[k].get('netflix', [])))
    print('■ 見出し(直近5日)')
    for k in sorted(H):
        if age(k) <= 5: print(k, ' / '.join(H[k].get('headlines', [])))
