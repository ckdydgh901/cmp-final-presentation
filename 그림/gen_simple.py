import sys
D=sys.argv[1]
NAVY,BLUE,LIGHT,SUB,CU,WATER="#0a4386","#185fb3","#cfe0f5","#c3ccd8","#e0893e","#e6f2ff"
def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="510" height="420" viewBox="0 0 510 420">{body}</svg>'
def shape(d,f): return f'<path d="{d}" fill="{f}" stroke="{NAVY}" stroke-width="4" stroke-linejoin="round"/>'
def fill(d,f): return f'<path d="{d}" fill="{f}"/>'
def down(x,y1,y2): return fill(f"M{x-13} {y1}H{x+13}V{y2-22}H{x+30}L{x} {y2}L{x-30} {y2-22}H{x-13}Z",BLUE)
def dot(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{NAVY}"/>'

# 1: press + slurry + rubbing pad
b=down(255,22,104)
b+=shape("M105 120H405V160H105Z",SUB)
for x,y in ((52,124),(458,124)):
    b+=fill(f"M{x} {y}C{x+8} {y+18} {x+22} {y+30} {x+22} {y+46}A22 22 0 0 1 {x-22} {y+46}C{x-22} {y+30} {x-8} {y+18} {x} {y}Z",BLUE)
b+=f'<rect x="55" y="200" width="400" height="72" rx="16" fill="{WATER}"/>'
b+=shape("M105 160H405V192H380Q355 230 330 192H280Q255 230 230 192H180Q155 230 130 192H105Z",LIGHT)
for x,y,r in ((95,242,11),(165,234,13),(245,246,11),(325,234,13),(405,244,11)): b+=dot(x,y,r)
b+=f'<rect x="55" y="276" width="400" height="50" rx="10" fill="{NAVY}"/>'
b+=f'<path d="M110 354Q255 398 400 354" fill="none" stroke="{BLUE}" stroke-width="12" stroke-linecap="round"/>'
b+=f'<path d="M370 342L404 353L384 382" fill="none" stroke="{BLUE}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
S1=svg(b)

def g(body): return f'<g transform="translate(55,-20)">{body}</g>'
def base(y): return shape(f"M20 {y}H380V{y+30}H20Z",SUB)
def metals(y): return "".join(shape(f"M{x} {y-30}H{x+56}V{y}H{x}Z",CU) for x in (58,172,286))

# 2: bumpy -> flat
def hill(x): return f"H{x-18}Q{x-6} 114 {x-4} 96Q{x-2} 82 {x+14} 82H{x+42}Q{x+58} 82 {x+60} 96Q{x+62} 114 {x+76} 114"
b=base(160)+shape("M20 160V114"+"".join(hill(x) for x in (58,172,286))+"H380V160Z",LIGHT)+metals(160)
b+=down(200,220,282)
b+=base(356)+shape("M20 356V312H380V356Z",LIGHT)+metals(356)
S2=svg(g(b))

# 3: copper joined -> copper separated
XS=(66,176,286)
def trench(y,h): return shape(f"M20 {y}"+"".join(f"H{x}V{y+46}H{x+48}V{y}" for x in XS)+f"H380V{y+h}H20Z",LIGHT)
b=trench(110,80)
b+=shape("M20 84H380V110H334V156H286V110H224V156H176V110H114V156H66V110H20Z",CU)
b+=down(200,220,282)
b+=trench(312,74)+"".join(shape(f"M{x} 312H{x+48}V358H{x}Z",CU) for x in XS)
S3=svg(g(b))

for i,s in enumerate((S1,S2,S3),1): open(f"{D}/s{i}.svg","w").write(s)
