# -*- coding: utf-8 -*-
"""BGM v2: more Touhou-style (ZUN-flavored) ORIGINAL procedural arrangements.

All melodies / progressions are generated here (no quotation of existing songs):
fast 16th arpeggios (piano-like), 8th bass pulse, kick/snare/hat drums + fills,
motif-based phrases (A-A-B + scale run), key lift in the 2nd half, harmony
voice in the chorus half.  Writes WAV masters into .music_build2/, then
ffmpeg converts them to sound/bgm/bgmNN.ogg.
"""
from math import sin, pow
from array import array
from struct import pack
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
BUILD = r"D:\Project\Github\类Touhou弹幕游戏\.music_build2"
SR = 22050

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
# ZUN-style typical progressions (generic functional progressions, not a quote)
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
        elif kind == "pulse":
            v = 1.0 if p < 0.28 else -1.0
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
    num, bpm, bpb, ib, lb, root, sname, energy = cfg
    beat = 60.0 / bpm
    bar = beat * bpb
    total = (ib + lb) * bar
    n = int(SR * total)
    buf = [0] * n
    scale = SCALES[sname]
    prog = PROGS[sname]
    third = 3 if ("min" in sname and "pent" not in sname) else (4 if sname == "major" else (3 if sname == "minpent" else 4))
    r = num * 7919 + 11
    RND[0] = num * 1231 + 7
    # motif (scale indices, 8 eighth-slots)
    mot = [2, 4, 5, 4, 6, 5, 4, 2]
    sh = num % 3
    mot = [(x + sh) % 8 for x in mot]
    # intro: arp run-up + pad
    for b in range(ib):
        t0 = b * bar
        mix(buf, t0, note(root * 0.5, bar * 0.95, "sin", 0.28))
        for iv in (0, 7):
            mix(buf, t0, note(root * 2 ** (iv / 12.0), bar * 0.92, "tri", 0.10))
        for s in range(bpb * 4):
            f = root * 2 * 2 ** (scale[min(len(scale) - 1, s * 2) % len(scale)] / 12.0)
            mix(buf, t0 + s * (beat * 0.25), note(f, beat * 0.25 * 0.6, "pulse", 0.09))
    # loop body
    for b in range(lb):
        t0 = (ib + b) * bar
        lift = 5 if b >= lb // 2 else 0          # key lift in second half
        ch = prog[b % len(prog)] + lift
        cr = root * 2 ** (ch / 12.0)
        # bass 8ths pulse (with 5th jump on slot 3/7)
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
        if b % 4 == 3:
            for s in range(4):
                mix(buf, t0 + bar - beat + s * (beat * 0.25), nz(0.05, 0.16))
        # pad
        for iv in (0, 7):
            mix(buf, t0, note(cr * 2 ** (iv / 12.0), bar * 0.95, "tri", 0.09))
        # 16th arpeggio (piano-like)
        arpc = [0, 7, 12, 7, third, 12, third + 12, 7]
        if energy >= 1:
            for s in range(bpb * 4):
                f = cr * 2 * 2 ** (arpc[s % 8] / 12.0)
                kind = "pulse" if energy == 2 else "sq"
                mix(buf, t0 + s * (beat * 0.25), note(f, beat * 0.25 * 0.55, kind, 0.085))
        # lead phrases: A-A-run / with harmony in chorus half
        if b % 4 == 3:
            # running scale end
            for s in range(bpb * 2):
                di = (len(scale) - 1 - (s % 6)) % len(scale)
                f = cr * 2 * 2 ** (scale[di] / 12.0)
                if s >= bpb:
                    f = f * 2.0
                mix(buf, t0 + s * (beat * 0.5), note(f, beat * 0.5 * 0.8, "tri" if energy < 2 else "saw", 0.24))
        else:
            for s in range(bpb * 2):
                r = (r * 1103515246 + 12345) % 2147483647
                if energy == 0 and (r % 10) < 2:
                    continue
                idx = mot[s % 8]
                octv = 2.0
                if b >= 8 and b % 2 == 1 and s >= bpb:
                    octv = 4.0
                f = cr * octv * 2 ** (scale[idx] / 12.0)
                mix(buf, t0 + s * (beat * 0.5), note(f, beat * 0.5 * 0.86, "tri" if energy < 2 else "saw", 0.25))
                if b >= lb // 2:
                    # harmony voice a third below
                    idx2 = (idx + 2) % len(scale)
                    f2 = cr * octv * 2 ** (scale[idx2] / 12.0)
                    mix(buf, t0 + s * (beat * 0.5), note(f2, beat * 0.5 * 0.8, "tri", 0.11))
    return buf


def main():
    for cfg in TRACKS:
        num = cfg[0]
        buf = gen_track(cfg)
        write_wav(os.path.join(BUILD, "bgm%02d.wav" % num), buf, SR)
        print("bgm%02d" % num, "samples", len(buf))
    print("bgm v2 done")


if __name__ == "__main__":
    main()
