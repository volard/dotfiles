#!/usr/bin/python3

import json
import subprocess
import sys

import gi

gi.require_version("GioUnix", "2.0")
from gi.repository import Gio, GioUnix

response = subprocess.run(
    ["niri", "msg", "--json", "windows"], stdout=subprocess.PIPE, text=True
)
if response.returncode:
    sys.exit(response.returncode)
windows = json.loads(response.stdout)
if not windows:
    sys.exit(0)

entries = []
for window in windows:
    app_id = window.get("app_id") or "unknown"
    title = window.get("title") or "untitled"
    icons = [app_id, "application-x-executable"]
    try:
        desktop = GioUnix.DesktopAppInfo.new(app_id + ".desktop")
    except TypeError:
        desktop = None
    icon = desktop.get_icon() if desktop else None
    if isinstance(icon, Gio.ThemedIcon):
        icons = icon.get_names() + icons
    elif isinstance(icon, Gio.FileIcon):
        path = icon.get_file().get_path()
        if path:
            icons.insert(0, path)
    icons = [name.translate(str.maketrans("", "", "\0\n\r\x1f")) for name in icons]
    label = " ".join(f"{app_id}\t{title}".replace("\0", "").split())
    entries.append(f"{label}\0icon\x1f{','.join(icons)}")

selection = subprocess.run(
    ["fuzzel", "--dmenu", "--index", "--width=80", "--lines=12", "--prompt=Window: "],
    input="\n".join(entries) + "\n",
    stdout=subprocess.PIPE,
    encoding="utf-8",
)
if selection.returncode:
    sys.exit(selection.returncode)
try:
    index = int(selection.stdout.strip())
except ValueError:
    sys.exit(1)
if not 0 <= index < len(windows):
    sys.exit(1)
sys.exit(
    subprocess.run(
        ["niri", "msg", "action", "focus-window", "--id", str(windows[index]["id"])]
    ).returncode
)
