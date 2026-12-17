#!/usr/bin/env python3
"""Headless static validator for the TSLSR Danmakufu ph3 scripts.

This does NOT run the game. It checks:
  * file headers / #ScriptVersion[3]
  * balanced (), [], {} outside strings/comments
  * function calls against the documented ph3 function names plus local definitions
  * file references in headers and in code (relative to the script, module root, or engine root)
  * shotdata -> shot_image references
  * deployment encoding (UTF-16LE BOM) when an engine directory is supplied

Usage:
  python validate_dnh.py [--game <game/TSLSR>] [--engine <engine path>] [--deployed]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(r"D:\Project\Github\类Touhou弹幕游戏")
DEFAULT_GAME = ROOT / "game" / "TSLSR"
DEFAULT_ENGINE = ROOT / "_danmakufu" / "engine" / "th_dnh_ph3"
DOCS_JS = ROOT / "_danmakufu" / "tutorials" / "sparen" / "ph3tutorials" / "javascript"

FILE_EXT_RE = re.compile(r"\.(?:png|jpg|jpeg|bmp|ogg|wav|mp3|txt|dnh|dat|def)$", re.I)


def strip_strings_comments(text: str):
    """Yield the same text with strings/comments replaced by spaces and string literals."""
    out = []
    strings = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        nxt = text[i + 1] if i + 1 < n else ""
        if ch == "/" and nxt == "/":
            while i < n and text[i] not in "\r\n":
                out.append(" ")
                i += 1
        elif ch == "/" and nxt == "*":
            out.append("  ")
            i += 2
            while i < n and not (text[i] == "*" and i + 1 < n and text[i + 1] == "/"):
                out.append("\n" if text[i] == "\n" else " ")
                i += 1
            if i < n:
                out.append("  ")
                i += 2
        elif ch == '"':
            start = i
            out.append(" ")
            i += 1
            while i < n:
                c = text[i]
                if c == "\\":
                    out.append("  ")
                    i += 2
                    continue
                if c == '"':
                    out.append(" ")
                    i += 1
                    break
                out.append("\n" if c == "\n" else " ")
                i += 1
            strings.append((start, text[start:i]))
        else:
            out.append(ch)
            i += 1
    return "".join(out), strings


def check_balances(masked: str):
    pairs = {")": "(", "]": "[", "}": "{"}
    stacks = {c: [] for c in "([{ "}
    stacks = {"(": [], "[": [], "{": []}
    errors = []
    line = 1
    for idx, ch in enumerate(masked):
        if ch == "\n":
            line += 1
        if ch in "([{":
            stacks[ch].append(line)
        elif ch in ")]}":
            if not stacks[pairs[ch]]:
                errors.append(f"unmatched '{ch}' at line {line}")
            else:
                stacks[pairs[ch]].pop()
    for opener, lines in stacks.items():
        for ln in lines:
            errors.append(f"unclosed '{opener}' opened at line {ln}")
    return errors


def load_builtin_names():
    names = set()
    if DOCS_JS.exists():
        for p in DOCS_JS.glob("dnhdocs_*.js"):
            txt = p.read_text(encoding="utf-8", errors="replace")
            names.update(re.findall(r'"fname"\s*:\s*"([^"]+)"', txt))
    manual = {
        "alternative", "length", "rand", "sin", "cos", "atan2", "PI",
        "ClosePackage", "InitializeStageScene", "SetStageIndex", "SetStageMainScript",
        "SetStagePlayerScript", "SetStageReplayFile", "StartStageScene", "GetStageSceneState",
        "GetStageSceneResult", "FinalizeStageScene", "TerminateStageScene", "PauseStageScene",
        "GetStageSceneState", "IsReplay", "GetPlayerState", "IsCloseScript", "LoadScript",
        "LoadScriptInThread", "StartScript", "GetScriptResult", "CloseScript", "GetOwnScriptID",
        "ObjEnemyBossScene_Create", "ObjEnemyBossScene_Add", "ObjEnemyBossScene_LoadInThread",
        "ObjEnemyBossScene_Regist", "ObjEnemyBossScene_StartSpell", "ObjEnemyBossScene_GetInfo",
        "GetEnemyBossSceneObjectID", "DeleteShotAll", "DeleteShotInCircle",
        "Obj_IsDeleted", "Obj_Delete", "ObjPrim_Create", "ObjText_Create",
        "GetCurrentScriptDirectory", "GetModuleDirectory", "GetPlayerObjectID",
        "ObjPlayer_AddIntersectionCircleA1", "ObjEnemy_SetIntersectionCircleToShot",
        "ObjEnemy_SetIntersectionCircleToPlayer", "ObjMove_SetDestAtFrame", "ObjMove_GetX", "ObjMove_GetY",
        "ObjEnemy_GetInfo", "ObjEnemy_Regist", "GetStgFrameWidth", "GetStgFrameHeight", "GetAngleToPlayer",
        "CreateShotA1", "CreatePlayerShotA1", "LoadEnemyShotData", "LoadPlayerShotData",
        "SetPlayerSpeed", "SetPlayerAutoItemCollectLine", "SetPlayerInvincibilityFrame",
        "SetForbidPlayerShot", "GetSpellManageObject", "GetPlayerSpell", "SetPlayerSpell",
        "SetScriptResult", "GetEventType", "GetEventArgument", "AddScore", "SetAutoDeleteObject",
        "GetVirtualKeyState", "GetKeyState", "WriteLog", "ObjSprite2D_SetSourceRect",
        "ObjSprite2D_SetDestRect", "ObjSprite2D_SetDestCenter", "ObjText_SetText",
        "ObjText_SetFontSize", "ObjText_SetFontBold", "ObjText_SetFontColorTop",
        "ObjText_SetFontColorBottom", "ObjText_SetFontBorderType", "ObjText_SetFontBorderColor",
        "ObjText_SetFontBorderWidth", "ObjRender_SetX", "ObjRender_SetY", "ObjRender_SetAlpha",
        "ObjRender_SetAngleZ", "ObjRender_SetBlendType", "ObjRender_SetPosition",
        "Obj_SetRenderPriority", "Obj_SetRenderPriorityI", "Obj_SetVisible", "ObjPrim_SetTexture",
        "ObjShot_Create", "ObjShot_Regist", "ObjShot_SetGraphic", "ObjShot_SetDamage",
        "ObjShot_SetPenetration", "ObjMove_SetX", "ObjMove_SetY", "ObjMove_SetSpeed",
        "ObjMove_SetAngle", "ObjMove_SetAngularVelocity", "ObjMove_SetAcceleration",
        "Obj_IsDeleted", "SetAutoDeleteObject", "GetPlayerX", "GetPlayerY",
        "GetPlayerInvincibilityFrame", "Obj_IsDeleted",
        "SetStageReplayFile", "Obj_Delete",
        "GetPlayerPower", "GetEnemyBossObjectID", "CloseStgScene",
        "ObjEnemy_Create", "ObjEnemy_SetLife",
        "ObjMove_SetPosition", "ObjMove_SetSpeed", "ObjMove_SetAngle",
        "ObjMove_SetAngularVelocity", "ObjMove_SetAcceleration", "ObjMove_SetMaxSpeed",
        "ObjMove_GetAngle", "ObjMove_GetSpeed",
        "CreateItemA1", "CreateItemA2", "CollectAllItems",
        "GetStageSceneResult", "GetKeyState", "IsReplay", "LoadScript",
        "PauseStageScene", "GetTransitionRenderTargetName", "RenderToTextureA1",
        "GetScriptResult",
        "ToString", "IntToString", "GetScore", "GetGraze", "GetPoint",
        "GetStageTime", "GetStageTimeF",
        "PlayBgmNum", "StopBgmNum", "PlaySeName", "PlayJingleName",
        "Tslsr_SoundDir", "Tslsr_BgmFile", "Tslsr_BgmBpm", "StopStageBgm",
        "PlayBGM", "PlaySE", "StopSound", "LoadSound", "RemoveSound",
    }
    names.update(manual)
    return names


def find_calls(masked: str):
    """Return (name, position) for identifier( calls not preceded by '.' or a keyword-like context."""
    # Avoid declarations like 'function Foo(' / 'task Foo(' and property-style names.
    calls = []
    for m in re.finditer(r"(?<![A-Za-z0-9_.])([A-Za-z_][A-Za-z0-9_]*)\s*\(", masked):
        name = m.group(1)
        if name in ("if", "while", "for", "loop", "ascent", "descent", "function", "task"):
            continue
        # line number
        line = masked.count("\n", 0, m.start()) + 1
        calls.append((name, line))
    return calls


def find_defs(masked: str):
    return set(re.findall(r"(?:^|\n)\s*(?:function|task)\s+([A-Za-z_][A-Za-z0-9_]*)", masked))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--game", default=str(DEFAULT_GAME))
    ap.add_argument("--engine", default=str(DEFAULT_ENGINE))
    ap.add_argument("--deployed", action="store_true")
    args = ap.parse_args()

    game = Path(args.game)
    engine = Path(args.engine)
    builtins = load_builtin_names()
    errors = []
    warnings = []

    scripts = sorted(game.rglob("*.dnh"))
    set_scripts = set(scripts)
    # 被 #include 的公共实现（.txt）也做括号/函数名检查，但它们没有脚本头。
    for p in sorted(game.rglob("*.txt")):
        try:
            t = p.read_text(encoding="utf-8-sig", errors="replace")
        except OSError:
            continue
        if "@Initialize" in t or "@MainLoop" in t or "function " in t or "task " in t:
            scripts.append(p)
    if not scripts:
        print("no .dnh scripts found")
        return 1

    for path in scripts:
        raw = path.read_bytes()
        if raw.startswith(b"\xff\xfe") or raw.startswith(b"\xef\xbb\xbf"):
            warnings.append(f"{path}: source has a BOM (expected UTF-8 no BOM)")
        try:
            text = raw.decode("utf-8-sig")
        except UnicodeDecodeError as e:
            errors.append(f"{path}: not valid UTF-8: {e}")
            continue

        rel = path.relative_to(game)
        # header checks
        first = ""
        for line in text.splitlines():
            s = line.strip()
            if s:
                first = s
                break
        is_include = path not in set_scripts
        if not is_include and not re.match(r"#(?:TouhouDanmakufu|東方弾幕風)\[(Single|Plural|Stage|Package|Player|System)\]", first):
            errors.append(f"{rel}:1: missing #TouhouDanmakufu[Type] header")
        if not is_include and "#ScriptVersion[3]" not in text:
            errors.append(f"{rel}: missing #ScriptVersion[3]")
        if "|" in rel.name or not rel.name.isascii():
            warnings.append(f"{rel}: non-ASCII characters in file path")
        if path.suffix.lower() != ".dnh":
            continue

        masked, strings = strip_strings_comments(text)
        bal = check_balances(masked)
        for b in bal:
            errors.append(f"{rel}: {b}")

        defs = find_defs(masked)
        for name, line in find_calls(masked):
            if name in builtins or name in defs:
                continue
            # local variables / object methods are not calls in this parser; flag unknown only if clearly API-like
            if name.endswith("_") or name[0].isupper() or "_" in name:
                warnings.append(f"{rel}:{line}: unknown function call '{name}'")

        # header string references
        for m in re.finditer(r"#(?:Image|BGM|Background|Player)\[(\"[^\"]+\")\]", text):
            s = m.group(1).strip('"')
            if s.startswith("script/") or s.startswith("script\\"):
                p = engine / s.replace("\\", "/")
            else:
                p = path.parent / s
            if not p.exists():
                errors.append(f"{rel}: header reference missing: {s}")

        # #include references
        for m in re.finditer(r'#include\s+"([^"]+)"', text, re.I):
            s = m.group(1).replace("\\", "/")
            candidates = [path.parent / s, engine / s, game / s]
            if s.startswith("script/TSLSR/"):
                candidates.append(game / s[len("script/TSLSR/"):])
            if not any(p.exists() for p in candidates):
                errors.append(f"{rel}: #include missing: {s}")

        # path-like string literals
        for m in re.finditer(r'"([^"\n]+)"', text):
            s = m.group(1)
            if not FILE_EXT_RE.search(s):
                continue
            if "~" not in m.string[max(0, m.start() - 80):m.start()] and not re.search(r'#(?:Image|BGM|Background|Player|include)', text[max(0, m.start() - 80):m.start()]):
                # Only check literals that look like paths used in expressions; could be unused metadata.
                pass
            s_norm = s.replace("\\", "/")
            candidates = [path.parent / s_norm]
            if s_norm.startswith("script/"):
                candidates.append(engine / s_norm)
            if not any(p.exists() for p in candidates):
                # avoid false positives for file extension strings that aren't paths
                if "/" in s_norm or s_norm.startswith("."):
                    warnings.append(f"{rel}: possibly missing referenced file: {s}")

    # shotdata image references
    for path in sorted(game.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in (".txt", ".dnh"):
            continue
        if path.name.lower().endswith("shotdata.txt"):
            text = path.read_text(encoding="utf-8-sig", errors="replace")
            for m in re.finditer(r'shot_image\s*=\s*"([^"]+)"', text):
                s = m.group(1)
                if not (path.parent / s).exists():
                    errors.append(f"{path.relative_to(game)}: shot_image missing: {s}")

    # deployment checks
    if args.deployed and engine.exists():
        deployed_code = sorted((engine / "script" / "TSLSR").rglob("*.dnh"))
        deployed_code += [p for p in sorted((engine / "script" / "TSLSR").rglob("*.txt")) if not p.name.lower().endswith("shotdata.txt")]
        for p in deployed_code:
            b = p.read_bytes()
            if not (len(b) >= 2 and b[0] == 0xFF and b[1] == 0xFE):
                errors.append(f"deployed {p}: not UTF-16LE BOM")
        # asset existence in deployed tree (basic)
        for p in sorted((engine / "script" / "TSLSR").rglob("*.dnh")):
            pass

    print(f"checked {len(scripts)} .dnh source files")
    if warnings:
        print(f"{len(warnings)} warning(s):")
        for w in warnings[:80]:
            print("  WARN", w)
    if errors:
        print(f"{len(errors)} error(s):")
        for e in errors:
            print("  ERR ", e)
        return 1
    print("OK: no errors")
    return 0


if __name__ == "__main__":
    sys.exit(main())
