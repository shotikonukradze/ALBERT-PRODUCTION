"""Master from cached video and premixed stems. Optional approved local voice recording."""
from pathlib import Path
import subprocess as sp,sys
voice=Path('05_Audio/Voice.wav')
inputs=['-i','09_Cache/picture.mp4','-i','05_Audio/Mix.wav']
filters='[1:a]loudnorm=I=-16:TP=-1.6:LRA=10,aresample=48000[out]'
target='FINAL_VIDEO'
if '--voice' in sys.argv:
 assert voice.is_file()
 inputs+=['-i',str(voice)]
 filters='[1:a]volume=-8dB[bed];[2:a]aresample=48000,highpass=f=73,acompressor=threshold=.12:ratio=2.6:attack=12:release=160:makeup=2,apad[vo];[bed][vo]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-16:TP=-1.6:LRA=9,aresample=48000[out]'
 target+='_VO'
out=Path('07_Final_Videos')/(target+'.mp4')
temp=Path('09_Cache')/'muxing.mp4'
sp.run(['ffmpeg','-y','-v','error',*inputs,'-filter_complex',filters,'-map','0:v','-map','[out]','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',str(temp)],check=True)
temp.replace(out)
print(out)

