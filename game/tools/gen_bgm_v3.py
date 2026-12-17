# -*- coding: utf-8 -*-
"""BGM v3 (formal-candidate): longer original Touhou-style arrangements.

intro 4 bars + loop 32 bars (track 17: 24 bars). Phrases of 8 bars with
motif lead (16-slot, repeated with octave lift), 16th arp, 8th bass pulse
(+5th/8ve jumps), kick/snare/hat + phrase crash, pad, harmony voice in the
last phrase, key lift (+5) in the last 8 bars, slow intro with run-up.
Writes WAV masters to .music_build3/ (SR 16000 mono); ffmpeg converts to
sound/bgm/bgmNN.ogg at 44.1k stereo.  Insync with SoundCommon: intro 4 bars,
loop 32 (17 -> 24).
"""
from math import sin
from array import array
from struct import pack
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
BUILD = r"D:\Project\Github\类Touhou弹幕游戏\.music_build3"
SR = 16000

SCALES = {
    "minor": [0, 2, 3, 5, 7, 8, 10, 12, 14, 15, 17, 19],
    "major": [0, 2, 4, 5, 7, 9, 11, 12, 14, 16, 17, 19],
    "minpent": [0, 3, 5, 7, 10, 12, 15, 17, 19, 22, 24],
    "majpent": [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24],
}
PROGS = {
    "minor": [0, 5, 8, 7, 0, 5, 10, 7],
    "major": [0, 5, 7, 5, 0, 7, 8, 5],
    "minpent": [0, 0, 5, 7, 0, 0, 8, 7],
    "majpent": [0, 5, 7, 5, 0, 7, 5, 7],
}
# (num, bpm, bpb, rootHz, scale, energy, seed)
TRACKS = [
    (1, 84, 4, 220.0, "minor", 0, 11),
    (2, 104, 4, 246.9, "majpent", 1, 23),
    (3, 132, 4, 196.0, "minpent", 1, 37),
    (4, 148, 4, 261.6, "majpent", 2, 41),
    (5, 126, 4, 174.6, "minor", 1, 53),
    (6, 156, 4, 220.0, "minpent", 2, 67),
    (7, 116, 3, 233.1, "major", 1, 71),
    (8, 146, 4, 207.6, "minor", 2, 83),
    (9, 136, 4, 164.8, "minor", 1, 97),
    (10, 160, 4, 246.9, "minpent", 2, 101),
    (11, 108, 4, 196.0, "minor", 0, 113),
    (12, 142, 4, 220.0, "minor", 2, 127),
    (13, 140, 4, 174.6, "major", 1, 131),
    (14, 168, 4, 220.0, "minpent", 2, 149),
    (15, 118, 4, 261.6, "majpent", 1, 157),
    (16, 154, 4, 293.7, "majpent", 2, 163),
    (17, 82, 4, 196.0, "major", 0, 179),
    (18, 102, 4, 220.0, "major", 1, 191),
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
        elif kind == "pulse":
            v = 1.0 if p < 0.26 else -1.0
        elif kind == "saw":
            v = 2.0 * p - 1.0
        else:
            v = sin(6.283185 * p)
        ti = float(i) / n
        e = 1.0 - 0.86 * ti
        if i < sr * 0.003:
            e = e * (i / (sr * 0.003))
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


def kik(amp=0.42):
    n = int(SR * 0.09)
    out = [0] * n
    ph = 0.0
    for i in range(n):
        ti = float(i) / n
        f = 150.0 - 95.0 * ti
        v = sin(6.283185 * (ph - int(ph)))
        out[i] = int(amp * (1.0 - 0.9 * ti) * v * 32600)
        ph = ph + f / SR
    return out


def mix(buf, t, samples):
    o = int(t * SR)
    n = len(buf)
    for i in range(len(samples)):
        j = o + i
        if 0 <= j < n:
            v = buf[j] + samples[i]
            if v > 32600:
                v = 32600
            if v < -32600:
                v = -32600
            buf[j] = v


def gen_track(cfg):
    num, bpm, bpb, root, sname, energy, seed = cfg
    ib = 4
    lb = 24 if num == 17 else 32
    beat = 60.0 / bpm
    bar = beat * bpb
    total = (ib + lb) * bar
    n = int(SR * total)
    buf = [0] * n
    scale = SCALES[sname]
    prog = PROGS[sname]
    ns = len(scale)
    third = 3 if sname in ("minor", "minpent") else 4
    r = seed * 7919 + 11
    RND[0] = seed * 1231 + 7
    # motif: 16 scale-index slots (walk around scale)
    mot = [3, 5, 6, 5, 7, 6, 5, 4, 4, 6, 7, 6, 8, 7, 6, 5]
    sh = seed % 4
    for i in range(16):
        mot[i] = (mot[i] + sh) % ns
    # intro: pad + slow lead teaser + run-up
    for b in range(ib):
        t0 = b * bar
        mix(buf, t0, note(root * 0.5, bar * 0.95, "sin", 0.26))
        for iv in (0, 7):
            mix(buf, t0, note(root * 2 ** (iv / 12.0), bar * 0.92, "tri", 0.10))
        for s in range(bpb):
            deg = scale[mot[(b * 4 + s) % 16]] + 12
            mix(buf, t0 + s * beat, note(root * 2 ** (deg / 12.0), beat * 0.85, "tri", 0.20))
        if b == ib - 1:
            for s in range(bpb * 4):
                deg = scale[min(ns - 1, s * 2) % ns] + 12
                mix(buf, t0 + s * (beat * 0.25), note(root * 2 ** (deg / 12.0), beat * 0.25 * 0.6, "pulse", 0.09))
    # loop body
    for b in range(lb):
        t0 = (ib + b) * bar
        phrase = b / 8                    # 0..3
        bInP = b % 8
        lift = 5 if b >= lb - 8 else 0
        ch = prog[b % len(prog)] + lift
        cr = root * 2 ** (ch / 12.0)
        # bass 8ths (+5th on 4th, octave on 8th)
        for s in range(bpb * 2):
            bt = t0 + s * (beat * 0.5)
            fb = cr * 0.5
            if s % 4 == 3:
                fb = cr * 0.5 * 1.5
            if s % 8 == 7:
                fb = cr * 0.5 * 2.0
            mix(buf, bt, note(fb, beat * 0.5 * 0.88, "sin", 0.30))
        # drums
        for k in range(bpb):
            bt = t0 + k * beat
            if k == 0 or k == 2:
                mix(buf, bt, kik())
            if k == 1 or k == 3:
                mix(buf, bt, nz(0.08, 0.22))
        for s in range(bpb * 4):
            if s % 2 == 0:
                mix(buf, t0 + s * (beat * 0.25), nz(0.018, 0.08))
        if bInP == 0 and b > 0:
            mix(buf, t0, nz(0.35, 0.14))
        if bInP == 7:
            for s in range(4):
                mix(buf, t0 + bar - beat + s * (beat * 0.25), nz(0.05, 0.16))
        # pad
        for iv in (0, 7):
            mix(buf, t0, note(cr * 2 ** (iv / 12.0), bar * 0.95, "tri", 0.09))
        # 16th arp (arpc rotates per phrase)
        if energy >= 1:
            arpc = [0, 7, 12, 7, third, 12, third + 12, 7]
            if phrase % 2 == 1:
                arpc = [0, 12, 7, third + 12, 12, 7, third, 7]
            kind = "pulse" if energy == 2 else "sq"
            for s in range(bpb * 4):
                f = cr * 2 * 2 ** (arpc[s % 8] / 12.0)
                mix(buf, t0 + s * (beat * 0.25), note(f, beat * 0.25 * 0.55, kind, 0.085))
        # lead: 16-slot motif on 8th grid; in-phrase last bar = run
        if bInP == 7:
            for s in range(bpb * 2):
                di = (ns - 1 - (s % 6)) % ns
                f = cr * 2 * 2 ** (scale[di] / 12.0)
                if s >= bpb:
                    f = f * 2.0
                mix(buf, t0 + s * (beat * 0.5), note(f, beat * 0.5 * 0.8, "tri" if energy < 2 else "saw", 0.24))
        else:
            for s in range(bpb * 2):
                slot = (bInP * bpb * 2 + s) % 16
                idx = mot[slot]
                octv = 2.0
                if bInP >= 4 and s >= bpb:
                    octv = 4.0
                f = cr * octv * 2 ** (scale[idx] / 12.0)
                mix(buf, t0 + s * (beat * 0.5), note(f, beat * 0.5 * 0.86, "tri" if energy < 2 else "saw", 0.25))
                if b >= lb - 8:
                    idx2 = (idx + 2) % ns
                    f2 = cr * octv * 2 ** (scale[idx2] / 12.0)
                    mix(buf, t0 + s * (beat * 0.5), note(f2, beat * 0.5 * 0.8, "tri", 0.11))
    return buf


def main():
    for cfg in TRACKS:
        num = cfg[0]
        buf = gen_track(cfg)
        write_wav(os.path.join(BUILD, "bgm%02d.wav" % num), buf, SR)
        print("bgm%02d" % num, "samples", len(buf))
    print("bgm v3 done")


if __name__ == "__main__":
    main()
