# Draws the share preview cards (og_<lang>.jpg, repo root) and WhatsApp-style mockups
# (_onizleme/, not committed). Run from the repo root: python tools/build_cards.py
import os
os.makedirs("_onizleme", exist_ok=True)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
L={"tr":("Kelime bul, sanal evini döşe","Kelime bul, sanal evini döşe. Google Play'den ücretsiz indir.","Bu oyuna bayıldım, sen de dene!","Ayşe"),
   "en":("Find words, decorate your virtual home","Find words, decorate your virtual home. Free on Google Play.","I love this game, give it a try!","Emma")}
room=Image.open("D:/word'n/docs/premium-home/living_room_realistic.webp").convert("RGB")
icon0=Image.open("D:/word'n/assets/branding/icon_512.png").convert("RGBA")
def F(size,w):
    f=ImageFont.truetype("D:/word'n/assets/fonts/Baloo2.ttf",size); f.set_variation_by_axes([w]); return f
seg=lambda n,sz: ImageFont.truetype("C:/Windows/Fonts/"+n,sz)
def wrap(text,font,maxw):
    if font.getlength(text)<=maxw: return [text]
    w=text.split(); best=None
    for i in range(1,len(w)):
        a=" ".join(w[:i]); b=" ".join(w[i:])
        m=max(font.getlength(a),font.getlength(b))
        if best is None or m<best[0]: best=(m,[a,b])
    return best[1]
W,H=1200,630
for lg,(tag,desc,msg,who) in L.items():
    bg=Image.new("RGB",(W,H),"#F6F1FA"); rw=560
    s=max(rw/room.width,H/room.height); r=room.resize((int(room.width*s)+1,int(room.height*s)+1),Image.LANCZOS).crop((0,0,rw,H))
    mask=Image.new("L",(rw,H),255); d=ImageDraw.Draw(mask)
    for x in range(90): d.line([(x,0),(x,H)],fill=int(255*x/90))
    bg.paste(r,(W-rw,0),mask)
    icon=icon0.resize((210,210),Image.LANCZOS)
    sh=Image.new("RGBA",(260,260),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((25,30,235,240),48,fill=(46,31,69,70))
    sh=sh.filter(ImageFilter.GaussianBlur(10)); bg.paste(sh,(45,40),sh); bg.paste(icon,(70,60),icon)
    dr=ImageDraw.Draw(bg)
    dr.text((66,285),"Word'n",font=F(124,800),fill="#2E1F45")
    f=F(44,700)
    for i,l in enumerate(wrap(tag,f,560)): dr.text((72,455+i*54),l,font=f,fill="#7A4FD6")
    bg.save(f"og_{lg}.jpg",quality=88)
    M=Image.new("RGB",(760,900),"#E5DDD5"); md=ImageDraw.Draw(M)
    md.rectangle((0,0,760,90),fill="#075E54"); md.text((30,26),who,font=seg("segoeuib.ttf",34),fill="white")
    bx,by,bw=150,140,580; card=bg.resize((bw-20,int((bw-20)*630/1200)),Image.LANCZOS); bh=card.height+330
    md.rounded_rectangle((bx,by,bx+bw,by+bh),22,fill="#DCF8C6")
    md.rounded_rectangle((bx+10,by+10,bx+bw-10,by+10+card.height+150),14,fill="#CFE9BA"); M.paste(card,(bx+10,by+10))
    y=by+20+card.height; md.text((bx+26,y),"Word'n",font=seg("segoeuib.ttf",28),fill="#111")
    fd=seg("segoeui.ttf",23); ws=desc.split(); ln=[""]
    for w in ws:
        t=(ln[-1]+" "+w).strip()
        if md.textlength(t,font=fd)>bw-60: ln.append(w)
        else: ln[-1]=t
    for i,l in enumerate(ln[:2]): md.text((bx+26,y+40+i*30),l,font=fd,fill="#444")
    md.text((bx+26,y+104),"vistavio.github.io",font=seg("segoeui.ttf",21),fill="#777")
    y2=by+10+card.height+165
    md.text((bx+22,y2),msg,font=seg("segoeui.ttf",25),fill="#111")
    md.text((bx+22,y2+38),f"https://vistavio.github.io/wordn_direct/{lg}/?c=settings",font=seg("segoeui.ttf",21),fill="#2a6ebb")
    md.text((bx+bw-75,by+bh-38),"14:32",font=seg("segoeui.ttf",19),fill="#5a8")
    M.save(f"_onizleme/whatsapp_{lg}.png")
a=Image.open("_onizleme/whatsapp_tr.png"); b=Image.open("_onizleme/whatsapp_en.png")
c=Image.new("RGB",(1540,900),"white"); c.paste(a,(0,0)); c.paste(b,(780,0)); c.save("_onizleme/whatsapp_tr_en.png")
