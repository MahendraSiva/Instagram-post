import soundfile as sf, json, subprocess
from kokoro_onnx import Kokoro
k = Kokoro("/home/claude/models/kokoro-v1.0.int8.onnx", "/home/claude/models/voices-v1.0.bin")
lines = [
 "Shooting stars aren't stars. They're space crumbs... making a dramatic exit.",
 "The year's best show? The Geminids. December thirteen and fourteen.",
 "Three. Up to a hundred and fifty an hour. More than your notifications. Almost.",
 "Two. Thirty-five kilometres a second. Faster than you leave a pointless meeting.",
 "One. They come from an asteroid. Phaethon. A rock that sheds like a cat.",
 "Go somewhere dark after midnight... send this to your stargazing buddy.",
 "And make a wish. Statistically... you get a hundred more tries.",
]
durs=[]
for i,l in enumerate(lines):
    s,sr = k.create(l, voice="af_bella", speed=1.15, lang="en-us")
    sf.write(f"raw_{i}.wav", s, sr)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"raw_{i}.wav","-af","asetrate=24000*0.93,aresample=24000,atempo=1.075,bass=g=4,acompressor",f"v_{i}.wav"],check=True)
    d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"v_{i}.wav"]))
    durs.append(round(d,3))
json.dump({"lines":lines,"durs":durs},open("voice.json","w"),indent=1)
print(durs, sum(durs))
