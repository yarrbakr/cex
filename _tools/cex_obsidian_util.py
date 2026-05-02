#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cex_obsidian_util -- shared Obsidian launch + detection utility.

Single source of truth for finding, launching, and firing URIs at
Obsidian. Used by cex_say_show.py (podcast playback) and
cex_podcast_setup.py (preflight validation). Cross-OS: Windows, macOS,
Linux (native + flatpak + snap).

Public API:
    is_obsidian_running() -> bool
    find_obsidian_executable() -> Optional[str]
    ensure_obsidian_running() -> None
    fire_uri(uri: str) -> None

Platform handling:
    Windows -- tasklist for detection; .lnk + LocalAppData + Programs
               + ProgramFiles for executable lookup; os.startfile for launch
    macOS   -- pgrep for detection; /Applications/Obsidian.app for lookup;
               `open -a` for launch
    Linux   -- pgrep for detection; /usr/bin, /snap/bin, flatpak for
               lookup; subprocess.Popen for launch

ASCII source per .claude/rules/ascii-code-rule.md.
"""
import os
import shutil
import subprocess
import sys
import time
import webbrowser
from pathlib import Path
from typing import Optional

IS_WINDOWS = sys.platform == "win32"
IS_MAC = sys.platform == "darwin"


def is_obsidian_running() -> bool:
    """Check if Obsidian process is alive. Cross-platform."""
    if IS_WINDOWS:
        try:
            r = subprocess.run(
                ["tasklist", "/FI", "IMAGENAME eq Obsidian.exe", "/NH"],
                capture_output=True, text=True,
            )
            return "Obsidian.exe" in r.stdout
        except FileNotFoundError:
            return False
    try:
        r = subprocess.run(["pgrep", "-x", "obsidian"], capture_output=True)
        return r.returncode == 0
    except FileNotFoundError:
        return False


def find_obsidian_executable() -> Optional[str]:
    """Locate Obsidian without hardcoding. Returns path or None.

    Search order (Windows): PATH > Desktop.lnk > Start Menu > LocalAppData
    > Programs > ProgramFiles.
    Search order (macOS): PATH > /Applications/Obsidian.app.
    Search order (Linux): PATH > /usr/bin > /snap/bin > flatpak.
    """
    found = shutil.which("obsidian")
    if found:
        return found
    if IS_WINDOWS:
        userprofile = os.environ.get("USERPROFILE", "")
        appdata = os.environ.get("APPDATA", "")
        local = os.environ.get("LOCALAPPDATA", "")
        program_files = os.environ.get("PROGRAMFILES", "")
        candidates = [
            Path(userprofile) / "Desktop" / "Obsidian.lnk",
            Path(appdata) / "Microsoft" / "Windows" / "Start Menu"
                / "Programs" / "Obsidian.lnk",
            Path(local) / "Obsidian" / "Obsidian.exe",
            Path(local) / "Programs" / "Obsidian" / "Obsidian.exe",
            Path(program_files) / "Obsidian" / "Obsidian.exe",
        ]
        for candidate in candidates:
            if candidate.exists():
                return str(candidate)
        return None
    if IS_MAC:
        app = Path("/Applications/Obsidian.app")
        if app.exists():
            return str(app)
        return None
    # Linux
    for candidate in ["/usr/bin/obsidian", "/snap/bin/obsidian"]:
        if Path(candidate).exists():
            return candidate
    try:
        r = subprocess.run(
            ["flatpak", "list", "--app", "--columns=application"],
            capture_output=True, text=True,
        )
        if r.returncode == 0 and "md.obsidian.Obsidian" in r.stdout:
            return "flatpak run md.obsidian.Obsidian"
    except FileNotFoundError:
        pass
    return None


def ensure_obsidian_running() -> None:
    """Launch Obsidian if not already running. Cross-OS, non-hardcoded.

    Idempotent: a no-op when Obsidian is already alive. Sleeps 4 s after
    spawn to give the GUI time to register the URI handler. Prints a
    [WARN] to stderr (without raising) when Obsidian is missing -- the
    caller still gets useful TTS output.
    """
    if is_obsidian_running():
        return
    exe = find_obsidian_executable()
    if not exe:
        print(
            "[WARN] Obsidian not found; visual navigation will be skipped.",
            file=sys.stderr,
        )
        return
    print("[INFO] Launching Obsidian...", file=sys.stderr)
    if IS_WINDOWS:
        os.startfile(exe)  # type: ignore[attr-defined]
    elif IS_MAC:
        subprocess.Popen(
            ["open", "-a", exe],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    else:
        if exe.startswith("flatpak"):
            parts = exe.split()
            subprocess.Popen(
                parts,
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
        else:
            subprocess.Popen(
                [exe],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
    time.sleep(4)


def fire_uri(uri: str) -> None:
    """Fire an obsidian:// URI. Cross-platform via webbrowser dispatch."""
    webbrowser.open(uri)
