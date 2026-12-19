#!/bin/sh
i=0
while [ $i -lt 12 ]; do
  i=$((i+1))
  curl -sS https://abdelrhman-diab.pages.dev/ -o /tmp/h.html
  n=$(grep -c "Sep 2023" /tmp/h.html)
  if [ "$n" != "0" ]; then break; fi
  sleep 5
done
echo "home Sep 2023 hits: $(grep -c 'Sep 2023' /tmp/h.html)"
echo "home Nov 2025 - Jul 2026 hits: $(grep -c 'Nov 2025' /tmp/h.html)"
echo "home 'Grade: In Progress': $(grep -c 'Grade: In Progress' /tmp/h.html)"
echo "home '15 core' / '75 ' / 'solutions' counts: $(grep -c '15 core' /tmp/h.html) $(grep -o '75 solutions' /tmp/h.html | wc -l) $(grep -o 'solutions' /tmp/h.html | wc -l)"
curl -sS https://abdelrhman-diab.pages.dev/cx-diagnostic-case-study/ -o /tmp/case.html
echo "case header November 2025: $(grep -c 'November 2025' /tmp/case.html)"
echo "case '15 ' hits: $(grep -o '15 operational\|15 core\|75 ' /tmp/case.html | wc -l)"
