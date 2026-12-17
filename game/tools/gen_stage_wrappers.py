"""Generate Stage 1 entry wrappers: difficulty x character.

Danmakufu has no built-in difficulty / character value, so the package picks
one wrapper per combination. Each wrapper sets gDifficulty / gCharId and
includes Stage1Main.txt.
"""
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
OUT = os.path.join(ROOT, "stages")

DIFF_NAMES = ["Easy", "Normal", "Hard", "Lunatic"]
CHARS = ["Reimu", "Marisa", "Aya"]
STAGES = [
    ("1", "第一面　城郊煤气灯街"),
    ("2", "第二面　电车轨道 / 站台"),
    ("3", "第三面　百货店 / 咖啡馆"),
    ("4", "第四面　钟楼 / 报社印刷厂"),
    ("5", "第五面　旧神社 / 地下街"),
    ("6", "第六面　「不该存在的街」"),
]

TEMPLATE = """#TouhouDanmakufu[Stage]
#ScriptVersion[3]
#Title["{title}"]
#Text["{title}"]
#Background["script/TSLSR/stages/NoBackground.txt"]
#System["script/TSLSR/system/TSLA_System.txt"]

// 由 game/tools/gen_stage_wrappers.py 生成，请勿手改本文件。
let gDifficulty = {diff};
let gCharId = {char};
#include "./Stage1Main.txt"
"""


def main():
    os.makedirs(OUT, exist_ok=True)
    for (stage, title) in STAGES:
        for di, dname in enumerate(DIFF_NAMES):
            for ci, cname in enumerate(CHARS):
                content = TEMPLATE.format(diff=di, char=ci, title=title)
                path = os.path.join(OUT, "Stage%s_%s_%s.dnh" % (stage, dname, cname))
                with open(path, "w", encoding="utf-8", newline="\n") as f:
                    f.write(content)
                print(path)


if __name__ == "__main__":
    main()
