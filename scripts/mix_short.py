"""Final audio mix for a Deligence video: clean voice, effects and an optional music bed under a rendered picture.

Usage:
  python scripts/mix_short.py PICTURE.mp4 OUT.mp4 --voice assets/voice.wav [--sfx assets/sfx-mix.wav]
         [--music assets/music/ | track.mp3] [--turn 9.5] [--seed voice-memo] [--lufs -16] [--peak -1]

What it does (CLAUDE.md §6):
- Voice: rumble cut (80 Hz), less "mud" at 250 Hz, presence lift at 3.5 kHz and a little air at 9 kHz so words
  carry on phone speakers, de-essing, gentle compression so every word sits at the same level.
- Effects: low rumble cut, capped by a limiter, and ducked whenever the voice speaks, so a whoosh or riser never
  covers a word.
- Music (optional): brought to --music-lufs, looped to length, low-passed (muffled) until --turn and opening fully after it, ducked hard
  under the voice, faded in and out. If --music is a folder, one track is picked from it by --seed (deterministic,
  so the same video always gets the same track and different videos rotate).
- Master: gain to --lufs integrated, limiter, then measured again; prints the final LUFS and true peak.
- The picture stream is copied untouched.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

MUSIC_EXT = {".mp3", ".wav", ".m4a", ".aac", ".flac", ".ogg"}


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)])
    return float(r.stdout.strip())


def measure(path):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-map", "0:a:0", "-af", "ebur128=peak=true",
             "-f", "null", "-"])
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    p = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r.stderr)
    return float(i[-1]), float(p[-1])


def pick_music(arg, seed):
    p = Path(arg)
    if p.is_file():
        return p
    tracks = sorted(t for t in p.iterdir() if t.suffix.lower() in MUSIC_EXT) if p.is_dir() else []
    if not tracks:
        print(f"no music found in {p}; mixing without music", file=sys.stderr)
        return None
    idx = int(hashlib.sha1(seed.encode()).hexdigest(), 16) % len(tracks)
    return tracks[idx]


VOICE_CHAIN = (
    "aresample=48000,highpass=f=80,"
    "equalizer=f=250:t=o:w=1.2:g=-2.5,"
    "equalizer=f=3500:t=o:w=1.4:g=3,"
    "highshelf=f=9000:g=1.5,"
    "deesser=i=0.4:m=0.5:f=0.5,"
    "acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=2,"
    "aformat=sample_rates=48000:channel_layouts=stereo"
)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("picture")
    ap.add_argument("out")
    ap.add_argument("--voice", required=True)
    ap.add_argument("--sfx")
    ap.add_argument("--music", help="a track, or a folder to pick one from")
    ap.add_argument("--seed", default="", help="picks the track from a music folder (e.g. the project name)")
    ap.add_argument("--turn", type=float, default=0.0, help="seconds: music is muffled before this, open after")
    ap.add_argument("--music-lufs", type=float, default=-28.0, help="open music level before ducking (voice ends near -16)")
    ap.add_argument("--sfx-db", type=float, default=-4.0, help="effects trim")
    ap.add_argument("--lufs", type=float, default=-16.0)
    ap.add_argument("--peak", type=float, default=-1.0)
    a = ap.parse_args()

    out = Path(a.out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    dur = duration(a.picture)
    seed = a.seed or Path(a.voice).resolve().parent.parent.name
    music = pick_music(a.music, seed) if a.music else None

    inputs = ["-i", a.picture, "-i", a.voice]
    n_keys = 1 + (1 if a.sfx else 0) + (1 if music else 0)
    keys = "".join(f"[vk{k}]" for k in range(n_keys - 1))
    g = [f"[1:a]{VOICE_CHAIN},apad=whole_dur={dur:.3f},asplit={n_keys}[vo]{keys}"]
    mix = ["[vo]"]
    k = 0
    idx = 2
    if a.sfx:
        inputs += ["-i", a.sfx]
        # low cut removes the long rumble of cinematic whooshes/risers; the limiter stops any effect from
        # getting near the voice; the sidechain pushes effects further down while a word is spoken
        g.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=180,highpass=f=180,"
                 f"volume={a.sfx_db}dB,alimiter=limit=0.18:attack=2:release=80:level=disabled,"
                 f"apad=whole_dur={dur:.3f}[sfxraw]")
        g.append(f"[sfxraw][vk{k}]sidechaincompress=threshold=0.03:ratio=6:attack=5:release=250:makeup=1[sfx]")
        mix.append("[sfx]")
        k += 1
        idx += 1
    if music:
        m_i, _ = measure(music)
        m_gain = a.music_lufs - m_i
        print(f"music: {music.name} ({m_i:.1f} LUFS -> {a.music_lufs:.1f})")
        inputs += ["-stream_loop", "-1", "-i", str(music)]
        t = a.turn
        # muffled copy fades out across the turn, open copy fades in
        open_gain = f"if(lt(t,{t - 0.6:.2f}),0,if(lt(t,{t + 0.6:.2f}),(t-{t - 0.6:.2f})/1.2,1))"
        g.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,"
                 f"volume={m_gain:.2f}dB,afade=t=in:d=0.8,afade=t=out:st={max(dur - 2.5, 0):.3f}:d=2.5,asplit=2[mA][mB]")
        g.append(f"[mA]lowpass=f=700,lowpass=f=700,volume='1-({open_gain})':eval=frame[mlow]")
        g.append(f"[mB]volume='{open_gain}':eval=frame[mhigh]")
        g.append("[mlow][mhigh]amix=inputs=2:normalize=0[mraw]")
        g.append(f"[mraw][vk{k}]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=350:makeup=1[mus]")
        mix.append("[mus]")
    g.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first[pre]")

    tmp = out.with_suffix(".pre.wav")
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-y", *inputs, "-filter_complex", ";".join(g),
             "-map", "[pre]", "-t", f"{dur:.3f}", "-c:a", "pcm_s24le", str(tmp)])
    if r.returncode != 0:
        print(r.stderr[-3000:], file=sys.stderr)
        return r.returncode

    i0, _ = measure(tmp)
    gain = a.lufs - i0
    lim = 10 ** ((a.peak - 0.6) / 20)  # sample limiter a little under the true-peak target
    master = f"volume={gain:.2f}dB,alimiter=limit={lim:.4f}:attack=1:release=60:level=disabled"
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-y", "-i", a.picture, "-i", str(tmp),
             "-filter_complex", f"[1:a]{master}[a]", "-map", "0:v:0", "-map", "[a]",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
             "-movflags", "+faststart", str(out)])
    tmp.unlink(missing_ok=True)
    if r.returncode != 0:
        print(r.stderr[-3000:], file=sys.stderr)
        return r.returncode
    i1, p1 = measure(out)
    print(f"wrote {out}  {i1:.1f} LUFS integrated, true peak {p1:.1f} dBFS")
    if abs(i1 - a.lufs) > 0.7 or p1 > a.peak:
        print("WARNING: loudness or peak outside target", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
