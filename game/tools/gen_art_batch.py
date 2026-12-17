# -*- coding: utf-8 -*-
"""Batch-generate TSLSR art via the local Unsloth Studio image API (FLUX.2)."""
import base64
import os
import requests

API = "http://127.0.0.1:8888/v1/images/generations"
KEY = "sk-unsloth-b58b5b27def4c2f122b30a21ee4497d5"
MODEL = "unsloth/FLUX.2-klein-4B-GGUF"
OUT = r"D:\Project\Github\类Touhou弹幕游戏\game\art_sourse"

JOB = [
    ("Titl_Key", "1280x960",
     "Taisho era Japanese town street at night, many gas lamps glowing warm gold receding into deep blue distance, cobblestone street, Taisho western wooden houses, starry deep blue night sky, warm lanterns glowing, painterly anime illustration, warm gold and deep blue palette, atmospheric, no people, no text, no UI, no letters, high detail"),
    ("Stage1_Bg", "1280x960",
     "Taisho era town outer street at night with gas lamps, low wooden houses, rail tracks in the distance, gas lamp shades shadows, deep blue night, muted low contrast center, empty playfield, painterly anime background, warm gold and deep blue palette, no people, no text, no UI, no bullets"),
    ("Player_Reimu", "1024x1024",
     "Taisho roman fantasy, shrine maiden girl, white short-sleeve kimono, vermilion red long hakama, short haori with lantern pattern, big butterfly ribbon, ofuda paper charms, golden accents, calm slightly troblesome expression, full body standing facing viewer, simple light background, soft painterly anime illustration, clean lineart, warm gold and deep blue palette, lantern motifs, high detail, no text"),
    ("Player_Marisa", "1024x1024",
     "Taisho roman fantasy, witch magician girl, black long dress with white apron, pointed witch hat, star-shaped hair ornament, small gas lantern hanging at waist, broom stick, curious confident smile, purple accents, full body standing facing viewer, simple light background, soft painterly anime illustration, clean lineart, warm gold and deep blue palette, high detail, no text"),
    ("Player_Aya", "1024x1024",
     "Taisho roman fantasy, tenhuu newspaper reporter girl, black hair, white shirt and black skirt, red necktie, reporter hat and short cape, camera, paper sheets, lively expression, full body standing facing viewer, simple light background, soft painterly anime illustration, clean lineart, warm gold and deep blue palette, high detail, no text"),
    ("Boss_Akatou", "1024x1024",
     "Taisho roman fantasy, small lantern spirit yokai child, lamp-shade hat and flame-like short hair, paper lantern cape over shoulders, holding a small paper lantern, orange warm yellow palette, naive proud smile, full body standing facing viewer, simple light background, soft painterly anime illustration, clean lineart, warm gold and deep blue palette, lantern motifs, high detail, no text"),
]


def gen_one(name, size, prompt):
    h = {"Authorization": "Bearer " + KEY}
    body = {"model": MODEL, "prompt": prompt, "size": size, "response_format": "b64_json"}
    r = requests.post(API, json=body, headers=h, timeout=600)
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
    print("art batch done")


if __name__ == "__main__":
    main()
