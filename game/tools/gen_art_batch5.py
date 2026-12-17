# -*- coding: utf-8 -*-
"""Batch 5: back-view player in-game sprites (3) + ending CGs (4)."""
import base64
import os
import requests

API = "http://127.0.0.1:8888/v1/images/generations"
KEY = "sk-unsloth-b58b5b27def4c2f122b30a21ee4497d5"
MODEL = "unsloth/FLUX.2-klein-4B-GGUF"
OUT = r"D:\Project\Github\类Touhou弹幕游戏\game\art_sourse"

SPSTYLE = ("chibi anime game sprite, small full body standing, seen from behind, back view, back to viewer, "
           "looking upward, plain white background, cel-shaded anime, clean bold lineart, high detail, "
           "no text, no watermark, no logo")

JB = [
    ("Player_Reimu_Back", "1024x1024",
     "Taisho roman fantasy anime girl shrine maiden with dark blue short hair and big golden butterfly ornaments, "
     "white short-sleeve kimono top, dark navy short haori with gold lantern patterns, deep vermilion red long hakama, "
     "holding paper ofuda charms, " + SPSTYLE),
    ("Player_Marisa_Back", "1024x1024",
     "Taisho roman fantasy anime girl witch magician with long black dress and white apron, big pointed black witch hat, "
     "star-shaped hair ornament, purple ribbon, small gas lantern hanging at waist, broom stick, " + SPSTYLE),
    ("Player_Aya_Back", "1024x1024",
     "Taisho roman fantasy anime girl tenhuu newspaper reporter with short black hair, white shirt and black skirt, "
     "red necktie, black reporter hat and short cape, camera strap, " + SPSTYLE),
    ("End_Reimu", "1280x960",
     "Taisho roman night scene, a single warm glowing paper lantern hanging under wooden eaves of a small shrine corridor, "
     "pale mist, deep blue night, gentle painterly anime illustration, warm gold light, quiet mood, no people, no text, no letters"),
    ("End_Marisa", "1280x960",
     "Taisho roman indoor scene, a small unlit paper lantern on a wooden table near a window, dim room, a broom leaning at the wall, "
     "purple tints, gentle painterly anime illustration, warm gold light, quiet mood, no people, no text, no letters"),
    ("End_Aya", "1280x960",
     "Taisho roman scene, a newspaper front page on a desk with a black-and-white photo of a disappearing night street and one warm glowing lantern, "
     "ink bottle, pen, gentle painterly anime illustration, warm gold and deep blue, no readable letters, no text"),
    ("End_Extra", "1280x960",
     "Taisho roman scene, a single warm glowing lantern in a pale white-day empty street, a small sleeping bird sitting on the lantern shade, "
     "drifting white mist, pale grey-white and pale gold, gentle painterly anime illustration, no people, no text, no letters"),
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
    open(os.path.join(OUT, name + ".png"), "wb").write(d)
    print(name, "saved", len(d))


def main():
    for (name, size, prompt) in JB:
        try:
            gen_one(name, size, prompt)
        except Exception as e:
            print(name, "ERROR", e)
    print("art batch5 done")


if __name__ == "__main__":
    main()
