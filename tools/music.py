import numpy as np, wave, sys
SR = 48000

def tone(f, dur, kind="sine", a=0.01, d=0.3, vib=0.0):
    n = int(dur * SR); t = np.arange(n) / SR
    ph = 2 * np.pi * f * t + (vib * np.sin(2 * np.pi * 5 * t) if vib else 0)
    if kind == "sine": y = np.sin(ph)
    elif kind == "pluck": y = np.sin(ph) + .4 * np.sin(2 * ph) + .15 * np.sin(3 * ph)
    elif kind == "marimba": y = np.sin(ph) + .5 * np.sin(4 * ph) * np.exp(-t * 20)
    elif kind == "saw": y = 2 * ((f * t) % 1) - 1; y = y * .5 + .5 * np.sin(ph)
    elif kind == "pad": y = np.sin(ph) + .5 * np.sin(2 * ph + .3) + .25 * np.sin(3 * ph)
    elif kind == "kick": y = np.sin(2 * np.pi * (110 * np.exp(-t * 28) + 45) * t)
    elif kind == "hat":
        y = np.random.randn(n); y = np.diff(y, prepend=0)
    elif kind == "clap":
        y = np.random.randn(n)
    e = np.minimum(1, t / a) * np.exp(-t / d)
    return y * e

def midi(m): return 440 * 2 ** ((m - 69) / 12)

def render(events, D):
    buf = np.zeros(int(D * SR) + SR)
    for t, s in events:
        i = int(t * SR)
        if i < len(buf):
            j = min(len(buf), i + len(s)); buf[i:j] += s[:j - i]
    return buf[:int(D * SR)]

def save(buf, out):
    buf = buf / (abs(buf).max() + 1e-9) * .9
    w = wave.open(out, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((buf * 32767).astype("<i2").tobytes()); w.close()

def lowpass(x, k=8):
    ker = np.ones(k) / k; return np.convolve(x, ker, mode="same")

# ---------- 1) INFO: iliq, sokin, 88 bpm, C major pad + yumshoq pluck arpeggio ----------
def info(D=45):
    bpm = 88; beat = 60 / bpm; ev = []
    chords = [[48, 55, 64], [45, 52, 60], [53, 60, 65], [43, 50, 59]]  # C, Am, F, G
    bars = int(D / (beat * 4)) + 1
    for b in range(bars):
        ch = chords[b % 4]; t0 = b * beat * 4
        for m in ch:
            ev.append((t0, tone(midi(m), beat * 4.2, "pad", a=.6, d=3.0) * .22))
        arp = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 12, ch[0] + 24, ch[1] + 12]
        for k, m in enumerate(arp):
            ev.append((t0 + k * beat / 2, tone(midi(m), .9, "pluck", a=.004, d=.35) * .35))
        ev.append((t0, tone(midi(ch[0] - 12), beat * 2, "sine", a=.02, d=1.0) * .5))
    return render(ev, D)

# ---------- 2) ILBARS: o'ynoqi, 110 bpm, pizzicato/marimba, G major, shiqildoq ----------
def ilbars(D=45):
    bpm = 110; beat = 60 / bpm; ev = []
    chords = [[55, 59, 62], [52, 55, 59], [48, 52, 55], [50, 54, 57]]  # G, Em, C, D
    melody = [74, 0, 71, 74, 79, 0, 76, 74,  72, 0, 76, 79, 76, 74, 72, 0]
    bars = int(D / (beat * 4)) + 1
    for b in range(bars):
        ch = chords[b % 4]; t0 = b * beat * 4
        for k in range(8):  # staccato pizzicato bass-chord (off-beat)
            m = ch[0] - 12 if k % 2 == 0 else ch[(k // 2) % 3]
            ev.append((t0 + k * beat / 2, tone(midi(m), .25, "pluck", a=.003, d=.09) * (.5 if k % 2 == 0 else .3)))
        for k in range(16):
            m = melody[k] + (0 if b % 4 < 2 else 0)
            if m:
                shift = [0, -3, -7, -5][b % 4]
                ev.append((t0 + k * beat / 4, tone(midi(m + shift if b % 4 else m), .3, "marimba", a=.002, d=.14) * .38))
        ev.append((t0 + beat * 3.5, tone(1500, .05, "hat", a=.001, d=.02) * .25))
    return render(ev, D)

# ---------- 3) LAYFXAK: energik, 124 bpm, kick + hat + arp bass, A minor ----------
def layfxak(D=45):
    bpm = 124; beat = 60 / bpm; ev = []
    roots = [45, 41, 36, 43]  # A, F, C, G
    bars = int(D / (beat * 4)) + 1
    for b in range(bars):
        r = roots[b % 4]; t0 = b * beat * 4
        for k in range(4):
            ev.append((t0 + k * beat, tone(60, .35, "kick", a=.001, d=.14) * .9))
        for k in range(8):
            ev.append((t0 + k * beat / 2 + beat / 4, tone(8000, .08, "hat", a=.001, d=.025) * .22))
        ev.append((t0 + beat, tone(200, .15, "clap", a=.001, d=.05) * .3))
        ev.append((t0 + beat * 3, tone(200, .15, "clap", a=.001, d=.05) * .3))
        pat = [0, 12, 7, 12, 0, 12, 10, 12]
        for k, o in enumerate(pat):
            ev.append((t0 + k * beat / 2, tone(midi(r + o + 12), .22, "saw", a=.004, d=.12) * .3))
        for m in (r + 24, r + 27 if b % 4 != 3 else r + 28, r + 31):
            ev.append((t0, tone(midi(m), beat * 1.9, "pad", a=.05, d=.9) * .1))
    return lowpass(render(ev, D), 3)

if __name__ == "__main__":
    for name, fn in (("info", info), ("ilbars", ilbars), ("layfxak", layfxak)):
        save(fn(45), f"music_{name}.wav")
        print("ok", name)
