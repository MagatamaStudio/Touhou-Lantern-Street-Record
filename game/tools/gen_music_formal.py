# -*- coding: utf-8 -*-
"""Formal (v1) procedural BGM + SE generator for TSLSR.

BGM: intro bars + loop body, multi-voice synth (lead / pad / bass / arp / perc),
written as mono 22050 Hz WAV into <project>/.music_build/ (then ffmpeg converts
to OGG 44.1k stereo into game/TSLSR/sound/bgm/).
SE/jingles: layered sweeps/noise written to game/TSLSR/sound/se|jingle (*.wav).
BPM / bars / scales must stay in sync with sound/SoundCommon.txt.
"""
from math import sin, pow
from array import array
from struct import pack
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
BUILD = r"D:\Project\Github\类Touhou弹幕游戏\.music_build"
SR = 22050

SCALES = {
    "minor": [0, 2, 3, 5, 7, 8, 10, 12, 14, 15, 17, 19],
    "major": [0, 2, 4, 5, 7, 9, 11, 12, 14, 16, 17, 19],
    "minpent": [0, 3, 5, 7, 10, 12, 15, 17, 19, 22, 24],
    "majpent": [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24],
}
PROGS = {
    "minor": [0, 0, 7, 5],
    "major": [0, 5, 7, 5],
    "minpent": [0, 0, 7, 5],
    "majpent": [0, 5, 7, 5],
}

# (num, bpm, beatsPerBar, introBars, loopBars, rootHz, scale, energy0..2)
TRACKS = [
    (1, 84, 4, 2, 16, 220.0, "minor", 0),
    (2, 104, 4, 2, 16, 246.9, "majpent", 1),
    (3, 132, 4, 2, 16, 196.0, "minpent", 1),
    (4, 148, 4, 2, 16, 261.6, "majpent", 2),
    (5, 126, 4, 2, 16, 174.6, "minor", 1),
    (6, 156, 4, 2, 16, 220.0, "minpent", 2),
    (7, 116, 3, 2, 16, 233.1, "major", 1),
    (8, 146, 4, 2, 16, 207.6, "minor", 2),
    (9, 136, 4, 2, 16, 164.8, "minor", 1),
    (10, 160, 4, 2, 16, 246.9, "minpent", 2),
    (11, 108, 4, 2, 16, 196.0, "minor", 0),
    (12, 142, 4, 2, 16, 220.0, "minor", 2),
    (13, 140, 4, 2, 16, 174.6, "major", 1),
    (14, 168, 4, 2, 16, 220.0, "minpent", 2),
    (15, 118, 4, 2, 16, 261.6, "majpent", 1),
    (16, 154, 4, 2, 16, 293.7, "majpent", 2),
    (17, 82, 4, 2, 12, 196.0, "major", 0),
    (18, 102, 4, 2, 16, 220.0, "major", 1),
]


def write_wav(path, samples, sr):
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)
    a = array("h", samples).tobytes()
    hdr = (b"RIFF" + pack("<I", 36 + len(a)) + b"WAVE" + b"fmt " +
           pack("<IHHIIHH", 16, 1, 1, sr, sr * 2, 2, 16) + b"data" + pack("<I", len(a)))
    f = open(path, "wb")
    f.write(hdr)
    f.write(a)
    f.close()


def note(freq, dur, kind, amp, sr=SR):
    n = int(sr * dur)
    if n < 2:
        return []
    out = [0] * n
    ph = 0.0
    inc = freq / sr
    for i in range(n):
        p = ph - int(ph)
        if kind == "tri":
            v = 4.0 * abs(p - 0.5) - 1.0
        elif kind == "sq":
            v = 1.0 if p < 0.5 else -1.0
        elif kind == "saw":
            v = 2.0 * p - 1.0
        else:
            v = sin(6.283185 * p)
        ti = float(i) / n
        e = (1.0 - 0.88 * ti)
        if i < sr * 0.004:
            e = e * (i / (sr * 0.004))
        out[i] = int(amp * e * v * 32600)
        ph = ph + inc
    return out


RND = [12345]


def nz(dur, amp, sr=SR):
    n = int(sr * dur)
    out = [0] * n
    r = RND[0]
    for i in range(n):
        r = (r * 1103515246 + 12345) % 2147483647
        v = (r % 2000) / 1000.0 - 1.0
        out[i] = int(amp * (1.0 - float(i) / n) * v * 32600)
    RND[0] = r
    return out


def mix(buf, t, samples):
    o = int(t * SR)
    n = len(buf)
    for i in range(len(samples)):
        j = o + i
        if j < n and j >= 0:
            v = buf[j] + samples[i]
            if v > 32600:
                v = 32600
            if v < -32600:
                v = -32600
            buf[j] = v


def gen_track(cfg):
    num, bpm, bpb, ib, lb, root, sname, energy = cfg
    beat = 60.0 / bpm
    bar = beat * bpb
    total = (ib + lb) * bar
    n = int(SR * total)
    buf = [0] * n
    scale = SCALES[sname]
    prog = PROGS[sname]
    r = num * 7919 + 11
    RND[0] = num * 1231 + 7
    # intro bars: bass + pad + sparse lead
    for b in range(ib):
        t0 = b * bar
        mix(buf, t0, note(root * 0.5, bar * 0.95, "sin", 0.26))
        for iv in (0, 7):
            mix(buf, t0, note(root * 2 ** (iv / 12.0), bar * 0.92, "tri", 0.10))
        for s in range(bpb):
            r = (r * 1103515246 + 12345) % 2147483647
            if r % 2 == 0:
                deg = scale[(r >> 5) % len(scale)]
                mix(buf, t0 + s * beat, note(root * 2 * 2 ** (deg / 12.0), beat * 0.85, "tri", 0.20))
    # loop body
    for b in range(lb):
        t0 = (ib + b) * bar
        ch = prog[b % len(prog)]
        cr = root * 2 ** (ch / 12.0)
        for k in range(bpb):
            bt = t0 + k * beat
            fb = cr * 0.5 if k % 2 == 0 else cr * 0.5 * 1.5
            mix(buf, bt, note(fb, beat * 0.9, "sin", 0.30))
            if k == 0 or k == 2:
                mix(buf, bt, nz(0.05, 0.13))
            else:
                mix(buf, bt, nz(0.09, 0.16))
        for iv in (0, 7):
            mix(buf, t0, note(cr * 2 ** (iv / 12.0), bar * 0.95, "tri", 0.10))
        steps = bpb * 2
        for s in range(steps):
            r = (r * 1103515246 + 12345) % 2147483647
            rest = (r % 10) < (2 if energy == 0 else (1 if energy == 1 else 0))
            if rest:
                continue
            deg = scale[(r >> 7) % len(scale)]
            octv = 2.0 if (r % 5) else 4.0
            f = cr * octv * 2 ** (deg / 12.0)
            mix(buf, t0 + s * (beat * 0.5), note(f, beat * 0.5 * 0.85, "tri", 0.24))
        if energy >= 1:
            arp = [0, 7, 12, 7]
            for s in range(bpb * 4):
                f = cr * 2 * 2 ** (arp[s % 4] / 12.0)
                mix(buf, t0 + s * (beat * 0.25), note(f, beat * 0.25 * 0.5, "sq", 0.09))
    return buf


# ---------------- formal SE ----------------
def sw(kind, f0, f1, dur, amp):
    n = int(SR * dur)
    out = [0] * n
    ph = 0.0
    for i in range(n):
        ti = float(i) / n
        f = f0 + (f1 - f0) * ti
        p = ph - int(ph)
        if kind == "tri":
            v = 4.0 * abs(p - 0.5) - 1.0
        elif kind == "sq":
            v = 1.0 if p < 0.5 else -1.0
        else:
            v = sin(6.283185 * p)
        e = 1.0 - 0.9 * ti
        if i < SR * 0.002:
            e = e * (i / (SR * 0.002))
        out[i] = int(amp * e * v * 32600)
        ph = ph + f / SR
    return out


def seq(layers):
    # layers: list of (startSec, kind, f0, f1, dur, amp); kind 'n' = noise
    total = 0.0
    for (st, kd, f0, f1, du, am) in layers:
        if st + du > total:
            total = st + du
    buf = [0] * int(SR * (total + 0.03))
    for (st, kd, f0, f1, du, am) in layers:
        if kd == "n":
            s = nz(du, am)
        else:
            s = sw(kd, f0, f1, du, am)
        mix(buf, st, s)
    return buf


SE = {
    "se_shot_reimu": [(0.0, "sq", 980, 760, 0.035, 0.30)],
    "se_shot_marisa": [(0.0, "sq", 840, 620, 0.035, 0.30)],
    "se_shot_aya": [(0.0, "sq", 1120, 900, 0.035, 0.30)],
    "se_graze": [(0.0, "sin", 1700, 1400, 0.05, 0.30)],
    "se_hitplayer": [(0.0, "n", 0, 0, 0.10, 0.40), (0.03, "sq", 180, 70, 0.16, 0.35)],
    "se_bomb_reimu": [(0.0, "tri", 330, 440, 0.10, 0.32), (0.10, "tri", 440, 660, 0.12, 0.32), (0.20, "sq", 660, 990, 0.30, 0.28)],
    "se_bomb_marisa": [(0.0, "sq", 260, 390, 0.12, 0.32), (0.12, "sq", 390, 520, 0.12, 0.32), (0.24, "saw", 520, 780, 0.26, 0.28)],
    "se_bomb_aya": [(0.0, "tri", 440, 590, 0.08, 0.32), (0.08, "tri", 590, 880, 0.08, 0.32), (0.16, "sq", 880, 1320, 0.24, 0.26)],
    "se_enemy_shot": [(0.0, "sq", 220, 180, 0.03, 0.20)],
    "se_break_s": [(0.0, "n", 0, 0, 0.05, 0.30), (0.0, "sq", 520, 320, 0.09, 0.28)],
    "se_break_m": [(0.0, "n", 0, 0, 0.08, 0.34), (0.0, "sq", 420, 220, 0.15, 0.30)],
    "se_midboss_out": [(0.0, "tri", 620, 450, 0.10, 0.30), (0.10, "tri", 450, 300, 0.10, 0.30), (0.20, "sin", 300, 190, 0.18, 0.30)],
    "se_spell_declare": [(0.0, "tri", 440, 660, 0.07, 0.30), (0.07, "tri", 660, 990, 0.07, 0.30), (0.14, "tri", 990, 1320, 0.20, 0.28)],
    "se_spell_get": [(0.0, "tri", 660, 880, 0.07, 0.30), (0.07, "tri", 880, 1320, 0.07, 0.30), (0.14, "tri", 1320, 1760, 0.22, 0.30)],
    "se_spell_fail": [(0.0, "sq", 440, 330, 0.08, 0.30), (0.08, "sq", 330, 220, 0.08, 0.30), (0.16, "sin", 220, 130, 0.24, 0.30)],
    "se_spell_warn": [(0.0, "sq", 1400, 1400, 0.06, 0.30), (0.12, "sq", 1400, 1400, 0.06, 0.30)],
    "se_boss_break": [(0.0, "n", 0, 0, 0.16, 0.38), (0.02, "sq", 330, 180, 0.14, 0.32), (0.18, "sin", 150, 80, 0.28, 0.30)],
    "se_item_power": [(0.0, "tri", 990, 1320, 0.06, 0.30)],
    "se_item_point": [(0.0, "tri", 1320, 1320, 0.04, 0.26)],
    "se_item_frag": [(0.0, "tri", 1560, 1760, 0.05, 0.28), (0.05, "sin", 1760, 1980, 0.07, 0.26)],
    "se_item_auto": [(0.0, "sin", 990, 990, 0.04, 0.26)],
    "se_menu_move": [(0.0, "sin", 880, 900, 0.025, 0.22)],
    "se_menu_ok": [(0.0, "tri", 880, 880, 0.04, 0.26), (0.04, "tri", 1320, 1320, 0.07, 0.26)],
    "se_menu_cancel": [(0.0, "tri", 660, 540, 0.06, 0.24)],
    "se_pause": [(0.0, "tri", 550, 500, 0.06, 0.26), (0.06, "tri", 440, 380, 0.09, 0.24)],
    "se_dialogue": [(0.0, "sin", 1200, 1200, 0.018, 0.18)],
    "se_stage_start": [(0.0, "tri", 440, 660, 0.08, 0.28), (0.08, "tri", 660, 880, 0.14, 0.28)],
    "se_unlock": [(0.0, "tri", 660, 880, 0.08, 0.28), (0.08, "tri", 880, 1100, 0.08, 0.28), (0.16, "sin", 1320, 1320, 0.28, 0.26)],
    "se_env_lamp": [(0.0, "sin", 330, 330, 0.5, 0.20), (0.25, "sin", 440, 440, 0.5, 0.16)],
    "se_env_train": [(0.0, "sin", 880, 880, 0.4, 0.22), (0.18, "sin", 1100, 1100, 0.5, 0.18)],
    "se_env_glass": [(0.0, "tri", 1500, 1900, 0.15, 0.18), (0.12, "tri", 2000, 2400, 0.18, 0.14)],
    "se_env_press": [(0.0, "n", 0, 0, 0.12, 0.22), (0.10, "sq", 160, 140, 0.14, 0.20)],
    "se_env_shrine": [(0.0, "sin", 660, 660, 0.6, 0.20), (0.30, "sin", 990, 990, 0.7, 0.16)],
    "se_env_wind": [(0.0, "n", 0, 0, 0.6, 0.16)],
    "se_env_bird": [(0.0, "sin", 2200, 2600, 0.1, 0.14), (0.14, "sin", 2400, 2000, 0.12, 0.12)],
}
JINGLE = {
    "j_clear": [(0.0, "tri", 523, 523, 0.16, 0.30), (0.16, "tri", 659, 659, 0.16, 0.30), (0.32, "tri", 784, 784, 0.16, 0.30), (0.48, "tri", 1046, 1046, 0.55, 0.32), (0.48, "sin", 523, 523, 0.55, 0.18)],
    "j_gameover": [(0.0, "tri", 392, 392, 0.22, 0.30), (0.22, "tri", 330, 330, 0.22, 0.30), (0.44, "tri", 262, 262, 0.28, 0.30), (0.72, "sin", 196, 196, 0.55, 0.30)],
    "j_unlock": [(0.0, "tri", 659, 659, 0.12, 0.30), (0.12, "tri", 880, 880, 0.12, 0.30), (0.24, "tri", 1320, 1320, 0.45, 0.30), (0.24, "sin", 660, 660, 0.45, 0.18)],
    "j_allclear": [(0.0, "tri", 523, 523, 0.15, 0.30), (0.15, "tri", 659, 659, 0.15, 0.30), (0.30, "tri", 784, 784, 0.15, 0.30), (0.45, "tri", 1046, 1046, 0.15, 0.30), (0.60, "tri", 1318, 1318, 0.65, 0.32), (0.60, "sin", 659, 659, 0.65, 0.18)],
}


def main():
    # BGM WAV masters into build dir (ffmpeg converts to OGG afterwards)
    for cfg in TRACKS:
        num = cfg[0]
        buf = gen_track(cfg)
        write_wav(os.path.join(BUILD, "bgm%02d.wav" % num), buf, SR)
        print("bgm%02d" % num, "samples", len(buf))
    snd = os.path.join(ROOT, "sound")
    for name in SE:
        write_wav(os.path.join(snd, "se", name + ".wav"), seq(SE[name]), SR)
    for name in JINGLE:
        write_wav(os.path.join(snd, "jingle", name + ".wav"), seq(JINGLE[name]), SR)
    print("formalse done")


if __name__ == "__main__":
    main()
