# Launch actuator 해제 메커니즘 추정도 생성 (python3 gen_mechanism.py -> mechanism.svg)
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
T(W/2,40,"EXOLAUNCH 8\" 어댑터 — Launch Actuator 해제·사출 메커니즘 (사진 기반 추정)",26,w="700")
T(W/2,66,"좌·우 D-sub = 독립 2채널(A/B) 이중화 · 두 구속점을 '직렬'로 배치 → 어느 한 채널만 작동해도 전체 해제 (OR 논리)",14,col="#444")

# ---------------- Panel 1: redundancy path ----------------
box(30,90,1740,250,"#fbfbfb","#999",10)
T(50,118,"① 신호 경로 (이중화)",18,"start","700")
def chain(y,ch,conn,side,col):
    box(60,y,230,64,"#fdecea",col);T(175,y+26,f"LV FIRE 채널 {ch}",15,w="700");T(175,y+48,"ARM → FIRE, 독립 전원",12,col="#555")
    ln(290,y+32,370,y+32,col,2.4,"ar")
    box(370,y,210,64,"#eee","#222");T(475,y+26,f"{conn}  D-sub ({side})",15,w="700");T(475,y+48,f"FIRE_{ch}± · SEP{1 if ch=='A' else 2} · SHIELD",12,col="#555")
    ln(580,y+32,660,y+32,col,2.4,"ar")
    box(660,y,250,64,"#fff4e8",ORG);T(785,y+26,f"ACT-{ch} 릴리스 소자 ({side})",15,w="700");T(785,y+48,"가열 → 핀 후퇴 / 코드 용단",12,col="#555")
    ln(910,y+32,1010,y+32,GRN,2.4,"arg")
    box(1010,y,220,64,"#e6f6f0",GRN);T(1120,y+26,f"구속 앵커 {ch} 해제",15,w="700");T(1120,y+48,"스트랩 한쪽 끝 자유",12,col="#555")
chain(140,"A","J1","좌측",RED);chain(240,"B","J2","우측",RED)
# OR gate
path("M1270,175 Q1330,175 1360,240 Q1330,305 1270,305 Q1300,240 1270,175 Z","#000",2,"#fff")
T(1318,246,"OR",18,w="700")
ln(1230,172,1285,200,GRN,2.4);ln(1230,272,1285,280,GRN,2.4)
ln(1360,240,1420,240,GRN,2.6,"arg")
box(1420,170,330,140,"#e6f6f0",GRN)
T(1585,198,"래치 블록 이탈 → 메인 스프링 방출",15,w="700")
T(1585,224,"→ 링키지가 클램프 조 12개 동시 개방",13)
T(1585,248,"→ 분리 스프링이 위성 사출",13)
T(1585,272,"→ SEP1/SEP2 개방 = 분리 확인",13)
T(1585,296,"(A만 / B만 / A+B 동시 모두 해제 성공)",12,col="#555")

# ---------------- Panel 2: latch kinematics ----------------
def latch(ox,released):
    box(ox,370,840,500,"#fbfbfb","#999",10)
    T(ox+20,398,"② 래치 개념도 — "+("해제 후 (RELEASED)" if released else "결합 상태 (LOCKED)"),18,"start","700")
    cx=ox+420
    box(ox+130,430,580,330,"#f2f2f2","#222",10,2)       # housing
    T(cx,748,"LAUNCH 하우징 (카본 커버 제거 시 예상 내부)",12,col="#555")
    # actuators
    for side,(ax,lab,conn) in enumerate(((ox+150,"ACT-A","J1"),(ox+590,"ACT-B","J2"))):
        box(ax,600,100,60,"#fff4e8",ORG);T(ax+50,626,lab,14,w="700");T(ax+50,646,"(SMA/열선)",11)
        cxn=ox+130-40 if side==0 else ox+710
        box(cxn,610,40,40,"#ccc","#222",3);T(cxn+20,676,conn,12,w="700")
        ln(cxn+(40 if side==0 else 0),630,ax+(0 if side==0 else 100),630,RED,2.2)
    # anchor pins
    pinA=(ox+250,600) ; pinB=(ox+590,600)
    # latch block
    by=520 if not released else 470
    box(cx-35,by,70,50,"#cfe8ff",BLU,4,2);T(cx,by+30,"래치",12,w="700")
    # strap
    if not released:
        path(f"M{pinA[0]-5},{pinA[1]+5} L{cx-35},{by-4} L{cx+35},{by-4} L{pinB[0]+5},{pinB[1]+5}","#6b3fa0",4)
        a(f'<circle cx="{pinA[0]-5}" cy="{pinA[1]+5}" r="7" fill="#333"/>');a(f'<circle cx="{pinB[0]+5}" cy="{pinB[1]+5}" r="7" fill="#333"/>')
        T(cx,by-14,"구속 스트랩/코드 (양끝 = 핀 A·핀 B)",12,col="#6b3fa0",w="700")
        ln(cx,by+90,cx,by+55,BLU,2,"arb");T(cx-8,by+92,"갈고리 쐐기력 ↑ — 스트랩이 억제",11,"end",col=BLU)
    else:
        path(f"M{pinA[0]-30},{pinA[1]+30} Q{cx-90},{by+60} {cx-35},{by-4} L{cx+35},{by-4} L{pinB[0]+5},{pinB[1]+5}","#6b3fa0",4)
        a(f'<circle cx="{pinB[0]+5}" cy="{pinB[1]+5}" r="7" fill="#333"/>')
        a(f'<circle cx="{pinA[0]-5}" cy="{pinA[1]+5}" r="7" fill="none" stroke="#333" stroke-dasharray="3 2"/>')
        T(pinA[0]+40,pinA[1]+92,"핀 A 후퇴 / 코드 절단 (A 채널만 작동한 경우)",12,col=RED,w="700")
        T(cx,by-14,"스트랩 이완 → 래치 블록 튀어오름",12,col="#6b3fa0",w="700")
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
    T(cx-340,466,"좌 구동 레버",12,col="#333");T(cx+340,466,"우 구동 레버",12,col="#333")
    T(cx,800,"대형 인장 스프링(사진2 좌·우 긴 레버) = 메인 구동 에너지",13,w="700",col="#7a5b00")
    if not released:
        T(cx,828,"구동 로드 끝 갈고리가 래치 블록에 걸려 정지 — 스프링 예압 상태",13)
        T(cx,852,"핀 A, 핀 B가 스트랩 양끝을 붙잡고 있어야만 유지됨 (직렬 구속)",13,col=RED)
    else:
        T(cx,828,"갈고리 이탈 → 로드 바깥으로 이동 → 레버 회전 → 링 링키지 구동",13)
        T(cx,852,"핀 B가 그대로여도 해제됨 (A 고장 시엔 B가 같은 결과)",13,col=GRN)
latch(30,False);latch(930,True)
ln(875,620,925,620,GRN,4,"arg")

# ---------------- Panel 3: timeline ----------------
box(30,895,1740,200,"#fbfbfb","#999",10)
T(50,923,"③ 사출 시퀀스 (시간 순)",18,"start","700")
steps=[("t0","FIRE 명령","LV가 J1(A)·J2(B)로 점화 전류. 보통 동시 또는 A→지연→B",RED),
("t1","소자 작동","가열 → 핀 후퇴/코드 용단 (수십 ms~수 s, 소자 종류 의존)",ORG),
("t2","래치 해제","스트랩 이완 → 래치 블록 이탈 → 구동 로드 해방",BLU),
("t3","조 12개 개방","메인 스프링이 레버 회전 → 링 따라 링키지 → 녹색 조 동시 회전 (수 ms)",GRN),
("t4","위성 사출","분리 스프링이 상부 링(위성)을 밀어냄, 저충격·저회전",GRN),
("t5","분리 확인","SEP1/SEP2 접점 개방 → LV 텔레메트리 · 위성 Kill SW 해제 → 전원 ON",BLU)]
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
T(50,1136,"④ 릴리스 소자 후보 (D-sub 뒤에 무엇이 있나)",17,"start","700")
rows=[("후보","동작","해제 시간(통상)","시험 후","판별 단서"),
("SMA 핀 풀러","SMA 가열 → 핀 후퇴","~0.05 – 수 s","공구로 리셋","재사용·리셋 공구 존재"),
("열선 커터 + 코드","니크롬 열선 → Dyneema 용단","~수 s","코드 교체","교체용 코드 키트, 매듭/결속부"),
("Frangibolt류","SMA 링 가열 → 볼트 파단","~수십 s","볼트 교체","교체용 노치 볼트")]
cw=[150,240,140,120,370]
for r,row in enumerate(rows):
    x=50
    for c,v in enumerate(row):
        box(x,1148+r*38,cw[c],38,"#eee" if r==0 else "#fff","#777",0,0.8)
        T(x+cw[c]/2,1172+r*38,v,12.5,w="700" if r==0 else "400");x+=cw[c]
box(1110,1110,660,205,"#f3fbf8",GRN,10)
T(1130,1136,"⑤ 확인이 필요한 부분",17,"start","700")
for k,l in enumerate(["· 가장 유력: 좌·우 소자가 공통 구속 부재의 양끝을 잡는 직렬 배치",
"   (D-sub가 양쪽에 있는 배치와 일치, OR 해제 구조)",
"· 사출 스프링 위치는 사진으로 미확인 — 링 사이 플런저 또는",
"   하우징 상면 돌출부(사진1) 후보",
"· 카본 커버 개방 / J1·J2 핀 간 저항 측정 / 시험 후 교체 부품",
"   유무로 소자 종류 판별 가능",
"· 수치(시간·속도)는 업계 일반 범위 — Exolaunch ICD로 확정"]):
    T(1130,1166+k*21,l,13,"start")

defs='''<defs>
<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#333"/></marker>
<marker id="arg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#0a7d5a"/></marker>
<marker id="arb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#1f4e9e"/></marker></defs>'''
open('mechanism.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Noto Sans CJK KR, WenQuanYi Zen Hei, sans-serif">{defs}'+"\n".join(o)+'</svg>')
