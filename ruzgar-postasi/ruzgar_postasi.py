"""Rüzgâr Postası — Code With Ali. Özgün bir Python mini oyunu.
Kurulum: python -m pip install pillow
Çalıştır: python ruzgar_postasi.py
Ok tuşları/WASD: yönel. Topla: mektuplar. Kaçın: fırtına bulutları.
R: yeniden başlat. Hedef: 45 saniyede mümkün olduğunca çok mektup.
"""
import math, random, sys, time
from dataclasses import dataclass
from PIL import Image, ImageDraw, ImageFont
W,H=480,640
def clamp(x,a,b): return max(a,min(b,x))
def font(size,bold=False):
    try: return ImageFont.truetype("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",size)
    except OSError: return ImageFont.load_default()
F={n:font(n,n>=24) for n in (12,15,16,20,24,30,38)}
@dataclass
class Item:
    x:float; y:float; kind:str; phase:float=0
class Game:
    def __init__(self,seed=61):
        self.r=random.Random(seed);self.x=240.;self.y=400.;self.vx=self.vy=0.;self.t=0.;self.score=0;self.health=3;self.cooldown=0.;self.spawn=0.;self.items=[];self.ended=False
    def step(self,dt,dx=0,dy=0):
        if self.ended:return
        dt=clamp(dt,0,.05); self.t+=dt; self.cooldown=max(0,self.cooldown-dt)
        wind=45*math.sin(self.t*1.3+self.y/150)
        self.vx+=(dx*270+wind-self.vx)*min(1,dt*5);self.vy+=(dy*255-self.vy)*min(1,dt*5)
        self.x=clamp(self.x+self.vx*dt,24,W-24);self.y=clamp(self.y+self.vy*dt,105,H-48)
        self.spawn-=dt
        if self.spawn<=0:
            self.spawn=.7;kind="mail" if self.r.random()<.67 else "storm"
            self.items.append(Item(self.r.uniform(42,W-42),85,kind,self.r.random()*6.28))
        for i in self.items[:]:
            i.y+=dt*(115+self.t*1.6);i.x+=math.sin(self.t*2+i.phase)*dt*26
            if math.hypot(i.x-self.x,i.y-self.y)<(28 if i.kind=="mail" else 39):
                if i.kind=="mail":self.score+=1;self.items.remove(i)
                elif not self.cooldown:self.health-=1;self.cooldown=1.3;self.items.remove(i)
            elif i.y>H+45:self.items.remove(i)
        if self.t>=45 or self.health<=0:self.ended=True
def draw(g):
    im=Image.new("RGB",(W,H));d=ImageDraw.Draw(im)
    for y in range(H):
        q=y/H;d.line((0,y,W,y),fill=(int(12+21*q),int(31+94*q),int(55+92*q)))
    for j in range(8):
        x=(j*81-g.t*14)%570-45;y=115+j*51
        d.rounded_rectangle((x,y,x+80,y+13),7,fill="#527e91")
        d.line((x+16,y+19,x+65,y+19),fill="#70a6ae",width=2)
    d.polygon([(0,560),(65,475),(145,575),(235,475),(345,575),(420,490),(480,545),(480,H),(0,H)],fill="#204e68")
    d.polygon([(0,603),(100,547),(185,610),(315,552),(480,590),(480,H),(0,H)],fill="#163c55")
    for i in g.items:
        x,y=i.x,i.y
        if i.kind=="mail":
            d.ellipse((x-24,y-24,x+24,y+24),fill="#356a79",outline="#80f0ce",width=2)
            d.rounded_rectangle((x-15,y-10,x+15,y+10),4,fill="#ffdea1",outline="#fff4ca",width=2)
            d.line((x-14,y-9,x,y+2,x+14,y-9),fill="#896434",width=2)
        else:
            for a,b,r in [(-15,2,17),(0,-8,23),(19,4,16)]:d.ellipse((x+a-r,y+b-r,x+a+r,y+b+r),fill="#353e62",outline="#8b91b6",width=2)
            d.polygon([(x+4,y+13),(x-6,y+30),(x+6,y+27),(x-2,y+42),(x+17,y+22),(x+5,y+24)],fill="#f5cf71")
    x,y=g.x,g.y
    if not g.cooldown or int(g.t*12)%2==0:
        flap=math.sin(g.t*14)*13
        d.polygon([(x-12,y-4),(x-38,y-22+flap),(x-25,y+8),(x-41,y+18),(x-9,y+14)],fill="#e88b54")
        d.ellipse((x-24,y-17,x+24,y+18),fill="#ffbb72",outline="#fff0b4",width=2)
        d.ellipse((x+9,y-24,x+32,y+2),fill="#ffbb72",outline="#fff0b4",width=2)
        d.polygon([(x+29,y-15),(x+40,y-10),(x+29,y-6)],fill="#f5da71")
        d.ellipse((x+22,y-17,x+26,y-12),fill="#17293d")
        d.polygon([(x-5,y+2),(x-24,y-27+flap),(x+9,y-6)],fill="#c96748")
        d.rounded_rectangle((x-15,y+7,x+11,y+22),4,fill="#805741",outline="#f3d096",width=2)
    d.rounded_rectangle((12,12,468,80),14,fill="#12273b",outline="#588b9a",width=2)
    d.text((25,22),"RÜZGÂR POSTASI",font=F[20],fill="#fff1c8")
    d.text((25,49),f"MEKTUP   {g.score:02}",font=F[15],fill="#7ce9cc")
    d.text((205,49),f"CAN {g.health}/3",font=F[15],fill="#ffbd81")
    d.text((371,49),f"{max(0,math.ceil(45-g.t)):02} sn",font=F[15],fill="#f1f5ef")
    if g.ended:
        d.rounded_rectangle((47,225,433,405),18,fill="#102537",outline="#8cebd0",width=3)
        d.text((240,259),"GÖREV BİTTİ",anchor="mm",font=F[30],fill="#ffe1a1")
        d.text((240,315),f"{g.score} mektup teslim ettin",anchor="mm",font=F[20],fill="white")
        d.text((240,368),"R • yeniden başlat",anchor="mm",font=F[16],fill="#7ce9cc")
    return im
def main():
    import tkinter as tk
    from PIL import ImageTk
    root=tk.Tk();root.title("Rüzgâr Postası | Code With Ali");root.resizable(False,False)
    canvas=tk.Canvas(root,width=W,height=H,highlightthickness=0);canvas.pack()
    game=Game();keys=set();frame=canvas.create_image(0,0,anchor="nw");last=time.monotonic()
    def down(e):
        nonlocal game
        k=e.keysym.lower();keys.add(k)
        if k=="r":game=Game()
    def up(e):keys.discard(e.keysym.lower())
    root.bind("<KeyPress>",down);root.bind("<KeyRelease>",up);root.bind("<FocusOut>",lambda e:keys.clear())
    def tick():
        nonlocal last
        now=time.monotonic();dt=now-last;last=now
        dx=int(bool(keys&{"right","d"}))-int(bool(keys&{"left","a"}))
        dy=int(bool(keys&{"down","s"}))-int(bool(keys&{"up","w"}))
        game.step(dt,dx,dy);canvas.photo=ImageTk.PhotoImage(draw(game));canvas.itemconfig(frame,image=canvas.photo);root.after(16,tick)
    tick();root.mainloop()
if __name__=="__main__":main()
