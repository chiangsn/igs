#!/bin/bash
# usage: g.sh URL REGEX  -> fetch directly, then wayback if empty
url="$1"; re="$2"
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
strip(){ sed -e 's/<script[^>]*>.*<\/script>//g' -e 's/<[^>]*>/ /g' | sed 's/&nbsp;/ /g;s/&#8217;/'"'"'/g' | tr -s ' \t\n' ' '; }
code=$(curl -sL -m 30 -A "$UA" -H "Accept-Language: en-US,en;q=0.9" -o /tmp/g_$$.html -w "%{http_code}" "$url")
out=$(cat /tmp/g_$$.html | strip | grep -o -i -E ".{0,180}($re).{0,180}" | head -8)
echo "[direct $code]"; echo "$out"
if [ -z "$out" ]; then
  wb=$(curl -sL -m 40 "http://archive.org/wayback/available?url=$url" | grep -o '"url": "http://web.archive.org[^"]*"' | head -1 | cut -d'"' -f4)
  echo "[wayback $wb]"
  [ -n "$wb" ] && curl -sL -m 60 -A "$UA" "$wb" | strip | grep -o -i -E ".{0,180}($re).{0,180}" | head -8
fi
rm -f /tmp/g_$$.html
