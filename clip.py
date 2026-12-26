import json, subprocess, pathlib, sys
def run(*args): subprocess.run(args,check=True)
source=sys.argv[1]
segments=json.loads(pathlib.Path(sys.argv[2]).read_text())
out=pathlib.Path("output");out.mkdir(exist_ok=True)
if not 1<=len(segments)<=30: raise ValueError("Supply 1–30 reviewed segments")
for i,s in enumerate(segments,1):
    start=float(s["start"]); end=float(s["end"])
    if start<0 or not 15<=end-start<=60: raise ValueError("Invalid segment")
    run("ffmpeg","-nostdin","-y","-ss",str(start),"-i",source,"-t",str(end-start),"-map","0:v:0","-map","0:a:0?","-vf","scale=1080:1920:force_original_aspect_ratio=decrease:force_divisible_by=2,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1","-c:v","libx264","-preset","fast","-crf","21","-pix_fmt","yuv420p","-c:a","aac","-movflags","+faststart",str(out/f"short-{i:02}.mp4"))
(out/"manifest.json").write_text(json.dumps(segments,indent=2))
