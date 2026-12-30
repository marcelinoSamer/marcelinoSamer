"""Draws the pixel street and the cutaway shop used in the profile README.

    python street/draw.py                    # asks GitHub which repos are active
    python street/draw.py --lit juniornerd   # offline: name the active repos

Upstairs windows are lit when a repo was pushed to in the last 30 days.
Edit the shop() calls in street() to add a shop, and skillset() to change skills.
"""
import datetime as dt, json, os, sys, urllib.request
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
HERE=Path(__file__).resolve().parent; OUT=HERE.parent/"assets"
OWNER="marcelinoSamer"; ACTIVE_DAYS=30
FS=ImageFont.truetype(str(HERE/"fonts/silkscreen.ttf"),8); FP=ImageFont.truetype(str(HERE/"fonts/press-start-2p.ttf"),8)
def bits(t,f):
    w=int(f.getlength(t))+2; im=Image.new("1",(w,14)); d=ImageDraw.Draw(im); d.fontmode="1"; d.text((0,0),t,font=f,fill=1)
    b=im.getbbox(); im=im.crop((b[0],0,b[2],14)); return im
class Cv:
    def __init__(s): s.p={}
    def r(s,x,y,w,h,c):
        for j in range(y,y+h):
            for i in range(x,x+w): s.p[i,j]=c
        return s
    def clr(s,x,y,w,h):
        for j in range(y,y+h):
            for i in range(x,x+w): s.p.pop((i,j),None)
    def box(s,x,y,w,h,c,o): s.r(x,y,w,h,o); return s.r(x+1,y+1,w-2,h-2,c)
    def t(s,x,y,t,c,f=FS,mid=False):   # y = top of capitals
        im=bits(t,f); top=bits("H",f).getbbox()[1]
        if mid: x-=im.width//2
        for j in range(im.height):
            for i in range(im.width):
                if im.getpixel((i,j)): s.p[x+i,y+j-top]=c
        return s
    def spr(s,x,y,rows,pal):
        for j,row in enumerate(rows):
            for i,ch in enumerate(row):
                if ch in pal: s.p[x+i,y+j]=pal[ch]
        return s
    def out(s):
        by={}
        for (x,y),c in s.p.items(): by.setdefault(c,{}).setdefault(y,[]).append(x)
        o=""
        for c,rows in by.items():
            d=""
            for y,xs in sorted(rows.items()):
                xs.sort(); a=p=xs[0]
                for x in xs[1:]+[None]:
                    if x is None or x!=p+1: d+=f"M{a} {y}h{p-a+1}v1H{a}z"; a=x
                    p=x
            o+=f'<path fill="{c}" d="{d}"/>'
        return o
CSS="@keyframes a{0%,49.9%{visibility:visible}50%,100%{visibility:hidden}}@keyframes z{0%,49.9%{visibility:hidden}50%,100%{visibility:visible}}.a{animation:a 1s infinite}.z{animation:z 1s infinite}@keyframes sw{0%,100%{transform:translateX(-2px)}25%,75%{transform:none}50%{transform:translateX(2px)}}.sw{animation:sw 3s steps(1,end) infinite}@keyframes v{0%,30%{transform:none}55%,70%{transform:translateX(110px)}70.1%{transform:translateX(-110px)}100%{transform:none}}.v{animation:v 9s steps(60) infinite}"+"".join(f"@keyframes l{k}{{0%,{8+k*10}%{{visibility:hidden}}{8.1+k*10:.1f}%,100%{{visibility:visible}}}}.l{k}{{animation:l{k} 4s infinite}}" for k in range(8))+"@media(prefers-reduced-motion:reduce){*{animation:none!important}.z{visibility:hidden}}"
def svg(w,h,layers,label):
    b="".join(c.out() if not cl else f'<g class="{cl}"{x}>{c.out()}</g>' for c,cl,x in layers)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*2}" height="{h*2}" viewBox="0 0 {w} {h}" shape-rendering="crispEdges" role="img" aria-label="{label}"><style>{CSS}</style>{b}</svg>'
TH={"dark":dict(ink="#f0f6fc",mut="#a3b1c2",lit="#ffcf5c",lit2="#ffe9a8",off="#27324a",pave="#4b566b",pave2="#353f52",acc="#ffb02e",room="#1c2438",room2="#232d45",K="#05070d",sky="#fff7d6",conc="#8b95a7",conc2="#697387"),
"light":dict(ink="#1b2333",mut="#4d5a6e",lit="#fff0b0",lit2="#ffffff",off="#8fc3e8",pave="#aab4c2",pave2="#8792a3",acc="#b34700",room="#e6eef8",room2="#d8e4f2",K="#1b2333",sky="#ffc83d",conc="#a7b0bd",conc2="#7e8998")}
WL={"dark":[("#1f7a7a","#17605f"),("#8a3f86","#6d2f6a"),("#2b5fb0","#214a8c")],"light":[("#35a7a0","#268983"),("#c062b8","#a04a99"),("#4a86dd","#366cbd")]}
G=112
ME=["..HHHHHH..",".HHHHHHHH.",".HHSSSSHH.",".HSESSESH.",".SSSSSSSS.","..SSSSSS..","..TTTTTT..",".TTTTTTTT.","STTTTTTTTS","STTTTTTTTS","..TTTTTT..","..PPPPPP..","..PP..PP..","..PP..PP..","..KK..KK.."]
PM=dict(H="#2b1a12",S="#d99a6c",E="#1b1b1b",T="#f2632f",P="#31457a",K="#111111")
def pave(cv,c,w=76):
    return
    cv.r(0,G,w,4,c["pave"]); cv.r(0,G+3,w,1,c["pave2"])
    for x in range(9,w,19): cv.r(x,G,1,3,c["pave2"])
def sign(cv,txt,col,cx,y):
    w=bits(txt,FS).width+6; x=cx-w//2
    cv.r(cx-5,y-3,1,3,"#111111"); cv.r(cx+4,y-3,1,3,"#111111"); cv.box(x,y,w,11,"#ffffff",col); cv.t(x+3,y+3,txt,col)
def shop(t,i,name,sg,top,lit,item):
    c=TH[t]; A,B=WL[t][i]; K=c["K"]; cv=Cv()
    cv.box(2,top,72,G-top,A,K)
    for n,y in enumerate(range(top+6,62,4)):
        for x in range(5+(n%2)*5,72,10): cv.r(x,y,3,1,B)
    cv.box(0,top-4,76,6,B,K); cv.r(1,top-3,74,1,A)
    tw=[]; ys=[y for y in (62-18,62-36) if y>=top+6]
    for r,y in enumerate(ys):
        for k in range(3):
            x=9+k*22; on=lit and (k+r)%3!=1
            cv.box(x,y,14,14,c["lit"] if on else c["off"],K); cv.r(x+6,y+1,2,12,K); cv.r(x+1,y+6,12,1,K)
            if on: cv.r(x+2,y+2,3,2,c["lit2"])
            cv.r(x-1,y+14,16,1,B)
            if on and k==2:
                d=Cv(); d.r(x+1,y+1,5,5,c["off"]).r(x+8,y+1,5,5,c["off"]); tw.append((d,"z",f' style="animation-duration:{5+r*2}s"'))
    cv.r(2,62,72,11,"#0b0e16"); cv.t(38,65,name,"#ffffff",mid=True)
    for k in range(9):
        f="#ffffff" if k%2 else "#e5484d"; cv.r(2+k*8,73,8,6,f); cv.r(3+k*8,79,6,1,f)
    cv.r(2,79,1,1,K)
    cv.box(5,84,32,21,c["lit"],K); cv.r(4,105,34,2,B); item(cv,c)
    cv.box(44,83,24,G-83,"#5b3a22",K); cv.box(47,86,18,15,c["lit"],K); cv.r(63,104,2,2,"#ffd34d")
    sign(cv,sg,"#16803a" if sg=="OPEN" else "#c4211b",56,89); pave(cv,c)
    return [(cv,"","")]+tw
def coins(cv,c):
    for x,n in((8,2),(17,5),(26,3)):
        for k in range(n): cv.r(x,102-k*3,8,2,"#e0a100"); cv.r(x,102-k*3,3,1,"#fff1a6"); cv.r(x,104-k*3,8,1,"#8a5a00") if k==0 else cv.r(x,104-k*3,8,1,"#a87400")
def crt(cv,c): cv.box(10,87,22,14,"#0f2a1a","#4a5568"); cv.r(17,101,8,1,"#4a5568"); cv.r(14,102,14,2,"#4a5568"); cv.spr(13,90,["G....","GG...",".GG..","GG...","G...."],{"G":"#4ade80"}); cv.r(19,94,5,1,"#4ade80")
def trade(cv,c):
    cv.spr(8,88,["......R...","......RR..","RRRRRRRRR.","RRRRRRRRRR","RRRRRRRRR.","......RR..","......R..."],{"R":"#d62f2f"})
    cv.spr(24,95,["...B......","..BB......",".BBBBBBBBB","BBBBBBBBBB",".BBBBBBBBB","..BB......","...B......"],{"B":"#1c56b8"})
    cv.box(21,87,10,7,"#c98a3a","#5b3a12"); cv.r(25,88,2,5,"#f3cf8a"); cv.box(10,97,9,7,"#2fa36b","#0f4a2e"); cv.r(14,98,1,5,"#ffe27a")
def site(t):
    c=TH[t]; K=c["K"]; cv=Cv(); Y="#ffb400"; YD="#b87700"; ST="#c4553a"; SD="#8d3724"
    # crane
    for y in range(14,G): cv.r(66,y,1,1,Y); cv.r(71,y,1,1,Y); cv.r(67+(y%4),y,1,1,YD)
    cv.r(10,12,65,1,Y); cv.r(10,16,65,1,Y)
    for x in range(10,75): cv.r(x,13+(x%3),1,1,YD)
    cv.box(64,17,10,9,Y,K); cv.r(66,19,4,4,c["off"]); cv.r(68,7,2,5,Y)
    # foundation + frame, no walls yet
    cv.box(2,100,60,12,c["conc"],K)
    for x in range(6,60,7): cv.r(x,104+(x%3),2,1,c["conc2"])
    for x in (6,30,54): cv.r(x,54,4,46,ST); cv.r(x+3,54,1,46,SD); cv.r(x,46,1,8,c["conc2"]); cv.r(x+3,46,1,8,c["conc2"])
    for y in (56,): cv.r(6,y,52,4,ST); cv.r(6,y+3,52,1,SD)
    # first few bricks
    for r,n in enumerate((20,16,11,5)):
        y=96-r*4
        for x in range(10,10+n): 
            cv.r(x,y,1,3,"#b9603f"); cv.r(x,y+3,1,1,"#e0b89f")
            if (x+r*3)%6==0: cv.r(x,y,1,3,"#e0b89f")
    # notice board
    cv.r(18,96,2,12,"#7a5230"); cv.r(50,96,2,12,"#7a5230"); cv.box(8,68,54,28,"#ffffff",K); cv.t(35,72,"EAT DUST","#1b2333",mid=True); cv.r(9,81,52,14,Y); cv.t(35,85,"BUILDING","#1b2333",mid=True)
    # cones
    for x in (57,): cv.spr(x,104,["...OO...","...OO...","..WWWW..","..OOOO..",".OOOOOO.",".WWWWWW.","OOOOOOOO","OOOOOOOO"],{"O":"#ff6a13","W":"#ffffff"})
    pave(cv,c)
    for x in range(0,76): 
        if (x//4)%2==0: cv.r(x,G,1,2,Y)
    h=Cv(); h.r(20,17,1,14,c["mut"]); h.r(19,31,3,2,K if t=="light" else c["conc"]); h.r(13,36,1,1,c["mut"]); h.spr(12,33,["........A.......","......AA.AA.....","....AA.....AA...","..AA.........AA."],{"A":c["mut"]}); h.r(10,37,21,4,ST); h.r(10,40,21,1,SD)
    b=[]
    for cl,ham in(("a",["..DD","..DD","...B","...B"]),("z",["....","....","....","BBDD"])):
        w=Cv(); w.spr(38,41,ME,PM); w.r(38,40,10,3,Y); w.r(37,43,12,1,YD); w.spr(48,46 if cl=="a" else 47,ham,{"D":c["conc"],"B":"#8a5a2b"}); b.append((w,cl,' style="animation-duration:.7s"'))
    return [(cv,"",""),(h,"sw","")]+b
def lot(t):
    c=TH[t]; cv=Cv()
    for x in range(1,75,7): cv.r(x,97,5,15,"#8a6a45"); cv.r(x+1,95,3,2,"#8a6a45"); cv.r(x+4,97,1,15,"#66492c")
    cv.r(0,100,76,2,"#66492c"); cv.r(0,107,76,2,"#66492c")
    cv.r(14,86,3,26,"#5b3a22"); cv.r(59,86,3,26,"#5b3a22"); cv.box(3,54,70,34,"#ffffff",c["K"]); cv.t(38,60,"VACANT LOT","#1b2333",mid=True); cv.t(38,73,"YOUR IDEA?","#b34700",mid=True)
    pave(cv,c); a=Cv(); a.spr(34,81,["RRRRRRR",".RRRRR.","..RRR..","...R..."],{"R":"#e5484d"}); 
    return [(cv,"",""),(a,"a","")]
def skillset(t,mob):
    c=TH[t]; K=c["K"]; A,B=WL[t][0]; cv=Cv(); L=[]; S=172 if mob else 400
    if mob: R=[(2,10,168,66),(2,76,168,66),(2,142,168,62),(2,204,168,70),(2,274,168,72)]; H=352
    else: R=[(2,10,198,70),(200,10,198,70),(2,80,132,72),(134,80,132,72),(266,80,132,72)]; H=158
    cv.box(4,2,S-8,8,B,K); cv.r(5,3,S-10,2,A)
    for i,(x,y,w,h) in enumerate(R): cv.r(x,y,w,h,A); cv.r(x+2,y+2,w-4,h-4,c["room"] if i%2 else c["room2"]); cv.r(x+2,y+h-4,w-4,2,B)
    cv.r(0,H-6,S,4,c["pave"]); cv.r(0,H-3,S,1,c["pave2"])
    def T(r,a,*ls,col=None):
        cv.t(r[0]+7,r[1]+7,a,c["ink"],FP)
        for k,l in enumerate(ls): cv.t(r[0]+7,r[1]+19+k*9,l,col or c["mut"])
    def study(r,title,icon,pal):
        x,y,w,h=r; f=y+h-4; T(r,title,"I'm learning this now",col=c["acc"])
        # loading bar
        bx=x+7; by=f-16; cv.t(bx,by-9,"LEARNING...",c["ink"]); cv.box(bx,by,68,9,c["K"],c["ink"])
        for k in range(8): d=Cv(); d.r(bx+2+k*8,by+2,7,5,c["acc"]); L.append((d,f"l{k}",""))
        # me at a desk with a book, thinking about it
        dx=x+w-(70 if mob else 92); cv.spr(dx+14,f-26,ME,PM); cv.r(dx,f-14,44,3,"#9a6a3a"); cv.r(dx+2,f-11,3,11,"#6b4522"); cv.r(dx+39,f-11,3,11,"#6b4522")
        cv.r(dx+11,f-18,8,4,"#ffffff"); cv.r(dx+20,f-18,8,4,"#ffffff"); cv.r(dx+19,f-19,1,5,"#c4211b"); cv.r(dx+12,f-17,6,1,"#8792a3"); cv.r(dx+21,f-17,6,1,"#8792a3")
        for k,q in enumerate(("#c4211b","#1c56b8","#16803a")): cv.r(dx+32+(k%2),f-17-k*3,9,3,q); cv.r(dx+34+(k%2),f-16-k*3,4,1,"#ffffff")
        ox=dx+30; oy=f-(46 if mob else 50); ox=min(ox,x+w-34)
        cv.box(ox,oy,28,18,"#ffffff",K); cv.box(ox-3,oy+17,4,4,"#ffffff",K)
        d=Cv(); d.spr(ox+14-len(icon[0])//2,oy+3,icon,pal); L.append((d,"a",' style="animation-duration:2.4s"'))
        d=Cv(); d.t(ox+14,oy+5,"?","#c4211b",FP,mid=True); L.append((d,"z",' style="animation-duration:2.4s"'))
    lock=["...AAAAA...","..AA...AA..","..AA...AA..",".YYYYYYYYY.",".YYYYYYYYY.",".YYYYKYYYY.",".YYYYKYYYY.",".YYYYYYYYY.",".YYYYYYYYY."]
    lan=["......BBBB......","......BBBB......","......BBBB......",".......KK.......","..KKKKKKKKKKKK..","..K....KK....K..","BBBB..BBBB..BBBB","BBBB..BBBB..BBBB","BBBB..BBBB..BBBB"]
    study(R[0],"Cybersecurity",lock,dict(A="#6b7687",Y="#e0a100",K="#1b2333")); study(R[1],"Networks",lan,dict(B="#1c56b8",K="#1b2333"))
    # frontend
    r=R[2]; x,y,w,h=r; f=y+h-4; T(r,"Frontend","React, React Native,","Next.js")
    cv.box(x+8,f-23,44,20,"#ffffff",K); cv.r(x+9,f-22,42,3,"#e5484d"); cv.r(x+11,f-17,12,11,"#35a7a0"); cv.r(x+26,f-17,20,2,"#4d5a6e"); cv.r(x+26,f-13,15,2,"#aab4c2"); cv.r(x+26,f-9,9,3,"#f2632f")
    cv.spr(x+60,f-15,ME,PM); cv.box(x+w-46,f-12,36,12,"#9a6a3a",K); cv.box(x+w-34,f-21,14,9,"#cbd5e1",K); cv.r(x+w-32,f-19,10,3,"#4ade80")
    # backend
    r=R[3]; x,y,w,h=r; f=y+h-4; T(r,"Backend","NestJS, Django,","TypeScript, Python")
    for k in range(3):
        q=x+8+k*20; cv.box(q,f-25,18,25,"#2d3950",K)
        for j in range(4):
            cv.r(q+2,f-23+j*6,14,4,"#46566f"); d=Cv(); d.r(q+13,f-22+j*6,2,2,"#4ade80"); L.append((d,"a" if (k+j)%2 else "z",f' style="animation-duration:{.8+((k*3+j)%4)*.5}s"'))
    cv.spr(x+72,f-15,ME,PM)
    for k,q in enumerate(("#e0a100","#35a7a0","#c4211b","#1c56b8")): cv.box(x+w-34+(k%2)*13,f-11-(k//2)*11,12,11,q,K)
    # devops
    r=R[4]; x,y,w,h=r; f=y+h-4; T(r,"DevOps","Docker, Kubernetes,","Jenkins, Arch Linux,","GitHub Actions")
    cv.spr(x+36,f-15,ME,PM)
    for q,yy,col in((6,9,"#1c78c8"),(6,18,"#e0a100"),(20,9,"#16803a")):   # shipping containers
        cv.box(x+q,f-yy,14,9,col,K)
        for z in range(3,12,3): cv.r(x+q+z,f-yy+2,1,5,K)
    d=Cv(); vx=x+(70 if mob else 52); d.box(vx,f-24,46,20,"#ffffff",K); d.t(vx+23,f-17,"SHIP IT","#c4211b",mid=True); d.box(vx+45,f-18,17,14,"#e5484d",K); d.r(vx+53,f-16,7,6,c["lit"])
    for q in(6,48): d.box(vx+q,f-8,8,8,"#2d3950",K); d.r(vx+q+3,f-5,2,2,"#cbd5e1")
    L.append((d,"CLIP",(x+2,y+2,w-4,h-4)))
    out=[(cv,"","")]+[l for l in L if l[1]!="CLIP"]; s=svg(S,H,out,"A shop cut open. Upstairs I am at a desk learning cybersecurity and networks. Downstairs: frontend, backend and DevOps.")
    d,_,(a,b,w,h)=[l for l in L if l[1]=="CLIP"][0]
    return s.replace("</svg>",f'<clipPath id="k"><path d="M{a} {b}h{w}v{h}h-{w}z"/></clipPath><g clip-path="url(#k)"><g class="v">{d.out()}</g></g></svg>')
# The whole street is one 456x158 scene; each shop image is a slice of it, so every shop keeps its own link.
SW,SH=456,158
SKY={"dark":["#0f1433","#161b45","#232356","#352b66","#4a3472"],"light":["#4aa8ee","#69baf3","#8acbf6","#acdcf8","#cdebfa"]}
FAR={"dark":("#1a1d49","#262a5e","#f3c75a"),"light":("#9cc4e2","#86b2d4","#d8ecf8")}
def mv(cv,dx,dy=0):
    n=Cv(); n.p={(x+dx,y+dy):c for (x,y),c in cv.p.items()}; return n
RUN=[["....HHH...","....SSS...","....SSS...","...BBBB.S.","..SBBBSS..",".S.BBB....","...PPPP...","..PP..PP..",".SS....SS.",".W......WW"],["....HHH...","....SSS...","....SSS...","...BBBB...","...BBBS...","...BBSS...","...PPP....","...PPP....","...SPS....","...W.WW..."]]
HB=["..........KKK...........","..........KRRK..........","..........KKKK..........",".........KKKKK...LLLLLL.","........KKKKKKKKLL.DD...","........KKKK....DDDDD...",".......KKKKK...DDDDDDD..","......KKKKKK..DDDD.DDD..","DD...KK.KKKKDDDDDD......","DDDDDDDDRRRRDDDDDD......","D.DDDDDDRRRRDDDDDD......","D.DDDDDDDDDDDDDDD.......","...DDDDDDDDDDDDDD......."]
HL=[["..DD.DD.....DD.DD.......",".DD...DD...DD...DD......",".D.....D...D.....DD.....","KK.....KK.KK......KK...."],["...DDD......DDDD........","....DDD....DDD..........","....DD.D...DD.D.........","....KK.KK..KK.KK........"]]
MV=[("w1",-20,470,56,14),("w2",-20,470,74,47),("hr",-70,470,18,6),("c1",-50,470,13,3),("c2",-50,470,13,9.5)]
MOVE="".join(f"@keyframes {n}{{from{{transform:translateX({a}px)}}to{{transform:translateX({b}px)}}}}.{n}{{animation:{n} {d}s steps({b-a}) -{o}s infinite}}" for n,a,b,d,o in MV)+"@keyframes cl{from{transform:translateX(-14px)}to{transform:translateX(14px)}}.cl{animation:cl 40s steps(28) infinite alternate}@media(prefers-reduced-motion:reduce){.w1{transform:translateX(100px)}.w2{transform:translateX(270px)}.hr{transform:translateX(150px)}.c1{transform:translateX(20px)}.c2{transform:translateX(320px)}}"
def car(col,roof,K,glass):
    out=[]
    for w in (0,1):
        d=Cv(); d.r(7,0,18,7,K); d.r(8,1,16,6,col); d.r(9,2,6,5,glass); d.r(17,2,6,5,glass); d.r(0,6,34,9,K); d.r(1,7,32,7,col); d.r(1,12,32,2,"#00000040"); d.r(31,8,2,3,"#fff1a6"); d.r(1,8,2,3,"#ff8a7d"); d.r(18,9,3,1,K)
        if roof: d.r(12,-3,8,3,K); d.r(13,-2,6,2,roof)
        for x in (4,22):
            d.r(x,11,8,8,K); d.r(x+1,12,6,6,"#3a4050"); d.r(x+3,14,2,2,"#d7dee8"); d.r(x+(5 if w else 2),13 if w else 16,1,1,"#d7dee8")
        out.append(d)
    return out
def street(t):
    c=TH[t]; K=c["K"]; N=t=="dark"; bg=Cv(); st=[7]
    def rnd(n): st[0]=(st[0]*1103515245+12345)%2**31; return (st[0]>>8)%n
    for y in range(G):
        k=min(4,y//20)
        for x in range(SW): bg.p[x,y]=SKY[t][k+1] if k<4 and y%20>=17 and (x+y)%2==0 else SKY[t][k]
    if N:
        for _ in range(70): bg.r(rnd(SW),rnd(46),1,1,["#ffffff","#b9c0ff","#ffe9a8"][rnd(3)])
    for y in range(-7,8):
        for x in range(-7,8):
            if x*x+y*y<=50 and (not N or (x+4)**2+(y+2)**2>38): bg.p[30+x,16+y]="#fff3c4" if N else "#ffd84a"
    f1,f2,fl=FAR[t]; x=0
    while x<SW:
        w=9+rnd(14); h=40+rnd(34); bg.r(x,G-h,min(w,SW-x),h,f1); x+=w
    x=0
    while x<SW:
        w=12+rnd(14); h=22+rnd(28); bg.r(x,G-h,min(w,SW-x),h,f2)
        for yy in range(G-h+4,G-4,5):
            for q in range(x+2,min(x+w-3,SW-2),4):
                if rnd(3)==0: bg.r(q,yy,2,2,fl)
        x+=w+rnd(5)
    P1,P2=("#5b6478","#454d60") if N else ("#c3cad5","#a3adbb")
    bg.r(0,G,SW,11,P1); bg.r(0,G,SW,1,P2); bg.r(0,G+5,SW,1,P2)
    for x in range(0,SW,12): bg.r(x+4,G,1,5,P2); bg.r(x+9,G+5,1,6,P2)
    bg.r(0,G+11,SW,1,"#e2e7ee"); bg.r(0,G+12,SW,2,"#2c3242" if N else "#6d7685")
    RD,RS=("#262b38","#2f3545") if N else ("#5a6272","#666f80")
    bg.r(0,G+14,SW,30,RD)
    for _ in range(420): bg.r(rnd(SW-1),G+14+rnd(30),2,1,RS)
    for x in range(4,SW,18):
        if not 138<x+10<168: bg.r(x,G+28,10,2,"#ffcf3a")
    for y in range(G+16,G+43,5): bg.r(144,y,17,3,"#e8ecf2")
    bg.r(60,G+37,9,3,"#151924" if N else "#434a58"); bg.r(62,G+38,5,1,RS); bg.r(0,G+44,SW,2,P1)
    L=[("s",bg,"","")]
    for x,y,d in((60,20,0),(262,10,1),(415,18,2)):
        q=Cv(); col="#4b4a86" if N else "#ffffff"; q.r(x,y+4,26,4,col); q.r(x+5,y+1,14,4,col); q.r(x+9,y-1,7,3,col); L.append(("s",q,"cl",f' style="animation-delay:-{d*13}s"'))
    sh=[shop(t,0,"Kredits","OPEN",38,LIT["Kredits."],coins),shop(t,1,"juniornerd","OPEN",22,LIT["juniornerd"],crt),shop(t,2,"Brtr","CLOSED",30,True,trade),site(t),lot(t)]
    for i,ls in enumerate(sh): L+=[("s",mv(q,i*76),cl,e) for q,cl,e in ls]
    fr=Cv()
    fr.r(311,24,2,30,c["conc2"]); fr.box(313,25,48,13,"#16803a",K); fr.r(314,26,46,1,"#4ade80"); fr.t(337,29,"MAIN ST","#ffffff",mid=True)
    g1,g2=("#2c7a45","#3f9a5a") if N else ("#2f9a4e","#55bd6d")
    for x,h in((402,42),(441,50)):
        fr.r(x-1,G-h+8,4,h-4,"#6b4522")
        for y in range(-11,12):
            for q in range(-12,13):
                if q*q*.8+y*y<=112+((q*7+y*5)%5)*5: fr.p[x+q,G-h+y]=g2 if (q+y*2)%7<2 and y<4 else g1
    fr.box(410,G-7,22,3,"#b5793f",K); fr.box(410,G-13,22,4,"#b5793f",K); fr.r(412,G-4,2,6,K); fr.r(428,G-4,2,6,K)
    LX=(76,152,228,384)
    for x in LX: fr.r(x-1,74,2,42,K); fr.r(x-2,G+3,4,4,K); fr.box(x-4,65,8,9,"#ffe48a" if N else "#f4f6f9",K); fr.r(x-2,63,4,2,K)
    for x in (39,115,191): fr.r(x-1,G-3,7,6,"#8d5a34"); fr.r(x-2,G-8,9,5,g1); fr.r(x,G-10,4,2,g2); fr.r(x,G-7,1,1,"#ff8fb0"); fr.r(x+4,G-6,1,1,"#ffd84a")
    fr.r(368,G-2,5,8,"#e5484d"); fr.r(367,G,7,2,"#e5484d"); fr.r(369,G-4,3,2,"#b52f35")
    fr.spr(322,G+3,["K.K....K","KKK....K","KKKKKKK.",".KKKKKK.",".K.K.K.K"],{"K":"#e08a3c"})
    L.append(("s",fr,"",""))
    if N:
        for x in LX:
            g=Cv()
            for y in range(75,G+9):
                w=3+(y-75)//4
                for q in range(-w,w):
                    if (q+y)%2==0: g.p[x+q,y]="#ffe48a"
            L.append(("s",g,"",' opacity=".25"'))
    def ped(shirt,pants,hair,y):
        o=[]
        for legs in (["..PPPPPP..",".PP...PP..",".PP....PP.",".KK....KK."],["..PPPPPP..","...PPPP...","...PPPP...","...KKKK..."]): o.append(Cv().spr(0,y,ME[:11]+legs,dict(PM,T=shirt,P=pants,H=hair)))
        return o
    L.append(("m",ped("#8b5cf6","#22303c","#111111",G-6),"w1",".5s")); L.append(("m",ped("#f5c518","#31457a","#7a3b12",G-5),"w2",".6s"))
    fs=[]
    for i in (0,1):
        q=Cv().spr(42,G+17,RUN[i],dict(H="#2b1a12",S="#d99a6c",B="#35d0c0",P="#e8ecf2",W="#ff6a13"))
        body=Cv().spr(1,G+10-i,HB+HL[i],dict(D="#a5673c",K="#07090f",R="#e5484d",L="#d7dee8"))
        for (x,y) in list(body.p):   # pale outline so the rider reads on dark tarmac
            for a,b in((1,0),(-1,0),(0,1),(0,-1)):
                if (x+a,y+b) not in body.p: q.p.setdefault((x+a,y+b),"#8b95a7")
        q.p.update(body.p); q.r(-4-i*2,G+25,3,1,"#b9a27d"); q.r(-8+i*3,G+23,2,1,"#b9a27d"); fs.append(q)
    L.append(("m",fs,"hr",".36s"))
    gl="#6f8fb8" if N else "#bfe3f7"
    for col,roof,cl in(("#ffc21a","#ffffff","c1"),("#e5484d",None,"c2")): L.append(("m",[mv(q,0,G+25) for q in car(col,roof,K,gl)],cl,".3s"))
    def cut(x0,w,label):
        b=""
        for l in L:
            if l[0]=="m": b+=f'<g class="{l[2]}">'+"".join(f'<g class="{f}" style="animation-duration:{l[3]}">{q.out()}</g>' for q,f in zip(l[1],"az"))+"</g>"; continue
            _,q,cl,e=l; mg=20 if cl in("cl","sw") else 0; n=Cv(); n.p={k:v for k,v in q.p.items() if x0-mg<=k[0]<x0+w+mg}
            if n.p: b+=n.out() if not cl and not e else f'<g{f" class={chr(34)}{cl}{chr(34)}" if cl else ""}{e}>{n.out()}</g>'
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*2}" height="{SH*2}" viewBox="{x0} 0 {w} {SH}" shape-rendering="crispEdges" role="img" aria-label="{label}"><style>{CSS}{MOVE}</style>{b}</svg>'
    lab=["Kredits, open source","juniornerd, open source","Brtr, closed source, lights on","Eat Dust, a building site","Vacant lot on Main St. Your idea?"]
    for i,n in enumerate(["kredits","juniornerd","brtr","eatdust","vacant"]): put(f"{n}-{t}",cut(i*76,76,lab[i]))
    put(f"vacant-{t}-mobile",cut(304,152,lab[4]))

def active(repo):
    q=urllib.request.Request(f"https://api.github.com/repos/{OWNER}/{repo}",headers={"Accept":"application/vnd.github+json"})
    if os.environ.get("GITHUB_TOKEN"): q.add_header("Authorization","Bearer "+os.environ["GITHUB_TOKEN"])
    with urllib.request.urlopen(q,timeout=30) as f: pushed=json.load(f)["pushed_at"]
    return dt.datetime.now(dt.timezone.utc)-dt.datetime.fromisoformat(pushed.replace("Z","+00:00"))<dt.timedelta(days=ACTIVE_DAYS)
def put(name,s): (OUT/f"{name}.svg").write_text(s,encoding="utf-8",newline="\n")
if __name__=="__main__":
    repos=["Kredits.","juniornerd"]
    LIT={r:r in sys.argv[2:] for r in repos} if sys.argv[1:2]==["--lit"] else {r:active(r) for r in repos}
    OUT.mkdir(exist_ok=True)
    for t in TH:
        street(t); put(f"skills-{t}",skillset(t,0)); put(f"skills-{t}-mobile",skillset(t,1))
