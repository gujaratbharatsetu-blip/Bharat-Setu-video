import sys,os;R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','');sys.path.insert(0,R+'tools/thumb_white')
from thumb import white

white(R+'assets/photos/jafrabad_medical_camp/camp_2.jpg',R+'assets/people/jafrabad_camp_doctor_cutout.png','જાફરાબાદ','તા. જાફરાબાદ, જિ. અમરેલી',[('6 ડોક્ટર, લેબ, ECG!','dark',118,420),('બિલ','red',190,578),('કેટલું?','red',205,782)],sys.argv[1],('રસીદ સુમરા','રિપોર્ટર, જાફરાબાદ'),h=880,x=960,by=1090,cx=.55)
