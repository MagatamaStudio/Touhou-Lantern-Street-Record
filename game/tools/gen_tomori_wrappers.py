"""Generate the per-difficulty wrapper scripts for the Stage 5 boss (灯守)."""
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
OUT = os.path.join(ROOT, "bosses", "tomori")
DIFF_NAMES = ["Easy", "Normal", "Hard", "Lunatic"]
PHASES = [
    ("TSLSR_Tomori_NonSpell1", 0, False, "非符 1", "非符 1", "灯守 - 非符 1"),
    ("TSLSR_Tomori_Spell1", 1, False, "旧符「被遗忘的灯」", "旧符「记忆的残焰」", "灯守 - 符卡 1"),
    ("TSLSR_Tomori_NonSpell2", 2, False, "非符 2", "非符 2", "灯守 - 非符 2"),
    ("TSLSR_Tomori_Final", 3, False, "旧符「最后一盏不灭灯」", "旧符「最后一盏不灭灯」", "灯守 - 终符"),
    ("TSLSR_Tomori_Midboss", 0, True, "非符（中 Boss）", "非符（中 Boss）", "灯守 - 中 Boss（非符 1 弱化）"),
]
TEMPLATE = """#TouhouDanmakufu[Single]
#ScriptVersion[3]
#Title["{title}"]
#Text["{text}"]
#Image["../../enemies/tomori.png"]

// 由 game/tools/gen_tomori_wrappers.py 生成，请勿手改本文件；改 TomoriCommon.txt 或生成脚本。
let gDifficulty = {diff};
let gPhase = {phase};
let gMidboss = {midboss};
#include "./TomoriCommon.txt"
"""


def main():
    os.makedirs(OUT, exist_ok=True)
    for (stem, phase, midboss, title_en, title_hl, text) in PHASES:
        for di, dname in enumerate(DIFF_NAMES):
            title = title_en if di < 2 else title_hl
            content = TEMPLATE.format(title=title, text=text, diff=di, phase=phase,
                                      midboss="true" if midboss else "false")
            path = os.path.join(OUT, "%s_%s.dnh" % (stem, dname))
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(content)
            print(path)


if __name__ == "__main__":
    main()
