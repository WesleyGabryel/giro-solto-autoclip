"""Pipeline inicial gratuito: baixa video autorizado e cria cortes verticais.
Ainda NAO usa IA para escolher trechos, nem publica nas redes sociais.
"""
import json
import os
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path.cwd()
OUT = ROOT / "output"
WORK = ROOT / "work"
OUT.mkdir(exist_ok=True)
WORK.mkdir(exist_ok=True)
URL = os.environ["VIDEO_URL"].strip()
COUNT = max(1, min(6, int(os.environ.get("MAX_CLIPS", "4"))))
if not re.match(r"^https://(www\.)?(youtube\.com|youtu\.be)/", URL):
    sys.exit("URL deve ser do YouTube (https).")

def run(args):
    print("+", " ".join(map(str, args)), flush=True)
    subprocess.run(args, check=True)

run([
    "yt-dlp", "--no-playlist", "--js-runtimes", "node",
    "--remote-components", "ejs:github",
    "-f", "bv*[height<=720]+ba/b[height<=720]/b",
    "--merge-output-format", "mp4",
    "--max-filesize", "1500M",
    "-o", str(WORK / "source.%(ext)s"), URL
])
sources = list(WORK.glob("source.*"))
if not sources:
    sys.exit("Video nao baixado. Algumas lives exigem autenticacao ou estao indisponiveis.")
source = sources[0]
probe = subprocess.check_output([
    "ffprobe", "-v", "error", "-show_entries", "format=duration",
    "-of", "default=noprint_wrappers=1:nokey=1", str(source)
], text=True)
duration = float(probe.strip())
if duration < 30:
    sys.exit("Video muito curto para gerar cortes.")
# Versao inicial: amostragem distribuida, NAO ranking viral por IA.
clip_len = min(45, max(20, duration / (COUNT * 3)))
starts = [max(0, (duration - clip_len) * (i + 1) / (COUNT + 1)) for i in range(COUNT)]
report = {
    "source": URL, "duration_seconds": round(duration, 2),
    "selection_method": "amostragem distribuida (sem IA)",
    "automatic_publishing": False, "clips": []
}
for i, start in enumerate(starts, 1):
    dest = OUT / f"corte_{i:02d}.mp4"
    run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-ss", str(round(start, 2)), "-i", str(source),
        "-t", str(round(clip_len, 2)),
        "-vf", "scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,setsar=1",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "27",
        "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart",
        str(dest)
    ])
    report["clips"].append({"file": dest.name, "start_seconds": round(start, 2), "duration_seconds": round(clip_len, 2)})
(OUT / "relatorio.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
print("Concluido:", len(report["clips"]), "cortes.")
