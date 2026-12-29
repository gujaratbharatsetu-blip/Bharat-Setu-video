# logo + board only (no cartoons), transparent, for 9:16 videos and calm use: 30 s webm, 556x592
from logo2027 import *
if __name__=="__main__":
    O=ny.R+"assets/brand/newyear_2027/"
    for n,md in(("both","both"),("welcome","welcome")):
        m=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgba -s 588x592 -r 24 -i - -c:v libvpx-vp9 -pix_fmt yuva420p -crf 18 -b:v 0 -row-mt 1 -cpu-used 4 -auto-alt-ref 0 {O}logo_board_{n}.webm".split(),stdin=subprocess.PIPE)
        for i in range(720): m.stdin.write(Image.fromarray(corner(i/24,md,False)).resize((980,592),Image.LANCZOS).crop((392,0,980,592)).tobytes())
        m.stdin.close();m.wait()
