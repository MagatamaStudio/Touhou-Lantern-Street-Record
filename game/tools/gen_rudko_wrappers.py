"""Generate the per-difficulty wrapper scripts for the Stage 4 boss (铅子)."""
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
OUT = os.path.join(ROOT, "bosses", "rudko")
DIFF_NAMES = ["Easy", "Normal", "Hard", "Lunatic"]
PHASES = [
    ("TSLSR_Rudko_NonSpell1", 0, False, "非符 1", "非符 1", "铅子 - 非符 1"),
    ("TSLSR_Rudko_Spell1", 1, False, "铅符「明日头条」", "铅符「印刷机失控」", "铅子 - 符卡 1"),
    ("TSLSR_Rudko_NonSpell2", 2, False, "非符 2", "非符 2", "铅子 - 非符 2"),
    ("TSLSR_Rudko_Final", 3, False, "铅符「全城永夜号外」", "铅符「全城永夜号外」", "铅子 - 终符"),
    ("TSLSR_Rudko_Midboss", 0, True, "非符（中 Boss）", "非符（中 Boss）", "铅子 - 中 Boss（非符 1 弱化）"),
]
TEMPLATE = """#TouhouDanmakufu[Single]
#ScriptVersion[3]
#Title["{title}"]
#Text["{text}"]
#Image["../../enemies/rudko.png"]

// 由 game/tools/gen_rudko_wrappers.py 生成，请勿手改本文件；改 RudkoCommon.txt 或生成脚本。
let gDifficulty = {diff};
let gPhase = {phase};
let gMidboss = {midboss};
#include "./RudkoCommon.txt"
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
