"""Generate the per-difficulty wrapper scripts for the Stage 1 boss (阿灯).

Danmakufu has no built-in difficulty value, so each difficulty needs its own
entry script. The wrappers only set gDifficulty/gPhase/gMidboss and include
AkatouCommon.txt.
"""
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
OUT = os.path.join(ROOT, "bosses", "akato")

DIFF_NAMES = ["Easy", "Normal", "Hard", "Lunatic"]

PHASES = [
    # (file_stem, gPhase, gMidboss, title_easy_normal, title_hard_lunatic, text)
    ("TSLSR_Akatou_NonSpell1", 0, False, "非符 1", "非符 1", "阿灯 - 非符 1"),
    ("TSLSR_Akatou_Spell1", 1, False, "灯符「小灯初上」", "灯符「长夜引路灯」", "阿灯 - 符卡 1"),
    ("TSLSR_Akatou_NonSpell2", 2, False, "非符 2", "非符 2", "阿灯 - 非符 2"),
    ("TSLSR_Akatou_Final", 3, False, "灯符「万灯归一」", "灯符「万灯归一」", "阿灯 - 终符"),
    ("TSLSR_Akatou_Midboss", 0, True, "非符（中 Boss）", "非符（中 Boss）", "阿灯 - 中 Boss（非符 1 弱化）"),
]

TEMPLATE = """#TouhouDanmakufu[Single]
#ScriptVersion[3]
#Title["{title}"]
#Text["{text}"]
#Image["../../enemies/akato.png"]

// 由 game/tools/gen_boss_wrappers.py 生成，请勿手改本文件；改 AkatouCommon.txt 或生成脚本。
let gDifficulty = {diff};
let gPhase = {phase};
let gMidboss = {midboss};
#include "./AkatouCommon.txt"
"""


def main():
    os.makedirs(OUT, exist_ok=True)
    for (stem, phase, midboss, title_en, title_hl, text) in PHASES:
        for di, dname in enumerate(DIFF_NAMES):
            title = title_en if di < 2 else title_hl
            content = TEMPLATE.format(
                title=title,
                text=text,
                diff=di,
                phase=phase,
                midboss="true" if midboss else "false",
            )
            path = os.path.join(OUT, "%s_%s.dnh" % (stem, dname))
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(content)
            print(path)


if __name__ == "__main__":
    main()
