#!/usr/bin/env bash

set -euo pipefail

windows="$(niri msg --json windows)"
[[ "$(jq 'length' <<<"$windows")" -gt 0 ]] || exit 0

index="$(
    jq -r '.[] | [(.app_id // "unknown"), (.title // "untitled")] | @tsv' <<<"$windows" |
        fuzzel --dmenu --index --width=80 --lines=12 --prompt="Window: "
)"

[[ "$index" =~ ^[0-9]+$ ]] || exit 1
window_id="$(jq -er --argjson index "$index" '.[$index].id' <<<"$windows")"
exec niri msg action focus-window --id "$window_id"
