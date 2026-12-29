import sys,json,numpy as np,soundfile as sf,sherpa_onnx as so
from cerita import ADEGAN,VOICE
M=sys.argv[1]+"/"
tts=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(num_threads=4,supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=M+"duration_predictor.int8.onnx",text_encoder=M+"text_encoder.int8.onnx",vector_estimator=M+"vector_estimator.int8.onnx",vocoder=M+"vocoder.int8.onnx",tts_json=M+"tts.json",unicode_indexer=M+"unicode_indexer.bin",voice_style=M+"voice.bin"))))
sr=44100;audio=[];waktu=[];subs=[];t=0.0
def diam(d):
    global t;audio.append(np.zeros(int(d*sr),np.float32));t+=int(d*sr)/sr
def ts(v):return f"{int(v//3600)}:{int(v//60%60):02}:{v%60:05.2f}"
for n,a in enumerate(ADEGAN):
    mulai=t;baris=[];diam(a["jeda"])
    if n==0:subs.append((2,a["jeda"],"Judul","MERANTAU\\NEpisode 1: Dua Minggu"))
    for who,teks in a["dialog"]:
        g=so.GenerationConfig();g.sid=VOICE[who];g.num_steps=10;g.extra={"lang":"id"}
        r=tts.generate(teks,g);x=np.array(r.samples,np.float32)
        x=np.interp(np.arange(0,len(x),r.sample_rate/sr),np.arange(len(x)),x).astype(np.float32);x*=.85/max(abs(x).max(),1e-3)
        s=t;audio.append(x);t+=len(x)/sr
        amp=[round(float(min(1,np.sqrt(np.mean(x[i:i+sr//12]**2))*7)),2) for i in range(0,len(x),sr//12)]
        baris.append(dict(who=who,mulai=s,akhir=t,amp=amp));subs.append((s,t,"Teks",f"{who.upper()}\\N{teks}"));diam(.9)
    diam(3);waktu.append(dict(lok=a["lok"],jam=a["jam"],mulai=mulai,akhir=t,baris=baris))
subs.append((t-6,t,"Judul","BERSAMBUNG..."))
sf.write("suara.wav",np.concatenate(audio),sr);json.dump(waktu,open("waktu.json","w"))
st="Style: {},DejaVu Sans,{},&H00FFFFFF,&H00000000,1,1,3,{},60,60,{}"
open("teks.ass","w").write("[Script Info]\nPlayResX: 1280\nPlayResY: 720\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,Bold,BorderStyle,Outline,Alignment,MarginL,MarginR,MarginV\n"+st.format("Teks",36,2,40)+"\n"+st.format("Judul",70,8,60)+"\n\n[Events]\nFormat: Start,End,Style,Text\n"+"".join(f"Dialogue: {ts(a)},{ts(b)},{s},{x}\n" for a,b,s,x in subs))
print("durasi menit",round(t/60,1))
