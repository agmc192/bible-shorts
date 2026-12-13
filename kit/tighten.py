import subprocess, re, sys
src, dst, cap, tempo = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
out=subprocess.run(["ffmpeg","-i",src,"-af",f"silencedetect=n=-40dB:d={cap}","-f","null","-"],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",out)]; en=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",out)]
dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src],capture_output=True,text=True).stdout)
keep=[]; cur=0.0
for a,b in zip(st,en):
    if b>=dur-0.05: break
    keep.append((cur,a+cap/2)); cur=b-cap/2
keep.append((cur,dur))
f="".join(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[s{i}];" for i,(a,b) in enumerate(keep))
f+="".join(f"[s{i}]" for i in range(len(keep)))+f"concat=n={len(keep)}:v=0:a=1[c];[c]atempo={tempo}[o]"
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",src,"-filter_complex",f,"-map","[o]","-c:a","libmp3lame","-b:a","192k",dst],check=True)
print(dst, subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",dst],capture_output=True,text=True).stdout.strip())
