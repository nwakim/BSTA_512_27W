# Regenerates the wheel SVG in lessons/_rap_lifecycle.qmd: python3 lessons/_rap_lifecycle_wheel.py, then paste the output into the html block.
# Generates the lifecycle wheel SVG used in lessons/_rap_lifecycle.qmd
import math,sys
STAGES=[["Motivation &","design"],["Collection &","sourcing"],["Cleaning &","preparation"],["Exploration &","visualization"],["Modeling"],["Dissemination"],["Monitoring &","feedback"]]
C={"sel":"#FF8021","fit":"#34AC8B","eval":"#A7EA52","use":"#4FADF3"}
NUM={"sel":"1","fit":"2","eval":"3","use":"4"}
MAP={"sel":[0,3,4],"fit":[4],"eval":[2,3,4],"use":[4,5]}
cx=cy=470; R=280
def pol(r,deg):
    a=math.radians(deg-90); return cx+r*math.cos(a), cy+r*math.sin(a)
n=7; step=360/n
o=[]
o.append('<svg class="dsl-wheel" viewBox="0 0 940 940" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Data science lifecycle with the four steps of the regression analysis process marked around it">')
o.append('<defs><marker id="dsl-ah" markerWidth="6" markerHeight="6" refX="3" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#fff"/></marker></defs>')
o.append(f'<circle cx="{cx}" cy="{cy}" r="{R+30}" fill="#54A4DB"/>')
o.append(f'<circle cx="{cx}" cy="{cy}" r="{R-115}" fill="#ffffff" opacity="0.16"/>')
o.append(f'<text x="{cx}" y="{cy-8}" text-anchor="middle" font-size="34" font-weight="700" fill="#fff">Data science</text>')
o.append(f'<text x="{cx}" y="{cy+30}" text-anchor="middle" font-size="34" font-weight="700" fill="#fff">lifecycle</text>')
# inner iterative loop: Cleaning -> Exploration -> Modeling, and back
G="#FFCB37"
a_start,a_end=2*step-step*0.48, 4*step+step*0.48
r_in,r_out=R-98,R+2
def sector(r1,r2,a1,a2):
    p1=pol(r2,a1);p2=pol(r2,a2);p3=pol(r1,a2);p4=pol(r1,a1)
    return (f'M{p1[0]:.1f},{p1[1]:.1f} A{r2},{r2} 0 0 1 {p2[0]:.1f},{p2[1]:.1f} '
            f'L{p3[0]:.1f},{p3[1]:.1f} A{r1},{r1} 0 0 0 {p4[0]:.1f},{p4[1]:.1f} Z')
o.append(f'<path d="{sector(r_in,r_out,a_start,a_end)}" fill="#ffffff" fill-opacity="0.22" stroke="{G}" stroke-width="7" stroke-linejoin="round"/>')
GOLDM=(f'<marker id="dsl-ah-gold" markerWidth="4" markerHeight="4" refX="1.5" refY="2" orient="auto"><path d="M0,0 L4,2 L0,4 Z" fill="{G}"/></marker>')
o[1]=o[1].replace("</defs>",GOLDM+"</defs>")
rr=R-122
p1=pol(rr,4*step+step*0.1); p2=pol(rr,2*step-step*0.1)
o.append(f'<path d="M{p1[0]:.1f},{p1[1]:.1f} A{rr},{rr} 0 0 0 {p2[0]:.1f},{p2[1]:.1f}" stroke="{G}" stroke-width="9" fill="none" marker-end="url(#dsl-ah-gold)"/>')
lx,ly=pol(rr-52,3*step)
o.append(f'<rect x="{lx-62:.1f}" y="{ly-20:.1f}" width="124" height="40" rx="20" fill="{G}"/>')
o.append(f'<text x="{lx:.1f}" y="{ly+8:.1f}" text-anchor="middle" font-size="23" font-weight="800" fill="#07476F">iterate</text>')
for j,lines in enumerate(STAGES):
    ang=j*step; x,y=pol(R-40,ang)
    a1,a2=ang+step*0.3,ang+step*0.7; p1=pol(R+12,a1); p2=pol(R+12,a2)
    o.append(f'<path d="M{p1[0]:.1f},{p1[1]:.1f} A{R+12},{R+12} 0 0 1 {p2[0]:.1f},{p2[1]:.1f}" stroke="#fff" stroke-width="5" fill="none" marker-end="url(#dsl-ah)"/>')
    o.append(f'<rect x="{x-92:.1f}" y="{y-36:.1f}" width="184" height="72" rx="14" fill="#07476F"/>')
    if len(lines)==1:
        o.append(f'<text x="{x:.1f}" y="{y+8:.1f}" text-anchor="middle" font-size="23" font-weight="700" fill="#fff">{lines[0]}</text>')
    else:
        for li,w in enumerate(lines):
            o.append(f'<text x="{x:.1f}" y="{y-6+li*27:.1f}" text-anchor="middle" font-size="23" font-weight="700" fill="#fff">{w.replace("&","&amp;")}</text>')
tracks={"sel":R+58,"fit":R+90,"eval":R+122,"use":R+154}
for k,r in tracks.items():
    for j in MAP[k]:
        a1=j*step-step*0.40; a2=j*step+step*0.40
        p1=pol(r,a1);p2=pol(r,a2)
        o.append(f'<path d="M{p1[0]:.1f},{p1[1]:.1f} A{r},{r} 0 0 1 {p2[0]:.1f},{p2[1]:.1f}" stroke="{C[k]}" stroke-width="26" stroke-linecap="round" fill="none"/>')
        m=pol(r,j*step)
        o.append(f'<circle cx="{m[0]:.1f}" cy="{m[1]:.1f}" r="15" fill="#fff" stroke="{C[k]}" stroke-width="4"/>')
        o.append(f'<text x="{m[0]:.1f}" y="{m[1]+7:.1f}" text-anchor="middle" font-size="20" font-weight="800" fill="#333">{NUM[k]}</text>')
o.append('</svg>')
sys.stdout.write("\n".join(o))
