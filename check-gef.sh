#!/bin/sh
i=0
while [ $i -lt 10 ]; do
  i=$((i+1))
  curl -sS https://abdelrhman-diab.pages.dev/ -o /tmp/live-home.html
  vice=$(grep -c "Vice Team Leader" /tmp/live-home.html)
  team=$(grep -c "Team Leader - Festival Management" /tmp/live-home.html)
  if [ "$vice" = "0" ] && [ "$team" != "0" ]; then
    echo "live after $i tries: vice=$vice teamleader=$team"
    exit 0
  fi
  sleep 5
done
echo "not live yet: vice=$vice teamleader=$team"
exit 1
