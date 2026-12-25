import sys;sys.argv=['x','none']
exec(open('film.py').read().split("if sys.argv[1]=='s':")[0])
im=G['church'][0];img=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA);g=1-.72*np.clip((np.linspace(0,1,H)-.70)/.14,0,1);img=(img*g[:,None,None]).astype('u1');confetti(img,2)
puttext(img,text([('કેમ છો, ક્રિસમસ!',NG,132,1500,'g'),('સાન્તાની ગુજરાત સફર',NG,78,1640,'w'),('SANTA IN GUJARAT | ભારત સેતુ ન્યૂઝ',HB,46,1735,'g')]),0,99,9)
putbug(img,bug(330),.1,W-342,24);Image.fromarray(img).save('BharatSetu_Kem_Chho_Christmas_Cover.jpg',quality=94)
