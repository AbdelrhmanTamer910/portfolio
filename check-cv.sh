#!/bin/sh
i=0
while [ $i -lt 10 ]; do
  i=$((i+1))
  curl -sS -o /tmp/ev2.pdf "https://abdelrhman-diab.pages.dev/cv/event-operations.pdf?v=$(date +%s)"
  t=$(pdftotext -layout /tmp/ev2.pdf - | grep -c "Team Leader - Festival Management")
  if [ "$t" != "0" ]; then
    echo "fresh pdf live after $i tries"
    pdftotext -layout /tmp/ev2.pdf - | sed -n '/EXPERIENCE/,+4p'
    exit 0
  fi
  sleep 5
done
echo "still serving the old pdf"
pdftotext -layout /tmp/ev2.pdf - | sed -n '/EXPERIENCE/,+4p'
exit 1
