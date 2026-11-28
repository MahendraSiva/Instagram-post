import soundfile as sf, json, subprocess, numpy as np
from kokoro_onnx import Kokoro
k = Kokoro("/home/claude/kok/kokoro-v1.0.int8.onnx", "/home/claude/kok/voices-v1.0.bin")
lines = [
 "Food Reviews, episode one. A drink named... cool heart. Mine's already cool. But okay.",
 "Day one, Madurai. It's November. Winter? Never heard of her.",
 "Meet Jigarthanda, Madurai's signature drink. Urdu name. Jigar, heart. Thanda, cool.",
 "Chilled milk, khoya, nannari root syrup... and almond gum. Chewy, like jelly that joined a gym.",
 "Then ice cream on top. A drink this extra deserves a crown.",
 "Taste test... oh. Oh! That is a hug in a glass. Brain freeze... but make it fashion.",
 "Nine point five out of ten. Half a point off... it finished too fast.",
 "Next Tuesday: Tirunelveli halwa. Where should I eat after that? Comment.",
]
durs=[]
for i,l in enumerate(lines):
    s,sr = k.create(l, voice="af_bella", speed=1.15, lang="en-us")
    sf.write(f"raw_{i}.wav", s, sr)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"raw_{i}.wav","-af","asetrate=24000*0.93,aresample=24000,atempo=1.075,bass=g=4,acompressor",f"v_{i}.wav"],check=True)
    v,vr=sf.read(f"v_{i}.wav"); durs.append(round(len(v)/vr,3))
json.dump({"lines":lines,"durs":durs},open("voice.json","w"),indent=1)
print(durs, sum(durs))
