#!/bin/bash
# Discordへ送信。使い方: bash kit/send.sh 本文.txt   (送信先は環境変数から読み、画面には出さない)
set -u; cd "$(dirname "$0")/.."
[ -n "${DISCORD_WEBHOOK_URL:-}" ] || { echo "DISCORD_WEBHOOK_URL が未設定"; exit 1; }
python3 -c 'import json,sys;t=open(sys.argv[1],encoding="utf-8").read().strip();assert len(t)<=2000,"本文が2000字を超えている";json.dump({"content":t,"allowed_mentions":{"parse":[]}},open("/tmp/payload.json","w"))' "$1" || exit 1
a=(-F "payload_json=</tmp/payload.json;type=application/json"); i=0
for f in out/page?.png out/news.pdf; do [ -f "$f" ] && a+=(-F "files[$i]=@$f") && i=$((i+1)); done
code=$(printf 'url = "%s"\n' "$DISCORD_WEBHOOK_URL" | curl -sS -o /dev/null -w '%{http_code}' -K - "${a[@]}" 2>/dev/null)
echo "送信結果 HTTP $code (添付${i}件)"; [[ "$code" == 2* ]]
