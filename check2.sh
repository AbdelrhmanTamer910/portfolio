#!/bin/sh
i=0
while [ $i -lt 12 ]; do
  i=$((i+1))
  curl -sS https://abdelrhman-diab.pages.dev/ -o /tmp/h.html
  vice=$(grep -c "Vice Team Leader - Event Management" /tmp/h.html)
  team=$(grep -c "Team Leader - Festival Management" /tmp/h.html)
  inv=$(grep -c "Orchestrated on-ground logistics across 12 concurrent tracks" /tmp/h.html)
  if [ "$vice" != "0" ] && [ "$team" != "0" ] && [ "$inv" != "0" ]; then
    echo "live: vice=$vice team=$team bullets=$inv"
    exit 0
  fi
  sleep 5
done
echo "not live: vice=$vice team=$team bullets=$inv"
exit 1
