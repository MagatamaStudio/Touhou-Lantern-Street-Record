# -*- coding: utf-8 -*-
"""Batch 4: remaining 12 enemy sprite illustrations."""
import base64
import os
import requests

API = "http://127.0.0.1:8888/v1/images/generations"
KEY = "sk-unsloth-b58b5b27def4c2f122b30a21ee4497d5"
MODEL = "unsloth/FLUX.2-klein-4B-GGUF"
OUT = r"D:\Project\Github\类Touhou弹幕游戏\game\art_sourse"
TAIL = ("painterly anime illustration, plain white background, cute anime game enemy, "
        "high detail, no text, no watermark, no logo")

JOB = [
    ("Ying_Ticket", "Taisho roman fantasy anime game enemy, small floating paper ticket yokai with an anime face, red stamp, paper wings, " + TAIL),
    ("Ying_Bell", "Taisho roman fantasy anime game enemy, small floating brass bell bug yokai with little wings and an anime face, copper bell shell, " + TAIL),
    ("Ying_Butterfly", "Taisho roman fantasy anime game enemy, glass butterfly yokai with shimmering glass wings, blue-green glow, " + TAIL),
    ("Ying_Doll", "Taisho roman fantasy anime game enemy, small porcelain doll yokai, ball-jointed limbs, deep blue and wine-red dress, " + TAIL),
    ("Ying_Typebug", "Taisho roman fantasy anime game enemy, small floating lead-type block bug yokai with little legs, iron gray and ink black, " + TAIL),
    ("Ying_Gearmouse", "Taisho roman fantasy anime game enemy, small clockwork gear mouse yokai, brown gears and springs, " + TAIL),
    ("Ying_Talisman", "Taisho roman fantasy anime game enemy, old paper ofuda talisman spirit yokai with a face, faded yellow paper, " + TAIL),
    ("Ying_Darkfire", "Taisho roman fantasy anime game enemy, dark fire wisp yokai with small anime eyes, deep purple flame, " + TAIL),
    ("Ying_Streetshadow", "Taisho roman fantasy anime game enemy, small dark street shadow shadow yokai, deep blue-black, two glowing golden eyes, " + TAIL),
    ("Ying_Neongrass", "Taisho roman fantasy anime game enemy, glowing neon grass yokai, colorful glowing leaves, deep green and cyan, " + TAIL),
    ("Ying_Whitelamp", "Taisho roman fantasy anime game enemy, pale white lamp shade yokai with a small face, grey-white and pale gold, " + TAIL),
    ("Ying_Fadepaper", "Taisho roman fantasy anime game enemy, pale faded paper fly yokai with an anime face, grey-white paper, " + TAIL),
]


def gen_one(name, prompt):
    h = {"Authorization": "Bearer " + KEY}
    body = {"model": MODEL, "prompt": prompt, "size": "1024x1024", "response_format": "b64_json"}
    r = requests.post(API, json=body, headers=h, timeout=900)
    if r.status_code != 200:
        print(name, "FAILED", r.status_code, r.text[:200])
        return
    j = r.json()
    item = j["data"][0]
    k = "b64_json" if "b64_json" in item else "b64_jason"
    d = base64.b64decode(item[k])
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, name + ".png"), "wb").write(d)
    print(name, "saved", len(d))


def main():
    for (name, prompt) in JOB:
        try:
            gen_one(name, prompt)
        except Exception as e:
            print(name, "ERROR", e)
    print("art batch4 done")


if __name__ == "__main__":
    main()
