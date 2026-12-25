# Tunes from recorded instruments (FluidR3 GM, MIT licence). Notes: (start s, midi note, length s, velocity[, slide-in semitones])
import mido,subprocess
S=1000 # ticks per second (tempo 1 s/beat, 1000 ticks)
def make(name,parts,drums=(),d=3.2,rev=(.55,.5),lufs=-13):
    m=mido.MidiFile(ticks_per_beat=S);ev=[]
    for ch,(prog,vol,pan,notes) in enumerate(parts):
        ch=ch if ch<9 else ch+1
        ev+=[(0,0,mido.Message('program_change',channel=ch,program=prog)),(0,0,mido.Message('control_change',channel=ch,control=7,value=vol)),(0,0,mido.Message('control_change',channel=ch,control=10,value=pan)),(0,0,mido.Message('control_change',channel=ch,control=91,value=70))]
        for n in notes:
            t,k,l,v=n[:4];sl=n[4] if len(n)>4 else 0
            if sl: # slide from below or above into the note, two semitones = full bend
                for i in range(9): ev.append((t+i*.011,1,mido.Message('pitchwheel',channel=ch,pitch=int(max(-8192,min(8191,sl/2*8192*(1-i/8)))))))
            if l>=1.2 and l<2.6: # the last note swells away like a player's breath
                for i in range(25): ev.append((t+.25+(l-.25)*i/24,1,mido.Message('control_change',channel=ch,control=11,value=int(127*(1-i/24)**.8+22*(i/24)))))
            ev+=[(t,2,mido.Message('note_on',channel=ch,note=k,velocity=v)),(t+l,0,mido.Message('note_off',channel=ch,note=k))]
    ev.append((0,0,mido.Message('control_change',channel=9,control=91,value=45)))
    for t,k,v in drums: ev+=[(t,2,mido.Message('note_on',channel=9,note=k,velocity=v)),(t+.3,0,mido.Message('note_off',channel=9,note=k))]
    tr=mido.MidiTrack();m.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=1000000));last=0
    for t,_,x in sorted(ev,key=lambda e:(int((e[0]+.05)*S),e[1])): k=int((t+.05)*S);tr.append(x.copy(time=k-last));last=k
    m.save('t.mid')
    subprocess.run(['fluidsynth','-ni','-q','-g','0.7','-r','44100','-o','synth.reverb.active=1','-o',f'synth.reverb.room-size={rev[0]}','-o',f'synth.reverb.level={rev[1]}','-F','t.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2','t.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    f=f"highpass=f=45,equalizer=f=2800:t=q:w=1:g=2,acompressor=threshold=-14dB:ratio=2:attack=15:release=120,afade=t=out:st={d-.7:.2f}:d=0.7"
    r=subprocess.run(f'ffmpeg -hide_banner -ss 0.04 -t {d} -i t.wav -af "{f},volumedetect" -f null -',shell=True,capture_output=True,text=True).stderr
    pk=float(r.split("max_volume:")[1].split()[0])
    subprocess.run(f'ffmpeg -v error -y -ss 0.04 -t {d} -i t.wav -af "{f},volume={-pk+2.5:.2f}dB,alimiter=limit=0.87:attack=2:release=60:level=0" -ar 44100 -b:a 192k {name}',shell=True,check=True)
SHANAI,SITAR,TAIKO,HIT,BRASS,STR,TIMP,FLUTE,HARP,GLOCK,TBELL,REED,CLAR=111,104,116,55,61,48,47,73,46,9,14,20,56
D=62;b=.16
# 4 shehnai and dhol
dhol=[(i*b,64,110 if c=='D' else 70) for i,c in enumerate('D.DkD.DkD.') if c=='D']+[(i*b,62,105) for i in(1,3,5,7)]+[(i*b+b/2,63,75) for i in(3,7,8)]
end=10*b
make('4_Sharnai_Dhol.mp3',[(SHANAI,112,64,[(0,D+12,b*2,105,-1),(b*2,D+16,b,108),(b*3,D+17,b,108),(b*4,D+19,b*2,115,-1),(b*6,D+21,b,110),(b*7,D+19,b,108),(b*8,D+17,b,104),(b*9,D+16,b,104),(end,D+19,.12,110),(end+.12,D+24,1.5,120,-2)]),
 (SHANAI,58,30,[(0,D,3.0,70),(0,D+7,3.0,60)]),(TAIKO,120,64,[(0,38,.6,115),(b*4,38,.6,110),(b*8,38,.3,100),(end+.12,33,1.6,127)]),(GLOCK,60,90,[(end+.12,98,1.2,90),(end+.2,93,1.2,70)])],dhol+[(end+.12,49,85),(end,62,120),(end+.06,62,120)],3.7)
# 5 sitar run
run=[0,4,5,7,9,12,14,16]
make('5_Sitar.mp3',[(SITAR,122,60,[(i*.085,D+n,.35,92+i*4) for i,n in enumerate(run)]+[(.78,D+19,1.9,124,-2)]),(SITAR,85,30,[(0,D-12,2.6,90),(.78,D-12,1.9,110),(.8,D-5,1.9,95),(.82,D,1.9,90)]),(HARP,70,95,[(.78+i*.04,k,1.2,85) for i,k in enumerate((D+7,D+12,D+16,D+19,D+24))]),(TAIKO,100,64,[(.78,36,1.2,115)])],
 [(0,64,90),(.17,62,85),(.34,63,90),(.51,62,95),(.595,62,85),(.68,63,105),(.78,64,125),(1.1,62,70),(1.27,63,85),(1.44,64,100)],3.0)
# 6 orchestra news
q=.13
make('6_News_Orchestra.mp3',[(BRASS,118,50,[(t,k,l,v) for t,l,v,ks in((0,q*.8,112,(50,57,62)),(q,q*.8,108,(50,57,62)),(2*q,q*.8,112,(50,57,62)),(3*q,q*1.8,118,(53,60,65)),(5*q,q*1.8,120,(55,62,67)),(7*q,1.6,127,(50,57,62,66,69))) for k in ks]),(CLAR,100,80,[(3*q,77,q*1.8,112),(5*q,79,q*1.8,115),(7*q,81,1.6,122)]),
 (STR,95,64,[(0,38,7*q,100),(7*q,38,1.7,115),(7*q,74,1.7,110),(7*q,78,1.7,105),(7*q,81,1.7,105)]),(TIMP,127,64,[(0,38,.2,115),(q,38,.2,105),(2*q,38,.2,115),(3*q,41,.3,118),(5*q,43,.1,115),(6*q,43,.1,118),(6.5*q,43,.1,122),(7*q,38,1.6,127)]),(HIT,75,64,[(7*q,50,.8,115)]),(TBELL,60,90,[(7*q,74,1.5,95)])],
 [(0,38,80),(q,38,75),(2*q,38,90),(7*q,49,115),(7*q,35,127),(6*q,38,95),(6.5*q,38,110)],3.2,(.7,.6))
# 7 bansuri, village morning
make('7_Vansali.mp3',[(FLUTE,125,64,[(0,D+19,.3,100,-2),(.3,D+21,.16,95),(.46,D+19,.16,95),(.62,D+16,.32,100,-1),(.94,D+14,.16,92),(1.1,D+16,.16,95),(1.26,D+12,1.6,108,-2)]),(HARP,88,40,[(i*.155,D+n,.8,72) for i,n in enumerate((0,7,12,7,4,12,7,16))]+[(1.26+i*.05,D+n,1.5,80) for i,n in enumerate((0,7,12,16,24))]),(STR,48,64,[(0,D,2.9,60),(0,D+7,2.9,55)]),(GLOCK,58,95,[(1.26,D+36,1.2,75)])],
 [(0,64,80),(.31,62,60),(.465,63,65),(.62,64,85),(.93,62,65),(1.1,63,70),(1.26,64,100)],3.4)
# 8 dandiya with harmonium
c=.15
make('8_Dandiya.mp3',[(REED,118,60,[(0,D+12,c*1.5,110),(1.5*c,D+12,c*.5,100),(2*c,D+16,c,112),(3*c,D+19,c,112),(4*c,D+17,c*1.5,112),(5.5*c,D+16,c*.5,105),(6*c,D+14,c,110),(7*c,D+16,c,110),(8*c,D+12,1.3,120)]+[(t,D,l,80) for t,l in((0,8*c),(8*c,1.3))]),(TAIKO,122,64,[(0,38,.4,118),(3*c,40,.3,100),(4*c,38,.4,115),(7*c,40,.2,105),(8*c,34,1.4,127)]),(GLOCK,66,90,[(8*c,D+36,1.2,95)])],
 [(i*c,75,115 if i%2==0 else 80) for i in range(9)]+[(i*c+c/2,76,70) for i in(1,3,5,7)]+[(i*c,54,75) for i in(1,3,5,7)]+[(0,64,110),(1.5*c,62,95),(3*c,62,105),(4*c,64,110),(5.5*c,62,95),(7*c,62,110),(7.5*c,62,115),(8*c,64,127),(8*c,75,125)],2.8)
