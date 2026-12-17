"""Generate Extra stage entry wrappers and Extra boss (昼灯) phase wrappers."""
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
STG_OUT = os.path.join(ROOT, "stages")
BOSS_OUT = os.path.join(ROOT, "bosses", "hirukari")

CHARS = ["Reimu", "Marisa", "Aya"]
STAGE_TEMPLATE = """#TouhouDanmakufu[Stage]
#ScriptVersion[3]
#Title["Extra　白天空街 / 电车"]
#Text["Extra　白天空街 / 电车"]
#Background["script/TSLSR/stages/NoBackground.txt"]
#System["script/TSLSR/system/TSLA_System.txt"]

// 由 game/tools/gen_extra_wrappers.py 生成，请勿手改本文件。
let gCharId = {char};
#include "./StageExtraMain.txt"
"""

PHASES = [
    ("TSLSR_Hirukari_NonSpell1", 10, "非符 1", "昼灯 - 非符 1"),
    ("TSLSR_Hirukari_SpellA", 11, "昼符「灯灭之后」", "昼灯 - 符卡 A"),
    ("TSLSR_Hirukari_SpellB", 12, "昼符「白日的空街」", "昼灯 - 符卡 B"),
    ("TSLSR_Hirukari_NonSpell2", 13, "非符 2", "昼灯 - 非符 2"),
    ("TSLSR_Hirukari_Final", 14, "昼符「熄灭也是灯」", "昼灯 - 终符"),
]
BOSS_TEMPLATE = """#TouhouDanmakufu[Single]
#ScriptVersion[3]
#Title["{title}"]
#Text["{text}"]
#Image["../../enemies/hirukari.png"]

// 由 game/tools/gen_extra_wrappers.py 生成，请勿手改本文件；改 HirukariCommon.txt 或生成脚本。
let gPhase = {phase};
#include "./HirukariCommon.txt"
"""


def main():
    os.makedirs(STG_OUT, exist_ok=True)
    os.makedirs(BOSS_OUT, exist_ok=True)
    for ci, cname in enumerate(CHARS):
        path = os.path.join(STG_OUT, "StageExtra_%s.dnh" % cname)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(STAGE_TEMPLATE.format(char=ci))
        print(path)
    for (stem, phase, title, text) in PHASES:
        path = os.path.join(BOSS_OUT, "%s.dnh" % stem)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(BOSS_TEMPLATE.format(title=title, text=text, phase=phase))
        print(path)


if __name__ == "__main__":
    main()
