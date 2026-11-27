import math
W,H=1800,1260
o=[]
def a(s):o.append(s)
L='stroke="#000" fill="none"'
def line(x1,y1,x2,y2,c="obj"):
    st={"obj":'stroke="#000" stroke-width="1.8"',"thin":'stroke="#000" stroke-width="0.7"',
        "hid":'stroke="#000" stroke-width="0.9" stroke-dasharray="6 3"',"ctr":'stroke="#c00" stroke-width="0.7" stroke-dasharray="18 3 3 3"'}[c]
    a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {st}/>')
def circ(x,y,r,c="obj",fill="none"):
    st={"obj":'stroke="#000" stroke-width="1.8"',"thin":'stroke="#000" stroke-width="0.7"',"hid":'stroke="#000" stroke-width="0.9" stroke-dasharray="6 3"',"ctr":'stroke="#c00" stroke-width="0.7" stroke-dasharray="18 3 3 3"'}[c]
    a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" {st} fill="{fill}"/>')
def text(x,y,t,sz=13,anc="middle",w="400",rot=None,col="#000"):
    tr=f' transform="rotate({rot} {x} {y})"' if rot is not None else ''
    a(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{sz}" text-anchor="{anc}" font-weight="{w}" fill="{col}"{tr}>{t}</text>')
def arrow(x,y,ang):
    l=9;w=3
    p=[(x,y),(x-l*math.cos(ang)+w*math.sin(ang),y-l*math.sin(ang)-w*math.cos(ang)),(x-l*math.cos(ang)-w*math.sin(ang),y-l*math.sin(ang)+w*math.cos(ang))]
    a('<polygon points="'+" ".join(f"{px:.1f},{py:.1f}" for px,py in p)+'" fill="#000"/>')
def dimh(x1,x2,y,yref1,yref2,t):
    line(x1,yref1,x1,y+(4 if y>yref1 else -4),"thin");line(x2,yref2,x2,y+(4 if y>yref2 else -4),"thin")
    line(x1,y,x2,y,"thin");arrow(x1,y,math.pi);arrow(x2,y,0);text((x1+x2)/2,y-4,t,12)
def dimv(y1,y2,x,xref1,xref2,t):
    line(xref1,y1,x+(4 if x>xref1 else -4),y1,"thin");line(xref2,y2,x+(4 if x>xref2 else -4),y2,"thin")
    line(x,y1,x,y2,"thin");arrow(x,y1,-math.pi/2);arrow(x,y2,math.pi/2);text(x-5,(y1+y2)/2,t,12,rot=-90)
def leader(x1,y1,x2,y2,t,anc="start"):
    line(x1,y1,x2,y2,"thin");arrow(x1,y1,math.atan2(y1-y2,x1-x2));line(x2,y2,x2+(60 if anc=="start" else -60),y2,"thin")
    text(x2+(4 if anc=="start" else -4),y2-4,t,12,anc)

# frame
a(f'<rect width="{W}" height="{H}" fill="#fff"/>')
a(f'<rect x="15" y="15" width="{W-30}" height="{H-30}" {L} stroke-width="2.5"/>')

# ===== TOP VIEW =====  scale 1.6 px/mm (≈1:2 on A2 print)
S=1.6; cx,cy=380,385
text(cx,95,"TOP VIEW — upper ring (S/C side)",17,w="700")
Rc=203.2/2; wr=9   # ring centreline radius, half-width
circ(cx,cy,(Rc+wr)*S);circ(cx,cy,(Rc-wr)*S)
circ(cx,cy,Rc*S,"ctr")
line(cx-(Rc+40)*S,cy,cx+(Rc+40)*S,cy,"ctr");line(cx,cy-(Rc+40)*S,cx,cy+(Rc+40)*S,"ctr")
for i in range(12):
    t=math.radians(i*30+15)
    bx,by=cx+Rc*S*math.cos(t),cy-Rc*S*math.sin(t)
    circ(bx,by,11*S);circ(bx,by,6.5*S)
# mounting tabs at 45/135/225/315
for d in (45,135,225,315):
    t=math.radians(d)
    r1,r2=Rc+wr,Rc+48
    for off in (-6,6):
        pt=lambda r:(cx+r*S*math.cos(t)-off*S*math.sin(t),cy-r*S*math.sin(t)-off*S*math.cos(t))
        p1,p2=pt(r1),pt(r2);line(*p1,*p2)
    ex,ey=cx+r2*S*math.cos(t),cy-r2*S*math.sin(t)
    a(f'<path d="M{ex-6*S*math.sin(t):.1f},{ey-6*S*math.cos(t):.1f} A{6*S},{6*S} 0 0 0 {ex+6*S*math.sin(t):.1f},{ey+6*S*math.cos(t):.1f}" stroke="#000" stroke-width="1.8" fill="none" transform="rotate(180 {ex:.1f} {ey:.1f})"/>')
    circ(ex,ey,2.6*S)
# actuator housing (bottom, hidden under ring -> show outline)
hx,hy=cx-60*S,cy+(Rc-14)*S
a(f'<rect x="{hx:.1f}" y="{hy:.1f}" width="{120*S:.1f}" height="{40*S:.1f}" stroke="#000" stroke-width="0.9" stroke-dasharray="6 3" fill="none"/>')
# dims
dimh(cx-Rc*S,cx+Rc*S,cy-(Rc+60)*S,cy,cy,"⌀203.2 (8\") B.C. — interface datum")
dimh(cx-(Rc+wr)*S,cx+(Rc+wr)*S,cy+(Rc+62)*S,cy,cy,"⌀221 ring OD (REF)")
leader(cx+Rc*S*math.cos(math.radians(75)),cy-Rc*S*math.sin(math.radians(75)),cx+70,cy-(Rc+50)*S+10,"")
text(cx+128,cy-(Rc+50)*S+6,"12× bushing ⌀22/⌀13, 30° equal spacing",12,"start")
leader(cx+(Rc+48)*S*math.cos(math.radians(45)),cy-(Rc+48)*S*math.sin(math.radians(45)),cx+250,cy-150,"4× mounting tab ⌀5.2 thru")

# angle callout
a(f'<path d="M{cx+60} {cy} A60 60 0 0 0 {cx+60*math.cos(math.radians(15)):.1f} {cy-60*math.sin(math.radians(15)):.1f}" stroke="#000" stroke-width="0.7" fill="none"/>')
text(cx+80,cy-4,"15°",11,"start")
# section line A-A
line(cx-(Rc+30)*S,cy,cx-(Rc+16)*S,cy,"obj");line(cx-(Rc-16)*S,cy,cx-(Rc-26)*S,cy,"obj")
text(cx-(Rc+33)*S,cy-6,"A",16,"end","700");text(cx-(Rc-30)*S,cy-6,"A",16,"start","700")

# ===== SIDE VIEW =====  same scale
sy=880
text(cx,sy-140,"FRONT VIEW — assembled",17,w="700")
x0=cx-(Rc+wr)*S;x1=cx+(Rc+wr)*S
hU,hL=12,30  # upper ring height, lower ring height
yb=sy+40  # LV interface plane
# lower ring
a(f'<rect x="{x0:.1f}" y="{yb-hL*S:.1f}" width="{x1-x0:.1f}" height="{hL*S:.1f}" stroke="#000" stroke-width="1.8" fill="none"/>')
# clamp jaws band
for i in range(-3,4):
    jx=cx+Rc*S*math.sin(math.radians(i*30+15))
    a(f'<rect x="{jx-9*S:.1f}" y="{yb-(hL+8)*S:.1f}" width="{18*S:.1f}" height="{8*S:.1f}" stroke="#000" stroke-width="1.2" fill="#dff3ea"/>')
# upper ring
yu=yb-(hL+8)*S
a(f'<rect x="{x0:.1f}" y="{yu-hU*S:.1f}" width="{x1-x0:.1f}" height="{hU*S:.1f}" stroke="#000" stroke-width="1.8" fill="none"/>')
for i in range(-3,4):
    bx=cx+Rc*S*math.sin(math.radians(i*30+15))
    a(f'<rect x="{bx-11*S:.1f}" y="{yu-(hU+8)*S:.1f}" width="{22*S:.1f}" height="{8*S:.1f}" stroke="#000" stroke-width="1.5" fill="#efe3c8"/>')
    line(bx,yu-(hU+12)*S,bx,yb+6*S,"ctr")
# actuator housing front
a(f'<rect x="{cx-60*S:.1f}" y="{yb-hL*S:.1f}" width="{120*S:.1f}" height="{(hL+14)*S:.1f}" stroke="#000" stroke-width="1.8" fill="#eee"/>')
text(cx,yb-8*S,"LAUNCH ACTUATOR HOUSING",11,w="700")
a(f'<rect x="{cx+60*S:.1f}" y="{yb-6*S:.1f}" width="{14*S:.1f}" height="{12*S:.1f}" stroke="#000" stroke-width="1.5" fill="#ccc"/>')
leader(cx+67*S,yb+6*S,cx+200,yb+70,"J2 D-sub (right); J1 opposite side")
# lever arms (left/right)
for sgn in (-1,1):
    line(cx+sgn*(Rc+wr)*S,yb-10*S,cx+sgn*(Rc+45)*S,yb-26*S)
    circ(cx+sgn*(Rc+45)*S,yb-26*S,4)
# planes
line(x0-50,yb,x1+50,yb,"thin");text(x0-52,yb+4,"LV I/F",11,"end")
ytop=yu-(hU+8)*S
line(x0-50,ytop,x1+50,ytop,"thin");text(x0-52,ytop+4,"S/C I/F",11,"end")
dimv(ytop,yb,x1+40,x1,x1,"≈58")
dimv(yu-hU*S,yu,x0-20,x0,x0,"12")
dimv(yb-hL*S,yb,x0-20,x0,x0,"30")
dimh(cx-60*S,cx+60*S,yb+30*S,yb+14*S,yb+14*S,"≈120 (REF)")

# ===== SECTION A-A =====  scale 6 px/mm
SS=4.5; ox,oy=1050,560
text(1150,95,"SECTION A-A (enlarged)",17,w="700")
def R(x,y,w,h,fill="url(#hatch)",sw=1.8):
    a(f'<rect x="{ox+x*SS:.1f}" y="{oy-y*SS-h*SS:.1f}" width="{w*SS:.1f}" height="{h*SS:.1f}" stroke="#000" stroke-width="{sw}" fill="{fill}"/>')
# coordinates mm: x radial (0=ring centreline), y vertical (0=LV I/F)
R(-12,0,24,30)              # lower ring body
R(-12,22,5,8,"#fff",1)      # pocket hint
R(-9,30,18,8,"url(#hatch2)")# clamp jaw
R(-9,38,18,12)              # upper ring
R(-11,50,22,8,"url(#hatch3)") # bushing flange
R(-6.5,30,13,28,"#fff",1.4) # bushing bore (shown cleared)
# bushing groove engaged by jaw
a(f'<polygon points="{ox-9*SS},{oy-34*SS} {ox-6.5*SS},{oy-35*SS} {ox-6.5*SS},{oy-37*SS} {ox-9*SS},{oy-38*SS}" fill="#000"/>')
line(ox,oy-62*SS,ox,oy+6*SS,"ctr")
line(ox-30*SS,oy,ox+30*SS,oy,"thin");text(ox-31*SS,oy+4,"LV I/F",11,"end")
line(ox-30*SS,oy-58*SS,ox+30*SS,oy-58*SS,"thin");text(ox-31*SS,oy-58*SS+4,"S/C I/F",11,"end")
dimv(oy-58*SS,oy,ox+26*SS,ox+11*SS,ox+12*SS,"≈58")
dimh(ox-11*SS,ox+11*SS,oy-62*SS,oy-58*SS,oy-58*SS,"⌀22")
dimh(ox-6.5*SS,ox+6.5*SS,oy+14*SS,oy-30*SS,oy-30*SS,"⌀13 (M8 clearance)")
dimh(ox-12*SS,ox+12*SS,oy+24*SS,oy,oy,"24 (ring width, REF)")
leader(ox+5*SS,oy-34*SS,ox+45*SS,oy-28*SS,"② Clamp jaw (Ti, green anodized)")
leader(ox+9*SS,oy-44*SS,ox+45*SS,oy-44*SS,"③ Upper ring (Al 7075, black anodized)")
leader(ox+10*SS,oy-54*SS,ox+45*SS,oy-56*SS,"④ Grooved bushing (SS/brass)")
leader(ox+11*SS,oy-12*SS,ox+45*SS,oy-12*SS,"① Lower ring (Al 7075)")
leader(ox-8*SS,oy-36*SS,ox-40*SS,oy-46*SS,"Groove (jaw engagement)","end")

# ===== DETAIL B: release sequence =====
dx,dy=1000,800
text(1150,dy,"DETAIL B — release motion (schematic)",17,w="700")
for k,(lab,ang) in enumerate((("LOCKED",0),("RELEASED",-35))):
    bx=dx+60+k*330; by=dy+150
    circ(bx,by,11*4,"thin","#efe3c8");circ(bx,by,6.5*4,"thin","#fff")
    a(f'<g transform="rotate({ang} {bx-70} {by+60})"><path d="M{bx-50},{by+50} L{bx-50},{by-50} L{bx-40},{by-50} L{bx-40},{by+40} Z" fill="#9fe0c6" stroke="#000" stroke-width="1.5"/></g>')
    a(f'<g transform="rotate({-ang} {bx+70} {by+60})"><path d="M{bx+50},{by+50} L{bx+50},{by-50} L{bx+40},{by-50} L{bx+40},{by+40} Z" fill="#9fe0c6" stroke="#000" stroke-width="1.5"/></g>')
    text(bx,by+90,lab,13,w="700")
text(dx+225,dy+150,"→",34)
text(dx+225,dy+185,"ACT fires → levers rotate",11)

# ===== PARTS LIST =====
px,py=1000,1020
rows=[("No","Part","Material/Spec","Qty"),("1","Lower ring (LV side)","Al 7075-T7351, black anodized","1"),("2","Clamp jaw","Ti-6Al-4V, green anodized","12"),("3","Upper ring (S/C side)","Al 7075, black anodized","1"),("4","Grooved bushing","SS/brass, Ni plated","12"),("5","Lever linkage + tension spring","SS sheet / spring steel","6 set"),("6","Actuator housing","CFRP cover + Al body","1"),("7","Connector J1/J2 (L/R redundant)","D-sub 9 (REF)","2")]
cw=[40,200,260,60]
for r,row in enumerate(rows):
    xx=px
    for c,v in enumerate(row):
        a(f'<rect x="{xx}" y="{py+r*22}" width="{cw[c]}" height="22" stroke="#000" stroke-width="0.8" fill="{"#eee" if r==0 else "#fff"}"/>')
        text(xx+cw[c]/2,py+r*22+15,v,11.5,w="700" if r==0 else "400");xx+=cw[c]

# ===== TITLE BLOCK =====
tx,ty=1580,1020
a(f'<rect x="{tx}" y="{ty}" width="195" height="225" stroke="#000" stroke-width="1.8" fill="none"/>')
for i,(k,v) in enumerate((("Title","8\" sep. adapter"),("Model","EXOLAUNCH 8\" (REF)"),("S/N","C0804BA21F003"),("Unit","mm"),("Scale","1:2 (A-A enlarged)"),("Proj.","3rd angle"),("Tol.","REF (measure)"),("Date","2026-11-26"))):
    y=ty+i*28
    line(tx,y,tx+195,y,"thin");text(tx+6,y+18,k,11,"start",w="700");text(tx+70,y+18,v,11,"start")
line(tx+64,ty,tx+64,ty+225,"thin")

# notes
nx,ny=40,1110
for i,t in enumerate(("NOTES:",
 "1. Estimated geometry from two photos; all dimensions are REF. Except the ⌀203.2 (8\") interface, confirm by measurement.",
 "2. 12 bushings at 30°, offset 15° from horizontal axis (estimated). 4 tabs on 45° diagonals.",
 "3. Fasteners/torque, spring rates, separation velocity per Exolaunch ICD/User Manual.",
 "4. Hatching: cut surfaces. Hidden line: actuator housing outline below.")):
    text(nx,ny+i*20,t,12.5,"start",w="700" if i==0 else "400")

defs='''<defs>
<pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#fff"/><line x1="0" y1="0" x2="0" y2="8" stroke="#000" stroke-width="0.8"/></pattern>
<pattern id="hatch2" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><rect width="6" height="6" fill="#c8eedd"/><line x1="0" y1="0" x2="0" y2="6" stroke="#000" stroke-width="0.8"/></pattern>
<pattern id="hatch3" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="5" height="5" fill="#f1e4c4"/><line x1="0" y1="0" x2="0" y2="5" stroke="#000" stroke-width="0.6"/></pattern>
</defs>'''
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Liberation Sans, Arial, sans-serif">{defs}'+"\n".join(o)+'</svg>'
open('drawing_en.svg','w').write(svg)
