#!/usr/bin/env bash
# Retrying apt install for CI. A single hung "apt-get update" once stalled a Daily Shorts run for 90
# minutes (2026-10-07), which held the concurrency lock and made the night's last Short miss its window.
# Each attempt is time-boxed, so a hang costs minutes, not the whole run.
# 2026-10-23: the runner's default mirror (azure.archive.ubuntu.com) was slow several times in one day and failed
# runs at this step. From the 2nd attempt on, switch to the official archive.ubuntu.com mirror and force IPv4.
set -u
# 2026-10-27: skip apt entirely when every package is already on the runner (slot 9 lost two runs to a 21 minute apt hang).
missing=0
for pkg in "$@"; do dpkg -s "$pkg" >/dev/null 2>&1 || missing=1; done
if [ "$missing" -eq 0 ]; then echo "all packages already installed"; exit 0; fi
for attempt in 1 2 3; do
  if [ "$attempt" -ge 2 ]; then
    # 2026-12-12: packages.microsoft.com answered 403 and failed "apt-get update" on all attempts. Nothing here needs it.
    sudo grep -ls "packages.microsoft.com" /etc/apt/sources.list.d/* 2>/dev/null | xargs -r sudo rm -f
    for f in /etc/apt/sources.list /etc/apt/sources.list.d/*.sources /etc/apt/sources.list.d/*.list; do
      [ -f "$f" ] && sudo sed -i 's#http://azure.archive.ubuntu.com#http://archive.ubuntu.com#g' "$f"
    done
  fi
  if { sudo timeout 90 apt-get update -y -o Acquire::Retries=3 -o Acquire::http::Timeout=20 -o Acquire::ForceIPv4=true \
     && sudo timeout 300 apt-get install -y --no-install-recommends -o Acquire::ForceIPv4=true "$@"; } >/tmp/apt_out.txt 2>&1; then
    exit 0
  fi
  echo "::warning title=apt attempt $attempt::$(tail -n 4 /tmp/apt_out.txt | tr '\n' ' ' | cut -c1-400)"
  echo "apt attempt $attempt failed or timed out; retrying" >&2
  sleep 5
done
exit 1
