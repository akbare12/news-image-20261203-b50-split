from PIL import Image, ImageDraw, ImageFont
W=H=1024
CREAM=(246,238,220); INK=(18,18,20); TEAL=(0,105,110); NAVY=(16,42,72); RED=(178,34,34); GOLD=(196,138,30); PAPER=(252,248,236); GREY=(70,70,70)
SER="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"; SAN="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; REG="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p,s): return ImageFont.truetype(p,s)
img=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(img)
# SPLIT MASTHEAD: black left, navy right
d.rectangle([0,0,620,118],fill=INK); d.rectangle([620,0,1024,118],fill=NAVY); d.rectangle([612,0,620,118],fill=TEAL)
d.text((18,8),"THE WORLD",font=F(SER,58),fill=CREAM); d.text((20,76),"ONE DAY  ·  41 STORIES  ·  13 LEADS",font=F(SAN,17),fill=(240,205,120))
d.text((640,10),"THURSDAY",font=F(SER,40),fill=CREAM); d.text((640,56),"3 DECEMBER 2026",font=F(SAN,26),fill=(140,220,215)); d.text((640,90),"World news, checked & sourced",font=F(REG,15),fill=CREAM)
# TICKER: Clipper first
d.rectangle([0,118,1024,146],fill=TEAL)
d.text((14,123),"CLIPPER 20:14  ·  3,200 KM FLYBY  ·  KYIV 4 DEAD  ·  NEPAL 1,370 DEAD  ·  OIL $84.72  ·  BITCOIN -14%",font=F(SAN,17),fill=(255,255,255))
CARDS=[
(1,"KYIV: 4 DEAD IN OBOLON","Wed strike; embassy hit;\nOpera marks 90 years","BBC/Reuters","CONFIRMED","mal"),
(2,"NEPAL FLOODS: 1,370 DEAD","3,915 · 5,366 declared\n33,000 missing · $4.77bn","Reuters/AP","OFFICIAL","gunung"),
(3,"HORMUZ TANKER MINE CLAIM","IRGC claim; US denies;\noil at $84.72","Reuters","CLAIM","tanker"),
(4,"KIM TO CHINA BY TRAIN","Xi meeting reported;\narrival watched","Yonhap/Reuters","REPORTED","kereta"),
(5,"BITCOIN -14%, UNDER $2TN","NSA link in focus;\nmarket cap slips","Reuters/BBC","CONFIRMED","koin"),
(6,"KIM KEON-HEE: 5 YEARS","5-year term;\n9 years in total","Reuters/AP","CONFIRMED","pengadilan"),
(7,"CLIPPER FLYBY 20:14","Europa pass at\n3,200 km today","NASA/BBC","TODAY","wahana"),
(8,"EL NINO STRONGEST","Strongest since 1950,\nWMO warns","Reuters/UN","OFFICIAL","matahari"),
(9,"GAZA: 20,000 TENTS","4,902 families; 5 children;\n1.4m need shelter","OCHA/CARE","REPORTED","tenda"),
(10,"INDIA: 850 REPORTED","177-65 split;\n33 women","Hindu/ANI","CONFIRMED","kubah"),
(11,"DENMARK, FRENCH UMBRELLA","Paris extends nuclear\numbrella cover","Reuters/Elysee","OFFICIAL","payung"),
(12,"BRITAIN: RANSOM BAN","Ransomware payments\nbarred; 72h rule","Reuters/BBC","OFFICIAL","perisai"),
(13,"SYRIAN NAVY CHIEF DIES","Saudi accident;\nHouthi link reported","AP/Reuters","REPORTED","kapal")]
def scene(x,y,w,h,kind):
    sky={"mal":(210,225,240),"gunung":(190,215,230),"tanker":(170,210,225),"kereta":(215,230,210),"koin":(250,230,180),"pengadilan":(230,220,200),"wahana":(20,30,60),"matahari":(250,215,160),"tenda":(240,225,195),"kubah":(225,235,220),"payung":(200,220,235),"perisai":(215,225,240),"kapal":(175,210,230)}[kind]
    d.rectangle([x,y,x+w,y+h],fill=sky)
    cx,cy=x+w//2,y+h//2
    if kind=="mal":
        d.rectangle([x+14,y+22,x+34,y+h-8],fill=NAVY); d.rectangle([x+40,y+12,x+62,y+h-8],fill=TEAL); d.rectangle([x+66,y+30,x+w-10,y+h-8],fill=GREY)
        for i in range(3):
            for j in range(4): d.rectangle([x+18+i*24,y+28+j*14,x+24+i*24,y+34+j*14],fill=(255,230,150))
    elif kind=="gunung":
        d.polygon([(x+6,y+h-18),(cx-8,y+14),(cx+16,y+h-18)],fill=(90,110,130)); d.polygon([(cx-18,y+30),(cx-8,y+14),(cx+2,y+30)],fill=(255,255,255))
        for i in range(3): d.arc([x+8+i*26,y+h-26,x+36+i*26,y+h-6],180,360,fill=TEAL,width=4)
    elif kind=="tanker":
        d.rectangle([x+10,cy+8,x+w-10,cy+24],fill=RED); d.rectangle([x+22,cy-8,x+52,cy+8],fill=NAVY); d.rectangle([x+w-34,cy-16,x+w-22,cy+8],fill=GREY)
        d.ellipse([cx-8,cy+30,cx+8,cy+44],fill=INK)
    elif kind=="kereta":
        d.rounded_rectangle([x+10,cy-16,x+w-10,cy+14],8,fill=TEAL); d.rectangle([x+16,cy-10,x+w-16,cy+2],fill=(220,240,245))
        d.line([x+8,cy+26,x+w-8,cy+26],fill=INK,width=4)
        for i in range(5): d.line([x+16+i*20,cy+20,x+16+i*20,cy+32],fill=INK,width=3)
    elif kind=="koin":
        d.ellipse([cx-26,cy-26,cx+26,cy+26],fill=GOLD,outline=INK,width=3); d.text((cx-9,cy-16),"B",font=F(SAN,30),fill=INK)
        d.line([x+12,y+16,cx+20,cy+18],fill=RED,width=5); d.polygon([(cx+20,cy+18),(cx+6,cy+16),(cx+18,cy+4)],fill=RED)
    elif kind=="pengadilan":
        d.polygon([(x+10,y+26),(cx,y+8),(x+w-10,y+26)],fill=NAVY)
        for i in range(4): d.rectangle([x+16+i*22,y+30,x+24+i*22,y+h-14],fill=(255,255,255))
        d.rectangle([x+8,y+h-14,x+w-8,y+h-8],fill=NAVY)
    elif kind=="wahana":
        d.ellipse([x+8,cy+2,x+58,cy+42],fill=(200,220,235)); d.rectangle([cx-6,cy-14,cx+16,cy+10],fill=GOLD)
        d.rectangle([cx+16,cy-10,x+w-8,cy+2],fill=TEAL); d.line([cx+5,cy-14,cx+24,cy-30],fill=(255,255,255),width=3)
        for sx,sy in [(14,12),(70,10),(88,26)]: d.ellipse([x+sx,y+sy,x+sx+4,y+sy+4],fill=(255,255,255))
    elif kind=="matahari":
        d.ellipse([cx-22,cy-22,cx+22,cy+22],fill=(240,140,30))
        for a in range(8):
            import math; dx,dy=int(32*math.cos(a*0.785)),int(32*math.sin(a*0.785)); d.line([cx+dx,cy+dy,cx+int(dx*1.35),cy+int(dy*1.35)],fill=RED,width=4)
    elif kind=="tenda":
        for ox in (8,48):
            d.polygon([(x+ox,y+h-12),(x+ox+22,y+22),(x+ox+44,y+h-12)],fill=(235,235,230),outline=GREY)
            d.polygon([(x+ox+15,y+h-12),(x+ox+22,y+38),(x+ox+29,y+h-12)],fill=NAVY)
    elif kind=="kubah":
        d.pieslice([cx-30,cy-28,cx+30,cy+32],180,360,fill=TEAL); d.rectangle([cx-34,cy+2,cx+34,cy+28],fill=(245,240,225),outline=GREY)
        d.line([cx,cy-28,cx,cy-38],fill=GOLD,width=4)
    elif kind=="payung":
        d.pieslice([x+8,y+8,x+w-8,y+62],180,360,fill=NAVY); d.line([cx,y+30,cx,y+h-12],fill=INK,width=4); d.arc([cx-2,y+h-24,cx+16,y+h-6],0,180,fill=INK,width=4)
    elif kind=="perisai":
        d.polygon([(cx,y+8),(x+w-16,y+18),(x+w-16,cy+12),(cx,y+h-8),(x+16,cy+12),(x+16,y+18)],fill=NAVY,outline=GOLD)
        d.line([cx-14,cy,cx-4,cy+12],fill=(140,220,215),width=6); d.line([cx-4,cy+12,cx+16,cy-14],fill=(140,220,215),width=6)
    elif kind=="kapal":
        d.polygon([(x+10,cy+10),(x+w-10,cy+10),(x+w-24,cy+28),(x+24,cy+28)],fill=NAVY); d.rectangle([cx-16,cy-16,cx+14,cy+10],fill=GREY); d.line([cx,cy-16,cx,cy-30],fill=INK,width=3)
def card(x,y,w,h,c):
    n,head,body,src,badge,kind=c
    d.rounded_rectangle([x,y,x+w,y+h],8,fill=PAPER,outline=(190,180,155),width=2)
    scene(x+5,y+5,92,h-10,kind)
    d.ellipse([x+8,y+8,x+34,y+34],fill=RED); d.text((x+21,y+21),str(n),font=F(SAN,15),fill=(255,255,255),anchor="mm")
    tx=x+104
    hs=17
    while d.textlength(head,font=F(SAN,hs))>w-112 and hs>11: hs-=1
    d.text((tx,y+6),head,font=F(SAN,hs),fill=INK)
    d.multiline_text((tx,y+30),body,font=F(REG,13),fill=(45,45,45),spacing=3)
    bw=d.textlength(badge,font=F(SAN,11))+14
    d.rounded_rectangle([tx,y+h-24,tx+bw,y+h-6],6,fill=TEAL); d.text((tx+7,y+h-21),badge,font=F(SAN,11),fill=(255,255,255))
    d.text((tx+bw+8,y+h-21),src,font=F(SAN,12),fill=NAVY)
# WINGS: scrambled lead order for a distinct silhouette
by={c[0]:c for c in CARDS}
left=[2,5,1,9,12,4]; right=[8,3,11,6,13,10]
for i,n in enumerate(left): card(10,154+i*99,322,93,by[n])
for i,n in enumerate(right): card(692,154+i*99,322,93,by[n])
# CENTER MAP
mx,my,mw,mh=340,154,344,286
d.rounded_rectangle([mx,my,mx+mw,my+mh],10,fill=NAVY)
d.text((mx+14,my+8),"WHERE IT HAPPENED",font=F(SAN,17),fill=(140,220,215))
blobs=[(70,95,62,42),(95,175,34,55),(175,80,38,30),(185,150,42,58),(245,90,72,44),(262,165,40,34),(300,215,36,24)]
for gy in range(my+44,my+mh-10,11):
    for gx in range(mx+12,mx+mw-10,11):
        if any(((gx-(mx+bx))/rx)**2+((gy-(my+byy))/ry)**2<1 for bx,byy,rx,ry in blobs):
            d.ellipse([gx-3,gy-3,gx+3,gy+3],fill=(120,190,200))
pins={1:(196,72),2:(252,112),3:(228,104),4:(300,84),5:(58,88),6:(312,98),7:(318,52),8:(150,205),9:(208,104),10:(242,128),11:(182,58),12:(166,62),13:(216,92)}
for n,(px,py) in pins.items():
    d.ellipse([mx+px-11,my+py-11,mx+px+11,my+py+11],fill=RED,outline=(255,255,255),width=2)
    d.text((mx+px,my+py),str(n),font=F(SAN,12),fill=(255,255,255),anchor="mm")
d.text((mx+14,my+mh-26),"Pins = lead stories 1-13",font=F(REG,13),fill=CREAM)
card(340,448,344,93,by[7])
# WHY IT MATTERS x3
d.rounded_rectangle([340,549,684,640],8,fill=(255,243,214),outline=GOLD,width=2)
d.text((352,555),"WHY IT MATTERS",font=F(SAN,17),fill=RED)
for i,t in enumerate(["War + floods: Kyiv, Nepal lead toll.","Energy & money: Hormuz, $84.72, BTC -14%.","Climate & aid: El Nino, Gaza, 1.4m."]):
    d.text((352,580+i*20),str(i+1)+". "+t,font=F(REG,13),fill=INK)
# NUMBER STRIP + TIMELINE
d.rectangle([340,648,684,690],fill=INK)
d.text((512,669),"1,370 · $84.72 · -14% · 20,000",font=F(SAN,17),fill=(240,205,120),anchor="mm")
d.rounded_rectangle([340,698,684,748],8,fill=PAPER,outline=TEAL,width=2)
d.line([366,723,658,723],fill=TEAL,width=4)
for tx,lab,anc in [(386,"02:21 Mackay","la"),(638,"20:14 Clipper","ra")]:
    d.ellipse([tx-7,716,tx+7,730],fill=RED); d.text((tx,704),lab,font=F(SAN,13),fill=INK,anchor=anc)
# ALSO 14-41 (28 briefs, 3 columns)
ALSO=["14 Gangs crackdown - France24","15 Pope message - AP","16 Huang remarks - AP","17 Gaza force plan - Reuters","18 Vatican note - Reuters","19 Yamal update - Reuters","20 Nobel reaction - BBC","21 Sudan aid plea - UN","22 Japan move - SCMP","23 Eisenkot speaks - AP","24 Brent $95.53","25 Sri Lanka toll 355","26 Gukesh wins again","27 Fort Hood case - AP","28 Mackay 02:21 result","29 Haaland reaches 100","30 Doncic drops 45","31 Hyland 0.6 mark","32 Trump / Wu talks","33 Knight Riders win","34 Dow +322 points","35 Gold $3,662","36 Sensex -263","37 Safran order news","38 Hershey update","39 Tech Mahindra deal","40 APOE study note","41 Colorado snow falls"]
d.rectangle([0,756,1024,968],fill=(238,242,238)); d.rectangle([0,756,1024,784],fill=NAVY)
d.text((14,761),"ALSO TODAY 14-41",font=F(SAN,17),fill=CREAM)
d.text((1010,761),"28 more briefs",font=F(REG,13),fill=(140,220,215),anchor="ra")
for i,t in enumerate(ALSO):
    col,row=i//10,i%10
    if col==2: row=i-20
    d.text((16+col*340,790+row*17),t,font=F(REG,13),fill=INK)
# DATE CHECK two lines + footer
d.rectangle([0,968,1024,1024],fill=INK)
d.text((14,972),"DATE CHECK - not today: Mauritania 30 Nov · Copernicus · Spotify 2 Dec · Buffett",font=F(SAN,13),fill=(240,205,120))
d.text((14,992),"Caine · Kim arrival timing · FAO - checked against 3 Dec before inclusion",font=F(REG,13),fill=CREAM)
d.text((1010,992),"Sources on every card",font=F(SAN,13),fill=(140,220,215),anchor="ra")
img.save("entry.png",optimize=True)
print("saved")
