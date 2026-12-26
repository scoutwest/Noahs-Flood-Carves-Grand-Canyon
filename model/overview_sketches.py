"""The three sketches in the plain-language overview (images/overview_1, 2 and 4). Not to scale: python -m model.overview_sketches"""
W='<defs><pattern id="muddy" width="14" height="8" patternUnits="userSpaceOnUse"><rect width="14" height="8" fill="#d6cfaa"/><path d="M0 4 Q3.5 1 7 4 T14 4" fill="none" stroke="#5f5a3a" stroke-width="1.2"/><circle cx="3.5" cy="6.3" r=".8" fill="#6b4a22"/><circle cx="10.5" cy="1.6" r=".8" fill="#6b4a22"/></pattern><pattern id="water" width="14" height="8" patternUnits="userSpaceOnUse"><rect width="14" height="8" fill="#b9def2"/><path d="M0 4 Q3.5 1 7 4 T14 4" fill="none" stroke="#1f5f8b" stroke-width="1.3"/></pattern><pattern id="sand" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#e8d3a2"/><circle cx="2.5" cy="3" r="1" fill="#8a6a34"/><circle cx="7.5" cy="7.5" r="1" fill="#8a6a34"/></pattern></defs>'
def t(x,y,s,z=14,b=0,a="middle",h=0): return f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{z}" text-anchor="{a}" fill="#222"'+(' font-weight="bold"' if b else '')+(' stroke="#fff" stroke-width="4" stroke-linejoin="round" paint-order="stroke"' if h else '')+f'>{s}</text>'
def svg(f,w,h,title,b): open("images/"+f,"w",encoding="utf-8",newline="\n").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">\n<title>{title}</title>{W}\n<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>\n'+"\n".join(b)+"\n</svg>\n")
R='fill="#c79a63" stroke="#4a3318" stroke-width="1.5"'; WC='fill="url(#water)" stroke="#1f5f8b" stroke-width="0.9"'; WA=WC.replace("#water","#muddy").replace("#1f5f8b","#4d4a2c")      # clear and muddy water
P=lambda d,s: f'<path d="{d}" {s}/>'
# --- five panels
b=[]
for i,(top,bot) in enumerate((("Flood ending","Water drains away"),("Gaps plugged","Muddy reservoir"),("The cut begins","Waterfall backs up"),("Farther east","Lakes burst in turn"),("After about 3 years","Canyon cut, plugs gone"))):
    x=8+158*i; p=lambda *q: "M"+" L".join(f"{x+u} {v}" for u,v in q)+" Z"
    b+=[t(x+76,18,top,15,1),f'<rect x="{x}" y="28" width="152" height="104" fill="#eef6fb"/>']
    if i==0: b.append(P(p((0,40),(152,46),(152,132),(0,132)),WC))
    elif i<4: b.append(P(p((8,52),(56,52),(56,110),(8,110)),WA))
    fall={0:134,1:134,2:112,3:82}.get(i)
    if i<4:
        g=[(0,132),(0,78),(10,78),(18,104),(40,104),(54,58),(fall,64+(fall-54)*.05),(fall+4,108),(136,116),(152,118),(152,132)] if fall<134 else [(0,132),(0,78),(10,78),(18,104),(40,104),(54,58),(134,68),(138,118),(152,118),(152,132)]
        b.append(P(p(*g),R))
        if i: b.append(P(p((0,78),(0,50),(3,46),(8,46),(14,84),(10,78)),'fill="#7a3b10" stroke="#3a1c08"'))
        if i:
            for k in range(4):
                u=60+k*18
                if u+14<fall: yy=59+(u-54)*.06; b.append(P(p((u,yy-5),(u+12,yy-5),(u+12,yy+2),(u,yy+1)),WA)+P(p((u+12,yy+3),(u+13,yy-7),(u+16,yy+3)),'fill="#7a3b10"'))
        if i in (2,3): b.append(P(p((fall-8,60),(fall+3,61),(fall+7,107),(137,113),(152,115),(152,118),(136,116),(fall+4,108),(fall,66),(fall-8,65)),WA))
    else:
        b.append(P(p((0,132),(0,78),(10,78),(18,104),(40,105),(130,117),(152,119),(152,132)),R)); b.append(P(p((18,102),(40,102),(130,114),(152,116),(152,119),(130,117),(40,105),(18,104)),WC))
        b+=[P(f"M{x+u} 78 q{w/2} {-2*h} {w} 0 Z",'fill="#7a3b10" stroke="#3a1c08"') for u,w,h in ((0,4,5),(5.5,4,3))]   # only low scattered hills are left of the plug (8.18)
    b.append(t(x+76,150,bot,13 if i==4 else 14))
svg("overview_1_at_a_glance.svg",800,160,"Five side views: the Flood drains, the gaps are plugged, a waterfall backs up as lakes burst one by one, and the reservoir drains through the new canyon while the plugs wash away",b)
# --- waterfall and chain
b=[t(400,22,"The waterfall works its way backward, and the lakes burst one by one",16,1),'<rect x="10" y="34" width="780" height="246" fill="#eef6fb"/>',P("M20 74 L204 74 L204 214 L20 214 Z",WA)]
b.append(P("M10 280 L10 120 L34 120 L66 210 L150 210 L192 84 L470 104 L474 128 L520 156 L523 168 L590 196 L593 208 L680 228 L683 237 L790 248 L790 280 Z",R))
b.append(P("M10 120 L10 72 L18 62 L32 62 L50 164 L34 120 Z",'fill="#7a3b10" stroke="#3a1c08"'))
g=lambda x: 84+(x-192)*20/278
for x in (214,264,314,364,414): b.append(P(f"M{x} {g(x)-13} L{x+38} {g(x)-13} L{x+38} {g(x+38)} L{x} {g(x)} Z",WA)+P(f"M{x+35} {g(x+35)+1} L{x+39} {g(x)-18} L{x+43} {g(x)-18} L{x+48} {g(x+48)+1} Z",'fill="#7a3b10" stroke="#3a1c08"'))
b.append(P("M452 98 L476 100 L480 124 L525 151 L529 164 L595 191 L599 203 L685 223 L689 232 L790 242 L790 249 L683 238 L680 229 L593 209 L590 197 L523 169 L520 157 L474 129 L470 105 L452 104 Z",WA))
b.append('<path d="M470 104 L700 114 L712 236" fill="none" stroke="#7a5a30" stroke-width="2" stroke-dasharray="7 5"/>')
b+=[t(114,134,"Big reservoir",15,1,h=1),t(114,153,"of muddy water",14,h=1),t(60,54,"Plugged gap",13),t(335,58,"Chain of lakes, each behind its own dam"),t(490,126,"Waterfall",15,1,"start"),t(538,148,"Rapids with small falls",15,1,"start"),t(538,166,"Mud helps carry the boulders",14,0,"start",1),t(400,192,"Moves this way"),t(600,92,"Already cut away"),t(330,246,"Rock not yet cut"),t(753,226,"To the sea"),P("M448 152 L380 152 L380 144 L358 158 L380 172 L380 164 L448 164 Z",'fill="#ffffff"')]
svg("overview_2_waterfall_backs_up.svg",800,290,"A waterfall cuts backward from the western cliffs toward a chain of lakes and a big reservoir, leaving a canyon behind it",b)
# --- the plug
b=[t(400,22,"Inside a plugged gap, made by logs, mud and brush, not man-made",17,1),'<rect x="10" y="34" width="780" height="256" fill="#eef6fb"/>',P("M10 78 L330 78 L330 250 L10 250 Z",WA),P("M150 250 L372 60 L412 60 L640 250 Z",'fill="url(#sand)" stroke="#4a3318" stroke-width="1.5"'),P("M124 250 L362 54 L384 54 L158 250 Z",'fill="#7a5a3a" stroke="#3a2510" stroke-width="1.5"'),'<rect x="10" y="250" width="780" height="40" fill="#c79a63" stroke="#4a3318" stroke-width="1.5"/>']
for x,y,l in ((250,232,330),(270,206,270),(300,180,205),(330,154,145),(355,128,90),(375,102,58)): b.append(f'<line x1="{x}" y1="{y}" x2="{x+l}" y2="{y}" stroke="#5a3a1c" stroke-width="7" stroke-linecap="round"/>')
for x,y in ((290,250),(350,250),(410,250),(470,250),(530,250),(350,180),(410,180),(460,180),(395,128)): b.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y-54}" stroke="#2f4d22" stroke-width="6" stroke-linecap="round"/><ellipse cx="{x}" cy="{y-3}" rx="9" ry="6" fill="#999" stroke="#333"/>')
b+=[t(85,166,"Reservoir",15,1,h=1),t(85,185,"of muddy water",14,h=1),t(205,120,"Brush and mud",14,1,h=1),t(205,138,"seal the face",14,h=1),t(560,92,"Mostly sand",14,1,"start"),t(560,110,"holds the water back",14,0,"start"),t(620,150,"Logs lying across",14,1,"start"),t(620,168,"tie it together",14,0,"start"),t(660,208,"Upright trees, with",14,1,"start"),t(660,226,"rock in their roots",14,0,"start"),t(400,276,"Solid rock")]
b+=[f'<line x1="{a}" y1="{c}" x2="{d}" y2="{e}" stroke="#222" stroke-width="1.2"/>' for a,c,d,e in ((555,98,470,122),(615,155,500,180),(655,213,533,215))]
svg("overview_4_plug.svg",800,300,"Side view of a plugged gap holding back muddy water: mostly sand, tied with logs and upright trees, sealed on the water side with brush and mud",b)
