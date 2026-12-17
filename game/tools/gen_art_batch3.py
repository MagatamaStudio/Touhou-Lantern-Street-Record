# -*- coding: utf-8 -*-
"""Batch 3: remaining stage backgrounds + stage-1 enemy sprites."""
import base64
import os
import requests

API = "http://127.0.0.1:8888/v1/images/generations"
KEY = "sk-unsloth-b58b5b27def4c2f122b30a21ee4497d5"
MODEL = "unsloth/FLUX.2-klein-4B-GGUF"
OUT = r"D:\Project\Github\类Touhou弹幕游戏\game\art_sourse"
BGSTYLE = ("painterly anime background, warm gold and deep blue palette, muted low contrast center, "
           "empty playfield, no people, no text, no UI, no letters, no bullets, high detail")

JOB = [
    ("Stage2_Bg", "1280x960", "Taisho era train station at night with a steam tram, old shelter, timetable board without letters, gas lamps, deep blue night, " + BGSTYLE),
    ("Stage3_Bg", "1280x960", "Taisho era town shopping street at night, glass display windows with dressed dolls and spring light, high gas lamps, brick arcade, deep blue and warm gold, " + BGSTYLE),
    ("Stage4_Bg", "1280x960", "Taisho era printing factory district at night, brick buildings, big printing rollers, stacks of newspapers, gas lamps, steam, iron gray and warm gold, " + BGSTYLE),
    ("Stage5_Bg", "1280x960", "Taisho era small shrine at night at the town edge, torii gate, stone stairs, many old lanterns glowing, old paper talismans, deep blue-green, " + BGSTYLE),
    ("Stage6_Bg", "1280x960", "Taisho era town main street at night reaching a huge lantern tower at the far end, hundreds of gas lamps, deep purple sky, warm gold, " + BGSTYLE),
    ("Extra_Bg", "1280x960", "Taisho era town street at daytime in pale white-grey light, empty white-day street, unlit gas lamps, pale gold tones, sleeping birds, painterly anime background, no people, no text, no UI, no letters, no bullets"),
    ("Ying_Wick", "1024x1024", "anime game enemy sprite, small floating flame wisp creature with a tiny lamp wick core and small eyes, glowing orance, spot glow, painterly anime illustration, plain white background, no text, no watermark"),
    ("Ying_Lantern", "1024x1024", "anime game enemy sprite, small floating paper lantern spirit with a tiny flaim and an anime face, glowing warm yellow, tassel ribbons, painterly anime illustration, plain white background, no text, no watermark"),
]


def gen_one(name, size, prompt):
    h = {"Authorization": "Bearer " + KEY}
    body = {"model": MODEL, "prompt": prompt, "size": size, "response_format": "b64_json"}
    r = requests.post(API, json=body, headers=h, timeout=900)
    if r.status_code != 200:
        print(name, "FAILED", r.status_code, r.text[:200])
        return
    j = r.json()
    item = j["data"][0]
    k = "b64_json" if "b64_json" in item else "b64_jason"
    d = base64.b64decode(item[k])
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name + ".png")
    open(p, "wb").write(d)
    print(name, "saved", len(d))


def main():
    for (name, size, prompt) in JOB:
        try:
            gen_one(name, size, prompt)
        except Exception as e:
            print(name, "ERROR", e)
    print("art batch3 done")


if __name__ == "__main__":
    main()
