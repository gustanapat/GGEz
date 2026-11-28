import json, os, sys, glob, time, urllib.request, pypdfium2 as pdfium
S, OUT = sys.argv[1], sys.argv[2]
only = sys.argv[3] if len(sys.argv) > 3 else None
DOCS = r"C:\Users\os\OneDrive\Documents"
KEY = os.environ["ELEVENLABS_API_KEY"]; VOICE = "kaCz8AzxvIHdlX86sst4"
os.makedirs(OUT+"/img", exist_ok=True); os.makedirs(OUT+"/audio", exist_ok=True)
for f in sorted(glob.glob(S+"/lesson/c*.json")):
    d = json.load(open(f, encoding="utf-8"))
    pdf = pdfium.PdfDocument(os.path.join(DOCS, d["pdf"]))
    for i, (pg, text) in enumerate(d["slides"]):
        name = f'{d["id"]}_{pg:02d}'
        if only and name != only: continue
        ip = f"{OUT}/img/{name}.jpg"
        if not os.path.exists(ip):
            im = pdf[pg-1].render(scale=2).to_pil().convert("RGB"); im.thumbnail((1600, 1600)); im.save(ip, quality=82)
        ap = f"{OUT}/audio/{name}.mp3"
        if os.path.exists(ap): continue
        body = json.dumps({"text": text, "model_id": "eleven_v4", "language_code": "th"}).encode()
        req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_64",
            data=body, headers={"xi-api-key": KEY, "Content-Type": "application/json"})
        for attempt in range(3):
            try:
                with urllib.request.urlopen(req, timeout=180) as r: open(ap, "wb").write(r.read()); break
            except Exception as e:
                msg = getattr(e, "read", lambda: b"")().decode(errors="ignore")[:300]
                print("ERR", name, e, msg, flush=True); time.sleep(5)
        print("ok", name, flush=True)
