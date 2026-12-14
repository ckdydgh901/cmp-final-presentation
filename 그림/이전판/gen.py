import sys,json
D=sys.argv[1]
NAVY,BLUE,LIGHT,SUB,CU,HI,WATER="#0a4386","#185fb3","#cfe0f5","#c3ccd8","#e0893e","#f4b942","#e6f2ff"
def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="510" height="420" viewBox="0 0 510 420">{body}</svg>'
def rect(x,y,w,h,f,rx=0,s=None): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}"'+(f' stroke="{s}" stroke-width="3"' if s else '')+'/>'
def path(d,f="none",s=None,w=3,dash=None): return f'<path d="{d}" fill="{f}"'+(f' stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if s else '')+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def dot(x,y,r,f): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>'
def down(x,y1,y2,c=BLUE): return path(f"M{x-9} {y1}H{x+9}V{y2-16}H{x+20}L{x} {y2}L{x-20} {y2-16}H{x-9}Z",c)
def lead(x1,y,x2=392): return path(f"M{x1} {y}H{x2}",s=SUB,w=2)

# 1: chemical + mechanical polishing, cross section
b=down(200,4,56)
b+=rect(70,62,260,44,BLUE,10,NAVY)                      # carrier head
b+=rect(50,108,300,36,SUB,4,NAVY)                       # wafer
film="M50 144H350V172Q330 196 308 172H272Q250 200 228 172H172Q150 196 128 172H92Q71 198 50 172Z"
b+=path(film,LIGHT,NAVY)
b+=path("M50 174Q71 200 92 174H128Q150 198 172 174H228Q250 202 272 174H308Q330 198 350 174",s=HI,w=8)   # reacted skin
b+=rect(20,196,360,70,WATER,14)                         # slurry
for x,y,r in [(48,226,8),(92,244,7),(118,214,6),(152,240,9),(196,222,7),(236,247,8),(262,218,6),(300,240,9),(340,220,7),(364,246,6)]: b+=dot(x,y,r,NAVY)
for x,y,r in [(70,210,4),(176,208,4),(214,252,4),(282,252,4),(322,206,4)]: b+=dot(x,y,r,HI)
pad="M20 272"+"".join(f"Q{x+9} 252 {x+18} 272H{x+30}" for x in range(20,380,30))+"V322H20Z"
b+=path(pad,NAVY)
b+=rect(20,324,360,30,SUB,6)                            # platen
b+=path("M80 378Q200 408 320 378",s=BLUE,w=8)+path("M300 368L326 377L309 398",s=BLUE,w=8)
for x1,y in [(226,30),(354,126),(354,178),(384,232),(384,300),(340,388)]: b+=lead(x1,y)
S1=svg(b); L1=[("압력",30),("웨이퍼",126),("반응층",178),("슬러리",232),("연마 패드",300),("회전",388)]

# 2: step height before/after, with depth-of-focus band
def metals(base): return "".join(rect(x,base-30,56,30,CU,3,NAVY) for x in (58,172,286))
def band(y): return f'<rect x="14" y="{y-11}" width="372" height="22" fill="{HI}" fill-opacity="0.28"/>'+path(f"M14 {y-11}H386M14 {y+11}H386",s=HI,w=3,dash="9 7")
def hills(x): return f"H{x-18}Q{x-6} 114 {x-4} 96Q{x-2} 82 {x+14} 82H{x+42}Q{x+58} 82 {x+60} 96Q{x+62} 114 {x+76} 114"
b=rect(20,160,360,30,SUB,4,NAVY)+path("M20 160V114"+"".join(hills(x) for x in (58,172,286))+"H380V160Z",LIGHT,NAVY)+metals(160)+band(98)
b+=down(200,200,248)
b+=rect(20,356,360,30,SUB,4,NAVY)+path("M20 356V312H380V356Z",LIGHT,NAVY)+metals(356)+band(312)
b+=lead(387,98,396)+lead(225,224)+lead(387,312,396)
S2=svg(b); L2=[("CMP 전",50),("초점 범위",98),("CMP",224),("CMP 후",274),("초점 범위",312)]

# 3: damascene: trench -> Cu fill (connected) -> CMP (separated)
XS=(66,176,286)
def trench(y):   # dielectric with three grooves, top at y
    d=f"M20 {y}"+"".join(f"H{x}V{y+46}H{x+48}V{y}" for x in XS)+f"H380V{y+72}H20Z"
    return path(d,LIGHT,NAVY)
def liner(y): return "".join(path(f"M{x+4} {y}V{y+42}H{x+44}V{y}",s=NAVY,w=6) for x in XS)
def fill(y): return "".join(rect(x+7,y,34,39,CU) for x in XS)
b=trench(18)+liner(18)
b+=down(200,100,128)
b+=trench(160)+liner(160)+fill(160)+rect(20,136,360,26,CU,5,NAVY)
b+=down(200,242,270)
b+=trench(300)+liner(300)+fill(300)+"".join(path(f"M{x+4} 300H{x+44}",s=NAVY) for x in XS)
b+=lead(384,40)+lead(384,150)+lead(384,324)
S3=svg(b); L3=[("홈 파기",40),("Cu 채우기",150),("CMP 후",324)]

for i,(s,L) in enumerate([(S1,L1),(S2,L2),(S3,L3)],1):
    open(f"{D}/fig{i}.svg","w").write(s)
    t="".join(f'<text x="398" y="{y+9}" font-size="25" fill="{NAVY}">{n}</text>' for n,y in L)
    open(f"{D}/prev{i}.svg","w").write(s.replace("</svg>",t+"</svg>"))
json.dump([L1,L2,L3],open(f"{D}/labels.json","w"),ensure_ascii=False)
