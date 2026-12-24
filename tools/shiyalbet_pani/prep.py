import cv2
S="/home/claude/w/st/"
for k,f in dict(BED="Beda_Mahilao_1_Simone_Wenth",BE2="Beda_Mahilao_2_Frederic_Barriol",PIP="Dariya_ma_Pipeline_Jennifer_Simmons",TAP="Suko_Nal_Luis_Tosta",PAN="Pani_Lai_Jata_Loko_Nesamani_Sundararaj").items():
    a=cv2.imread(S+f+".jpg");cv2.imwrite(f"{k}.png",a)
