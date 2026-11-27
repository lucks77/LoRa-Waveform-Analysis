# Launch actuator release mechanism diagram (English) — python3 gen_mechanism_en.py -> mechanism_en.svg
W,H=1800,1330
o=[]
def a(s):o.append(s)
def T(x,y,t,sz=14,anc="middle",w="400",col="#111"):
    a(f'<text x="{x}" y="{y}" font-size="{sz}" text-anchor="{anc}" font-weight="{w}" fill="{col}">{t}</text>')
def box(x,y,w,h,fill="#fff",st="#333",rx=6,sw=1.6,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{st}" stroke-width="{sw}"{d}/>')
def ln(x1,y1,x2,y2,col="#333",sw=2,m=None,dash=None):
    mm=f' marker-end="url(#{m})"' if m else ''
    d=f' stroke-dasharray="{dash}"' if dash else ''
    a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}"{mm}{d}/>')
def path(d,col="#333",sw=2,fill="none",m=None):
    mm=f' marker-end="url(#{m})"' if m else ''
    a(f'<path d="{d}" stroke="{col}" stroke-width="{sw}" fill="{fill}"{mm}/>')
def spring(x1,y,x2,n=10,amp=9,col="#7a5b00"):
    step=(x2-x1)/n;d=f"M{x1},{y}"
    for i in range(n):d+=f" L{x1+step*(i+.5)},{y+(amp if i%2 else -amp)}"
    d+=f" L{x2},{y}";path(d,col,2)

RED,BLU,GRN,ORG="#c0392b","#1f4e9e","#0a7d5a","#d35400"
a(f'<rect width="{W}" height="{H}" fill="#fff"/>')
T(W/2,40,"EXOLAUNCH 8\" Adapter — Launch Actuator Release and Ejection Mechanism (photo-based estimate)",26,w="700")
T(W/2,66,"L/R D-subs = two independent channels (A/B) · restraints in SERIES → either channel alone releases everything (OR logic)",14,col="#444")

# ---------------- Panel 1: redundancy path ----------------
box(30,90,1740,250,"#fbfbfb","#999",10)
T(50,118,"① Signal path (redundant)",18,"start","700")
def chain(y,ch,conn,side,col):
    box(60,y,230,64,"#fdecea",col);T(175,y+26,f"LV FIRE channel {ch}",15,w="700");T(175,y+48,"ARM → FIRE, own power",12,col="#555")
    ln(290,y+32,370,y+32,col,2.4,"ar")
    box(370,y,210,64,"#eee","#222");T(475,y+26,f"{conn}  D-sub ({side})",15,w="700");T(475,y+48,f"FIRE_{ch}± · SEP{1 if ch=='A' else 2} · SHIELD",12,col="#555")
    ln(580,y+32,660,y+32,col,2.4,"ar")
    box(660,y,250,64,"#fff4e8",ORG);T(785,y+26,f"ACT-{ch} release device ({side})",15,w="700");T(785,y+48,"heat → pin retract / cord cut",12,col="#555")
    ln(910,y+32,1010,y+32,GRN,2.4,"arg")
    box(1010,y,220,64,"#e6f6f0",GRN);T(1120,y+26,f"Anchor {ch} released",15,w="700");T(1120,y+48,"one strap end free",12,col="#555")
chain(140,"A","J1","left",RED);chain(240,"B","J2","right",RED)
# OR gate
path("M1270,175 Q1330,175 1360,240 Q1330,305 1270,305 Q1300,240 1270,175 Z","#000",2,"#fff")
T(1318,246,"OR",18,w="700")
ln(1230,172,1285,200,GRN,2.4);ln(1230,272,1285,280,GRN,2.4)
ln(1360,240,1420,240,GRN,2.6,"arg")
box(1420,170,330,140,"#e6f6f0",GRN)
T(1585,198,"Latch block out → main springs released",15,w="700")
T(1585,224,"→ linkage opens all 12 clamp jaws at once",13)
T(1585,248,"→ separation springs eject the S/C",13)
T(1585,272,"→ SEP1/SEP2 open = separation confirmed",13)
T(1585,296,"(A only / B only / A+B — all release)",12,col="#555")

# ---------------- Panel 2: latch kinematics ----------------
def latch(ox,released):
    box(ox,370,840,500,"#fbfbfb","#999",10)
    T(ox+20,398,"② Latch concept — "+("RELEASED" if released else "LOCKED"),18,"start","700")
    cx=ox+420
    box(ox+130,430,580,330,"#f2f2f2","#222",10,2)       # housing
    T(cx,748,"LAUNCH housing (expected interior, cover removed)",12,col="#555")
    # actuators
    for side,(ax,lab,conn) in enumerate(((ox+150,"ACT-A","J1"),(ox+590,"ACT-B","J2"))):
        box(ax,600,100,60,"#fff4e8",ORG);T(ax+50,626,lab,14,w="700");T(ax+50,646,"(SMA/hot-wire)",11)
        cxn=ox+130-40 if side==0 else ox+710
        box(cxn,610,40,40,"#ccc","#222",3);T(cxn+20,676,conn,12,w="700")
        ln(cxn+(40 if side==0 else 0),630,ax+(0 if side==0 else 100),630,RED,2.2)
    # anchor pins
    pinA=(ox+250,600) ; pinB=(ox+590,600)
    # latch block
    by=520 if not released else 470
    box(cx-35,by,70,50,"#cfe8ff",BLU,4,2);T(cx,by+30,"LATCH",12,w="700")
    # strap
    if not released:
        path(f"M{pinA[0]-5},{pinA[1]+5} L{cx-35},{by-4} L{cx+35},{by-4} L{pinB[0]+5},{pinB[1]+5}","#6b3fa0",4)
        a(f'<circle cx="{pinA[0]-5}" cy="{pinA[1]+5}" r="7" fill="#333"/>');a(f'<circle cx="{pinB[0]+5}" cy="{pinB[1]+5}" r="7" fill="#333"/>')
        T(cx,by-14,"restraint strap/cord (ends = pin A and pin B)",12,col="#6b3fa0",w="700")
        ln(cx,by+90,cx,by+55,BLU,2,"arb");T(cx-8,by+92,"wedge ↑ (strap holds)",11,"end",col=BLU)
    else:
        path(f"M{pinA[0]-30},{pinA[1]+30} Q{cx-90},{by+60} {cx-35},{by-4} L{cx+35},{by-4} L{pinB[0]+5},{pinB[1]+5}","#6b3fa0",4)
        a(f'<circle cx="{pinB[0]+5}" cy="{pinB[1]+5}" r="7" fill="#333"/>')
        a(f'<circle cx="{pinA[0]-5}" cy="{pinA[1]+5}" r="7" fill="none" stroke="#333" stroke-dasharray="3 2"/>')
        T(pinA[0]+40,pinA[1]+92,"pin A retracted / cord cut (channel A only)",12,col=RED,w="700")
        T(cx,by-14,"strap slack → latch block pops up",12,col="#6b3fa0",w="700")
        ln(cx,by+90,cx,by+55,BLU,2,"arb")
    # drive rods with hooks + outer drive levers and main springs
    for s in (-1,1):
        lx=cx+s*340; d=15 if not released else 45
        ex=lx+s*d*(65/120)                     # lever point at rod height
        hx=cx+s*35+(s*70 if released else 0)
        ln(hx,545,ex,545,"#333",5)
        path(f"M{hx},545 L{hx-s*14},532","#333",5)
        ln(lx,480,lx+s*d,600,"#111",8)
        a(f'<circle cx="{lx}" cy="480" r="7" fill="#999" stroke="#111"/>')
        anc=cx+s*405
        spring(min(lx+s*d,anc),600,max(lx+s*d,anc),6,7)
        a(f'<rect x="{anc-(0 if s>0 else 6)}" y="585" width="6" height="30" fill="#555"/>')
        if released: ln(cx+s*150,520,cx+s*230,520,GRN,2.6,"arg")
    T(cx-340,466,"L drive lever",12,col="#333");T(cx+340,466,"R drive lever",12,col="#333")
    T(cx,800,"Large tension springs (long L/R levers, Photo 2) = main drive energy",13,w="700",col="#7a5b00")
    if not released:
        T(cx,828,"Drive-rod hooks caught on latch block — springs preloaded",13)
        T(cx,852,"Holds only while pins A AND B both hold the strap (series restraint)",13,col=RED)
    else:
        T(cx,828,"Hooks slip → rods move outward → levers rotate → ring linkage driven",13)
        T(cx,852,"Releases even with pin B intact (B does the same if A fails)",13,col=GRN)
latch(30,False);latch(930,True)
ln(875,620,925,620,GRN,4,"arg")

# ---------------- Panel 3: timeline ----------------
box(30,895,1740,200,"#fbfbfb","#999",10)
T(50,923,"③ Ejection sequence",18,"start","700")
steps=[("t0","FIRE cmd","LV sends fire current to J1(A)/J2(B), simultaneous or A→delay→B",RED),
("t1","Device acts","Heating → pin retracts / cord cut (tens of ms to s, device-dependent)",ORG),
("t2","Latch release","Strap slackens → latch block pops → drive rods freed",BLU),
("t3","12 jaws open","Main springs rotate levers → ring linkage → green jaws rotate together (ms)",GRN),
("t4","S/C ejection","Separation springs push upper ring (S/C) off, low shock and tip-off",GRN),
("t5","Confirm","SEP1/SEP2 open → LV telemetry; S/C kill SW released → power ON",BLU)]
for i,(t,h,d,c) in enumerate(steps):
    x=50+i*287
    box(x,940,270,140,"#fff",c,8,2)
    T(x+18,970,t,20,"start","700",c);T(x+70,970,h,16,"start","700")
    words=d;lines=[];cur=""
    for wd in words.split(" "):
        if len(cur+wd)>25:lines.append(cur);cur=wd+" "
        else:cur+=wd+" "
    lines.append(cur)
    for k,l in enumerate(lines):T(x+14,998+k*20,l,13,"start")
    if i<5: ln(x+270,1010,x+287,1010,"#333",2,"ar")

# ---------------- Panel 4: candidates + notes ----------------
box(30,1110,1060,205,"#fffdf4","#b9a24a",10)
T(50,1136,"④ Release device candidates (what is behind the D-sub)",17,"start","700")
rows=[("Candidate","Action","Release time","After test","Clue"),
("SMA pin puller","SMA heats → pin retracts","~0.05 s – a few s","reset w/ tool","reusable, reset tool exists"),
("Hot-wire cutter + cord","NiCr wire → cuts Dyneema","~a few s","replace cord","spare cord kit, knots/ties"),
("Frangibolt-type","SMA ring heats → bolt fractures","~tens of s","replace bolt","spare notched bolts")]
cw=[150,240,140,120,370]
for r,row in enumerate(rows):
    x=50
    for c,v in enumerate(row):
        box(x,1148+r*38,cw[c],38,"#eee" if r==0 else "#fff","#777",0,0.8)
        T(x+cw[c]/2,1172+r*38,v,12.5,w="700" if r==0 else "400");x+=cw[c]
box(1110,1110,660,205,"#f3fbf8",GRN,10)
T(1130,1136,"⑤ Open questions",17,"start","700")
for k,l in enumerate(["· Most likely: L/R devices hold both ends of one restraint (series)",
"   (matches D-subs on both sides; OR release)",
"· Ejection spring location not visible — plungers between rings or",
"   protrusion on housing top (Photo 1)",
"· Open carbon cover / measure J1·J2 pin resistance / post-test replaced",
"   parts reveal the device type",
"· Times/velocities are typical industry ranges — confirm with ICD"]):
    T(1130,1166+k*21,l,13,"start")

defs='''<defs>
<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#333"/></marker>
<marker id="arg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#0a7d5a"/></marker>
<marker id="arb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#1f4e9e"/></marker></defs>'''
open('mechanism_en.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Liberation Sans, Arial, sans-serif">{defs}'+"\n".join(o)+'</svg>')
