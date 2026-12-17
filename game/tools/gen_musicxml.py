# -*- coding: utf-8 -*-
"""Generate multi-part MusicXML 4.0 scores for the 18 TSLSR BGM cues.

ORIGINAL material (gen_bgm_v3 tables). 11 parts per cue:
  P1 Lead (Flute 73 / Claret 71 / Saw-Lead 81 by energy)
  P2 Piano (16th arp; slow cues 8ths)
  P3 Strim-Ensemble (pad chord per bar)
  P4 Acustic Bass (bass pulse)
  P5 Violin I (tremolo chord 8ths)
  P6 V iola (harmony a third below, last 8 bars)
  P7 Violoncello (bass half/quärter pedal)
  P8 Bass Drums (kick 36) / P9 Snare Drums (38) / P10 Hats (42) / P11 Crasch Cymbal (49)
Output: game/bgm_project/bgmNN.musicxml; intro 4 bars + loop 32 (17: 24).
"""
from math import log
import os

ROOT = r"D:\Project\Github\类Touhou弹幕游戏"
OUT = os.path.join(ROOT, "game", "bgm_project")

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
TRACKS = [
    (1, "灯影夜行 ～ Lanterns of the Bygone Street", 84, 4, 220.0, "minor", 0, 11),
    (2, "灯下の三人", 104, 4, 246.9, "majpent", 1, 23),
    (3, "宵街の灯", 132, 4, 196.0, "minpent", 1, 37),
    (4, "小灯のひとりごと", 148, 4, 261.6, "majpent", 2, 41),
    (5, "支線の時刻表", 126, 4, 174.6, "minor", 1, 53),
    (6, "終電は来ない", 156, 4, 220.0, "minpent", 2, 67),
    (7, "硝子越しの夢", 116, 3, 233.1, "major", 1, 71),
    (8, "陳列された昨日", 146, 4, 207.6, "minor", 2, 83),
    (9, "活字の海", 136, 4, 164.8, "minor", 1, 97),
    (10, "号外・永夜", 160, 4, 246.9, "minpent", 2, 101),
    (11, "忘れられた社", 108, 4, 196.0, "minor", 0, 113),
    (12, "消えない灯", 142, 4, 220.0, "minor", 2, 127),
    (13, "百灯の街", 140, 4, 174.6, "major", 1, 131),
    (14, "長明 ～ The Street That Never Sleeps", 168, 4, 220.0, "minpent", 2, 149),
    (15, "白昼の踏切", 118, 4, 261.6, "majpent", 1, 157),
    (16, "昼灯 ～ Lamp Unlit", 154, 4, 293.7, "majpent", 2, 163),
    (17, "街の終わりに", 82, 4, 196.0, "major", 0, 179),
    (18, "灯を消す日", 102, 4, 220.0, "major", 1, 191),
]
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
DUR = {"w": 32, "dh": 24, "h": 16, "q": 8, "e": 4, "s": 2}
TYP = {"w": "whole", "dh": "half", "h": "half", "q": "quarter", "e": "eighth", "s": "16th"}


def hz_to_midi(hz):
    return int(69.0 + 12.0 * log(hz / 440.0, 2.0) + 0.5)


def pitch_xml(midi):
    nm = NOTES[midi % 12]
    octv = midi // 12 - 1
    s = "<pitch><step>%s</step>" % nm[0]
    if len(nm) > 1:
        s = s + "<alter>1</alter>"
    return s + "<octave>%d</octave></pitch>" % octv


def note_xml(midi, dname, voice, chord=False, dots=0):
    s = "<note>"
    if chord:
        s = s + "<chord/>"
    s = s + pitch_xml(midi)
    s = s + "<duration>%d</duration>" % DUR[dname]
    s = s + "<voice>%s</voice>" % voice
    s = s + "<type>%s</type>" % TYP[dname]
    for _ in range(dots):
        s = s + "<dot/>"
    return s + "<staff>1</staff></note>"


def rest_xml(dname, voice, dots=0):
    s = "<note><rest/><duration>%d</duration>" % DUR[dname]
    s = s + "<voice>%s</voice>" % voice
    s = s + "<type>%s</type>" % TYP[dname]
    for _ in range(dots):
        s = s + "<dot/>"
    return s + "<staff>1</staff></note>"


def perc_xml(dname, pid, voice, dots=0):
    s = "<note><unpitched><display-step>G</display-step><display-octave>5</display-octave></unpitched>"
    s = s + "<duration>%d</duration>" % DUR[dname]
    s = s + "<instrument id=\"%s-I1\"/>" % pid
    s = s + "<voice>%s</voice>" % voice
    s = s + "<type>%s</type>" % TYP[dname]
    for _ in range(dots):
        s = s + "<dot/>"
    return s + "<staff>1</staff></note>"


def gen(track):
    num, title, bpm, bpb, root, sname, energy, seed = track
    scale = SCALES[sname]
    prog = PROGS[sname]
    ns = len(scale)
    ib = 4
    lb = 24 if num == 17 else 32
    rootm = hz_to_midi(root)
    third = 3 if sname in ("minor", "minpent") else 4
    keyfifths = 1 if sname in ("major", "majpent") else -1
    if num in (1, 11, 12):
        keyfifths = 0
    mot = [3, 5, 6, 5, 7, 6, 5, 4, 4, 6, 7, 6, 8, 7, 6, 5]
    sh = seed % 4
    for i in range(16):
        mot[i] = (mot[i] + sh) % ns
    ml = bpb * 8
    fullDur = "w" if ml == 32 else "dh"

    if energy == 2:
        lead_pg, lead_nm = 81, "Saw Leade"
    elif energy == 1:
        lead_pg, lead_nm = 71, "Clarinet"
    else:
        lead_pg, lead_nm = 73, "Flute"

    # (id, name, abbr, program, kind, unpitched)
    parts = [
        ("P1", lead_nm, lead_nm + ".", lead_pg, "pitched", 0),
        ("P2", "Piano", "Pno.", 1, "pitched", 0),
        ("P3", "Strim-Ensemble", "Strim.", 49, "pitched", 0),
        ("P4", "Acustic Bass", "Bass.", 32, "pitched", 0),
        ("P5", "Violin I", "Vln.I", 41, "pitched", 0),
        ("P6", "Viola", "Vla.", 42, "pitched", 0),
        ("P7", "Violoncello", "Vlc.", 43, "pitched", 0),
        ("P8", "Bass Drums", "B.Drm.", 1, "perc", 36),
        ("P9", "Snare Drums", "S.Drm.", 1, "perc", 38),
        ("P10", "Hats", "Hat.", 1, "perc", 42),
        ("P11", "Crasch Cymbal", "Crc.", 1, "perc", 49),
    ]

    chords = []
    for tb in range(ib + lb):
        if tb < ib:
            chords.append(rootm + prog[tb % len(prog)])
        else:
            b = tb - ib
            lift = 5 if b >= lb - 8 else 0
            chords.append(rootm + prog[b % len(prog)] + lift)

    lines = []
    a = lines.append
    a('<?xml version="1.0" encoding="UTF-8"?>')
    a('<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" "http://www.musicxml.org/dtds/partwise.dtd">')
    a('<score-partwise version="4.0">')
    a('  <work><work-title>%s</work-title></work>' % title)
    a('  <movement-title>%s</movement-title>' % title)
    a('  <identification>')
    a('    <creator type="composer">TS-LSR Project</creator>')
    a('    <encoding><software>gen_musicxml.py</software><encoding-date>2026-12-17</encoding-date></encoding>')
    a('  </identification>')
    a('  <defaults><scaling><millimeters>6.0</millimeters><tenths>40</tenths></scaling></defaults>')
    a('  <credit page="1"><credit-type>title</credit-type><credit-words default-x="600" default-y="1600" justify="center" valign="bottom" font-size="22">%s</credit-words></credit>' % title)
    a('  <credit page="1"><credit-type>composer</credit-type><credit-words default-x="1130" default-y="1500" justify="right" valign="bottom" font-size="9">TS-LSR Project</credit-words></credit>')
    a('  <part-list>')
    for (pid, pname, pabbr, ppg, pkind, punp) in parts:
        a('    <score-part id="%s">' % pid)
        a('      <part-name>%s</part-name>' % pname)
        a('      <part-abbreviation>%s</part-abbreviation>' % pabbr)
        a('      <score-instrument id="%s-I1"><instrument-name>%s</instrument-name></score-instrument>' % (pid, pname))
        if pkind == "perc":
            a('      <midi-instrument id="%s-I1"><midi-channel>10</midi-channel><midi-program>1</midi-program><midi-unpitched>%d</midi-unpitched></midi-instrument>' % (pid, punp))
        else:
            a('      <midi-instrument id="%s-I1"><midi-channel>1</midi-channel><midi-program>%d</midi-program></midi-instrument>' % (pid, ppg))
        a('    </score-part>')
    a('  </part-list>')

    for (pid, pname, pabbr, ppg, pkind, punp) in parts:
        a('  <part id="%s">' % pid)
        for tb in range(ib + lb):
            mnum = tb + 1
            cr = chords[tb]
            a('    <measure number="%d">' % mnum)
            inLoop = tb >= ib
            b = tb - ib
            bInP = b % 8 if inLoop else 0
            if mnum == 1:
                a('      <attributes>')
                a('        <divisions>8</divisions>')
                if pkind == "perc":
                    a('        <time><beats>%d</beats><beat-type>4</beat-type></time>' % bpb)
                    a('        <clef><sign>percussion</sign></clef>')
                else:
                    a('        <key><fifths>%d</fifths></key>' % keyfifths)
                    a('        <time><beats>%d</beats><beat-type>4</beat-type></time>' % bpb)
                    a('        <clef><sign>G</sign><line>2</line></clef>')
                a('      </attributes>')
                if pid == "P1":
                    a('      <direction placement="above">')
                    a('        <direction-type><metronome parentheses="no"><beat-unit>quarter</beat-unit><per-minute>%d</per-minute></metronome></direction-type>' % bpm)
                    a('        <sound tempo="%d"/>' % bpm)
                    a('      </direction>')

            # ================= notes per part =================
            if pid == "P1":
                if not inLoop:
                    for s in range(bpb):
                        deg = scale[mot[(tb * 4 + s) % 16]] + 12
                        a('      ' + note_xml(cr + deg, "q", 1))
                elif bInP == 7:
                    for s in range(bpb * 2):
                        di = (ns - 1 - (s % 6)) % ns
                        m = cr + 12 + scale[di]
                        if s >= bpb:
                            m = m + 12
                        a('      ' + note_xml(m, "e", 1))
                else:
                    for s in range(bpb * 2):
                        slot = (bInP * bpb * 2 + s) % 16
                        idx = mot[slot]
                        octv = 12 if (bInP >= 4 and s >= bpb) else 0
                        m = cr + 12 + scale[idx] + octv
                        a('      ' + note_xml(m, "e", 1))
            elif pid == "P2":
                if not inLoop:
                    if tb == ib - 1:
                        for s in range(bpb * 4):
                            di = min(ns - 1, s * 2) % ns
                            a('      ' + note_xml(cr + 12 + scale[di], "s", 1))
                    else:
                        a('      ' + rest_xml(fullDur, 1))
                elif energy >= 1:
                    phrase = b / 8
                    if phrase % 2 == 1:
                        arpc = [0, 12, 7, third + 12, 12, 7, third, 7]
                    else:
                        arpc = [0, 7, 12, 7, third, 12, third + 12, 7]
                    for s in range(bpb * 4):
                        a('      ' + note_xml(cr + 12 + arpc[s % 8], "s", 1))
                else:
                    arpc = [0, 7, third + 12, 7]
                    for s in range(bpb * 2):
                        a('      ' + note_xml(cr + 12 + arpc[s % 4], "e", 1))
            elif pid == "P3":
                tones = [cr - 12, cr - 12 + third, cr - 12 + 7]
                for i in range(3):
                    a('      ' + note_xml(tones[i], fullDur, 1, chord=(i > 0)))
            elif pid == "P4":
                if not inLoop:
                    a('      ' + note_xml(cr - 24, fullDur, 1))
                else:
                    for s in range(bpb):
                        off = 0
                        if bpb == 3:
                            if s == 2:
                                off = 7
                        else:
                            if s == 2:
                                off = 7
                            if s == 3:
                                off = 12
                        a('      ' + note_xml(cr - 24 + off, "q", 1))
            elif pid == "P5":
                # Violin I: tremolo chord 8ths (fifth + octave)
                for s in range(bpb * 2):
                    off = 7 if s % 2 == 0 else 12
                    a('      ' + note_xml(cr + 12 + off, "e", 1))
            elif pid == "P6":
                # V iola: harmony a third below, last 8 bars; rests else
                if inLoop and b >= lb - 8:
                    if bInP == 7:
                        for s in range(bpb * 2):
                            di = (ns - 1 - (s % 6) + 2) % ns
                            m = cr + 12 + scale[di]
                            if s >= bpb:
                                m = m + 12
                            a('      ' + note_xml(m, "e", 1))
                    else:
                        for s in range(bpb * 2):
                            slot = (bInP * bpb * 2 + s) % 16
                            idx = (mot[slot] + 2) % ns
                            octv = 12 if (bInP >= 4 and s >= bpb) else 0
                            a('      ' + note_xml(cr + 12 + scale[idx] + octv, "e", 1))
                else:
                    a('      ' + rest_xml(fullDur, 1))
            elif pid == "P7":
                # Violoncello pedal
                if bpb == 4:
                    a('      ' + note_xml(cr - 24, "h", 1))
                    a('      ' + note_xml(cr - 24 + 7, "h", 1))
                else:
                    a('      ' + note_xml(cr - 24, "q", 1))
                    a('      ' + note_xml(cr - 24 + 7, "q", 1))
                    a('      ' + note_xml(cr - 24, "q", 1))
            elif pid == "P8":
                # Bass Drums: kick beat 1 & 3
                if not inLoop:
                    a('      ' + rest_xml(fullDur, 1))
                else:
                    for k in range(bpb):
                        if k == 0 or k == 2:
                            a('      ' + perc_xml("q", pid, 1))
                        else:
                            a('      ' + rest_xml("q", 1))
            elif pid == "P9":
                # Snare: beat 2 & 4
                if not inLoop:
                    a('      ' + rest_xml(fullDur, 1))
                else:
                    for k in range(bpb):
                        if k == 1 or (bpb == 4 and k == 3):
                            a('      ' + perc_xml("q", pid, 1))
                        else:
                            a('      ' + rest_xml("q", 1))
            elif pid == "P10":
                # Hats: 8ths (loop only)
                if not inLoop:
                    a('      ' + rest_xml(fullDur, 1))
                else:
                    for s in range(bpb * 2):
                        a('      ' + perc_xml("e", pid, 1))
            elif pid == "P11":
                # Crasch: phrase-start bars of the loop
                if inLoop and bInP == 0:
                    a('      ' + perc_xml(fullDur, pid, 1))
                else:
                    a('      ' + rest_xml(fullDur, 1))
            a('    </measure>')
        a('  </part>')
    a('</score-partwise>')
    return "\n".join(lines) + "\n"


def main():
    os.makedirs(OUT, exist_ok=True)
    for tr in TRACKS:
        num = tr[0]
        x = gen(tr)
        p = os.path.join(OUT, "bgm%02d.musicxml" % num)
        f = open(p, "w", encoding="utf-8", newline="\n")
        f.write(x)
        f.close()
        print("bgm%02d" % num, len(x))
    print("musicxml done")


if __name__ == "__main__":
    main()
