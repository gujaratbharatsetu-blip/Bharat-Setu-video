from PIL import Image
import mic
D='/tmp/claude-tool-results/6a3867ca-6f65-5fac-b0f4-759eb3328320/mcp-claude-in-chrome-blob-1798411319160-'
a=Image.open(D+'de9por-94809b7e.jpg').convert('RGB');b=Image.open(D+'jgpp69-f0af8802.jpg').convert('RGB')
im=Image.new('RGB',(1536,864));im.paste(a.crop((0,0,1536,440)),(0,0));im.paste(b.crop((0,260,1536,684)),(0,440))
im=im.resize((1920,1080),Image.LANCZOS);im.save('team_plain.jpg',quality=95)
mic.mic(im,537,448,116,-3,None,.52).save('Bharat_Setu_Toli.jpg',quality=95)
