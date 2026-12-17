# -*- coding: utf-8 -*-
"""Batch 2: character mother illustrations in a Touhou-like anime game style."""
import base64
import os
import requests

API = "http://127.0.0.1:8888/v1/images/generations"
KEY = "sk-unsloth-b58b5b27def4c2f122b30a21ee4497d5"
MODEL = "unsloth/FLUX.2-klein-4B-GGUF"
OUT = r"D:\Project\Github\类Touhou弹幕游戏\game\art_sourse"

STYLE = ("Touhou-style anime game character illustration, cel-shaded anime, clean bold lineart, "
         "large expressive eyes, layered frill details, vibrant colors, full body standing facing viewer, "
         "plain white background, high detail, no text, no watermark, no logo")

JOB = [
    ("Player_Reimu", "Taisho roman fantasy anime girl shrine maiden, dark blue short hair with big golden butterfly ornaments, white short-sleeve kimono top, deep vermilion red long hakama, dark navy short haori with gold lantern patterns, butterfly-shaped shoulder ornaments, ofuda paper charms, red ribbon on back, calm slightly troblesome face, " + STYLE),
    ("Player_Marisa", "Taisho roman fantasy anime girl witch magician, long black dress with white apron, big pointed black witch hat, star-shaped hair ornament, purple ribbon, small gas lantern hanging at waist, broom stick, curious confident smile, " + STYLE),
    ("Player_Aya", "Taisho roman fantasy anime girl tenhuu newspaper reporter, short black hair, white shirt and black skirt, red necktie, black reporter hat and short cape, camera, paper sheets, lively smile, " + STYLE),
    ("Boss_Akatou", "Taisho roman fantasy anime yokai child, lamp-shade hat, flame-orange short hair, big orange eyes, paper lantern cape over shoulders, holding a small paper lantern, naive proud smile, " + STYLE),
    ("Boss_Suzuno", "Taisho roman fantasy anime girl tram spirit station attendant, deep blue station-uniform coat, station master hat, brass bell, pocket watch, timetable ribbon, ticket, polite lonely smile, " + STYLE),
    ("Boss_Ruri", "Taisho roman fantasy anime girl shop-window doll, ceramic pale skin, glass-like silver-blue hair, deep blue and wine-red western dress, ball-jointed limbs, glass shard skirt hem, calm doll-like face, " + STYLE),
    ("Boss_Rudko", "Taisho roman fantasy anime girl printing-machine spirit, inky hands, rolled-sleeve shirt, newspaper apron skirt, lead-type hair ornaments, ink drops, printing roller, busy editor face, " + STYLE),
    ("Boss_Tomori", "Taisho roman fantasy anime girl forgotten lamp god, faded shrine maiden clothes, long hair, old lamp, old ofuda charms, only warm glowing lamp core, sad gentle face, dark blue-green palette, " + STYLE),
    ("Boss_Nagaaki", "Taisho roman fantasy anime woman the will of the street, elegant mature, golden eyes, dark purple dress, lantern-flame cloak and hair ornaments like entire street, big lamp, warm gold accents, calm motherly stubborn face, " + STYLE),
    ("Boss_Hirukari", "Taisho roman fantasy anime girl white-day counterpart, wide-brim pale sun hat and sun umbrella, pale grey-white dress, unlit lamp, sleeping bird, pale gold accents, playful face, " + STYLE),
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
    for (name, prompt) in JOB:
        try:
            gen_one(name, "1024x1024", prompt)
        except Exception as e:
            print(name, "ERROR", e)
    print("art batch2 done")


if __name__ == "__main__":
    main()
