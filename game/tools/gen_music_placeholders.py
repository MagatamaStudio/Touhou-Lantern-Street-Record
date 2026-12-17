"""Generate placeholder audio (BGM / SE / jingles) for TSLSR.

Placeholders only: cheap synthesized tones so the audio wiring (BGM switching,
loops, SE triggers, throttling) can run before formal tracks arrive.
Formal tracks replace the files and the parameters in sound/SoundCommon.txt.
"""
from math import sin, pi, pow
from array import array
from struct import pack
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏\game\TSLSR"
SND = os.path.join(ROOT, "sound")
SR_BGM = 11025
SR_SE = 22050

# 与 SoundCommon.txt 的 BPM 表保持一致
BPM = [84, 104, 132, 148, 126, 156, 116, 146, 136, 160, 108, 142, 140, 168, 118, 154, 82, 102]


def write_wav(path, samples, sr):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    a = array("h", samples).tobytes()
    hdr = (b"RIFF" + pack("<I", 36 + len(a)) + b"WAVE" + b"fmt " +
           pack("<IHHIIHH", 16, 1, 1, sr, sr * 2, 2, 16) +
           b"data" + pack("<I", len(a)))
    f = open(path, "wb")
    f.write(hdr)
    f.write(a)
    f.close()
    print(path)


def tone(freq, dur, amp, kind, sr):
    n = int(sr * dur)
    out = []
    for i in range(n):
        ph = (i * freq / sr) % 1.0
        if kind == "sq":
            v = 1.0 if ph < 0.5 else -1.0
        elif kind == "tri":
            v = 4.0 * abs(ph - 0.5) - 1.0
        else:
            v = sin(2.0 * pi * ph)
        env = 1.0 - (float(i) / n)
        a = min(1.0, i / (sr * 0.004))
        out.append(int(amp * env * a * v * 32700))
    return out


def mix_into(buf, sr, off_sec, samples, amp):
    o = int(off_sec * sr)
    for i in range(len(samples)):
        j = o + i
        if j < len(buf):
            v = buf[j] + int(samples[i] * amp)
            if v > 32700:
                v = 32700
            if v < -32700:
                v = -32700
            buf[j] = v


def make_bgm(num, bpm):
    bar = 4.0 * 60.0 / bpm
    total = bar * 2.0
    buf = [0] * int(SR_BGM * total)
    scale = [0, 2, 4, 7, 9, 12, 14, 16]
    root = 196.0 * pow(2.0, (num * 5 % 12) / 12.0)
    # intro bar
    for b in range(4):
        semi = scale[(num * 3 + b * 2) % 8] - 5
        f = root * pow(2.0, semi / 12.0)
        mix_into(buf, SR_BGM, b * bar / 4.0, tone(f, bar / 4.0 * 0.85, 1.0, "tri", SR_BGM), 0.28)
    # loop bar
    for b in range(8):
        semi = scale[(num * 5 + b * 3) % 8]
        f = root * 2.0 * pow(2.0, semi / 12.0)
        mix_into(buf, SR_BGM, bar + b * bar / 8.0, tone(f, bar / 8.0 * 0.75, 1.0, "sq" if b % 2 == 0 else "tri", SR_BGM), 0.20)
    for b in range(4):
        mix_into(buf, SR_BGM, bar + b * bar / 4.0, tone(root * 0.5, bar / 4.0 * 0.9, 1.0, "sin", SR_BGM), 0.30)
        mix_into(buf, SR_BGM, bar + b * bar / 4.0, tone(1800.0, 0.02, 1.0, "sq", SR_BGM), 0.10)
    return buf


def make_seq(notes, sr):
    buf = [0] * int(sr * (sum(n[1] for n in notes) + 0.05))
    t = 0.0
    for (f, d, kind) in notes:
        mix_into(buf, sr, t, tone(f, d, 1.0, kind, sr), 0.4)
        t += d
    return buf


def main():
    # ---- BGM 18 首占位 ----
    for i in range(18):
        num = i + 1
        write_wav(os.path.join(SND, "bgm", "bgm%02d.wav" % num), make_bgm(num, BPM[i]), SR_BGM)

    # ---- SE 占位 ----
    se = {
        "se_shot_reimu": [(880.0, 0.035, "sq")],
        "se_shot_marisa": [(720.0, 0.035, "sq")],
        "se_shot_aya": [(1040.0, 0.035, "sq")],
        "se_graze": [(1600.0, 0.05, "sin")],
        "se_hitplayer": [(160.0, 0.12, "sq"), (90.0, 0.15, "sq")],
        "se_bomb_reimu": [(330.0, 0.10, "tri"), (440.0, 0.10, "tri"), (660.0, 0.25, "tri")],
        "se_bomb_marisa": [(260.0, 0.12, "sq"), (390.0, 0.12, "sq"), (520.0, 0.2, "sq")],
        "se_bomb_aya": [(440.0, 0.08, "tri"), (590.0, 0.08, "tri"), (880.0, 0.2, "tri")],
        "se_enemy_shot": [(200.0, 0.03, "sq")],
        "se_break_s": [(520.0, 0.04, "sq"), (260.0, 0.08, "sq")],
        "se_break_m": [(420.0, 0.05, "sq"), (210.0, 0.14, "sq")],
        "se_midboss_out": [(600.0, 0.1, "tri"), (450.0, 0.1, "tri"), (300.0, 0.15, "tri")],
        "se_spell_declare": [(440.0, 0.07, "tri"), (660.0, 0.07, "tri"), (990.0, 0.16, "tri")],
        "se_spell_get": [(660.0, 0.07, "tri"), (880.0, 0.07, "tri"), (1320.0, 0.18, "tri")],
        "se_spell_fail": [(440.0, 0.08, "sq"), (330.0, 0.08, "sq"), (220.0, 0.2, "sq")],
        "se_spell_warn": [(1400.0, 0.06, "sq"), (1400.0, 0.06, "sq")],
        "se_boss_break": [(330.0, 0.1, "sq"), (220.0, 0.1, "sq"), (150.0, 0.25, "sq")],
        "se_item_power": [(990.0, 0.05, "tri")],
        "se_item_point": [(1320.0, 0.04, "tri")],
        "se_item_frag": [(1560.0, 0.05, "tri"), (1760.0, 0.06, "tri")],
        "se_item_auto": [(990.0, 0.04, "sin")],
        "se_menu_move": [(880.0, 0.025, "sin")],
        "se_menu_ok": [(880.0, 0.04, "tri"), (1320.0, 0.06, "tri")],
        "se_menu_cancel": [(660.0, 0.05, "tri")],
        "se_pause": [(550.0, 0.06, "tri"), (440.0, 0.08, "tri")],
        "se_dialogue": [(1200.0, 0.018, "sin")],
        "se_stage_start": [(440.0, 0.08, "tri"), (660.0, 0.12, "tri")],
        "se_unlock": [(660.0, 0.08, "tri"), (880.0, 0.08, "tri"), (1320.0, 0.25, "tri")],
    }
    for name in se:
        write_wav(os.path.join(SND, "se", name + ".wav"), make_seq(se[name], SR_SE), SR_SE)

    # ---- jingles 占位 ----
    write_wav(os.path.join(SND, "jingle", "j_clear.wav"),
              make_seq([(523.0, 0.16, "tri"), (659.0, 0.16, "tri"), (784.0, 0.16, "tri"), (1046.0, 0.5, "tri")], SR_SE), SR_SE)
    write_wav(os.path.join(SND, "jingle", "j_gameover.wav"),
              make_seq([(392.0, 0.2, "tri"), (330.0, 0.2, "tri"), (262.0, 0.25, "tri"), (196.0, 0.5, "tri")], SR_SE), SR_SE)
    write_wav(os.path.join(SND, "jingle", "j_unlock.wav"),
              make_seq([(659.0, 0.12, "tri"), (880.0, 0.12, "tri"), (1320.0, 0.4, "tri")], SR_SE), SR_SE)
    write_wav(os.path.join(SND, "jingle", "j_allclear.wav"),
              make_seq([(523.0, 0.15, "tri"), (659.0, 0.15, "tri"), (784.0, 0.15, "tri"), (1046.0, 0.15, "tri"), (1318.0, 0.6, "tri")], SR_SE), SR_SE)
    print("music placeholders done")


if __name__ == "__main__":
    main()
