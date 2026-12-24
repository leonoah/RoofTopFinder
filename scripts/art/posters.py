"""Draws one original poster per party. Usage: python3 posters.py <website dir> [id ...]"""
import sys,json,math,random,zlib,os
import cairocffi as C, cv2, numpy as np
from landmarks import L
W,H=900,1125; LM=L()
PAL={ # sky top, sky mid, horizon, disc, accent, accent2
 'coral':('071a22','4a2a3c','ff6a45','ffd08a','ff4b33','ffc46b'),
 'petrol':('04141a','0a3a45','2f8f94','d9f3e4','9fe0e6','ff4b33'),
 'rose':('150c1e','5a1f45','ff5f7a','ffe0c2','ff8fa0','ffd36b'),
 'gold':('0b0f14','3a2a1c','d98a34','fff0c4','ffc46b','ff6a45'),
 'jungle':('03140f','0c4030','5fae5a','eaf7a8','b9f05a','ff5c43'),
 'violet':('0a0b22','2c2470','a04fc0','ffc7e6','c9a2ff','ff5c43'),
 'blue':('050d24','123a86','4aa0e8','f0fbff','8fd0ff','ffb347'),
 'dawn':('1b3a55','c0708a','ffc08a','fff4dc','fff0d0','ff4b33')}
def h(c): return tuple(int(c[i:i+2],16)/255 for i in(0,2,4))
def mix(a,b,t): return tuple(a[i]*(1-t)+b[i]*t for i in range(3))
class Art:
    def __init__(s,seed,pal):
        s.r=random.Random(seed); s.p=[h(c) for c in PAL[pal]]
        s.sb=C.ImageSurface(C.FORMAT_RGB24,W,H); s.c=C.Context(s.sb)
        s.sl=C.ImageSurface(C.FORMAT_RGB24,W,H); s.l=C.Context(s.sl); s.l.set_operator(C.OPERATOR_ADD)
        s.hz=s.r.randint(700,770)
    def poly(s,c,pts):
        c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path()
    def sky(s):
        g=C.LinearGradient(0,0,0,s.hz+40); 
        for o,i in((0,0),(.55,1),(1,2)): g.add_color_stop_rgb(o,*s.p[i])
        s.c.set_source(g); s.c.paint()
        for _ in range(110):
            x,y=s.r.random()*W,s.r.random()**1.6*480; s.c.set_source_rgba(1,1,1,s.r.random()*.6); s.c.arc(x,y,s.r.choice([.8,1.1,1.7]),0,7); s.c.fill()
    def disc(s,x,y,r,stripes=False):
        s.c.save()
        if stripes:
            for i in range(11):
                t=i/11; s.c.rectangle(x-r,y-r+2*r*t,2*r,2*r/11*(1-.62*t))
            s.c.clip()
        g=C.LinearGradient(0,y-r,0,y+r); g.add_color_stop_rgb(0,*s.p[3]); g.add_color_stop_rgb(1,*s.p[4]); s.c.set_source(g); s.c.arc(x,y,r,0,7); s.c.fill(); s.c.restore()
        s.l.set_source_rgb(*[v*.55 for v in s.p[4]]); s.l.arc(x,y,r,0,7); s.l.fill()
    def windows(s,x,y,w,hh,col,den=.33,sz=5):
        for i in range(int(w//(sz*2.2))):
            for j in range(int(hh//(sz*2.6))):
                if s.r.random()<den:
                    c=mix(s.p[5],s.p[3],s.r.random()); a=s.r.uniform(.35,1); X,Y=x+4+i*sz*2.2,y+6+j*sz*2.6
                    s.c.set_source_rgba(*c,a); s.c.rectangle(X,Y,sz,sz*1.25); s.c.fill()
                    if s.r.random()<.25: s.l.set_source_rgb(*[v*.5*a for v in c]); s.l.rectangle(X-1,Y-1,sz+2,sz*1.25+2); s.l.fill()
    def row(s,col,lo,hi,wl,wh,den):
        x=-20
        while x<W:
            w=s.r.randint(wl,wh); t=s.r.randint(lo,hi); y=s.hz-t
            s.c.set_source_rgb(*col); s.c.rectangle(x,y,w,t+400); s.c.fill()
            if s.r.random()<.35: s.c.rectangle(x+w*.45,y-t*.18,3,t*.2); s.c.fill()
            if s.r.random()<.3: s.c.rectangle(x+w*.2,y-14,w*.5,15); s.c.fill()
            if den: s.windows(x,y,w,t,col,den)
            x+=w+s.r.randint(-4,8)
    def skyline(s,city):
        s.row(mix(s.p[2],s.p[1],.55),110,250,40,90,0)
        if city in LM:
            w,shapes=LM[city]; top=max(y for sh in shapes for _,y in sh); sc=s.r.uniform(420,520)/top
            sc=min(sc,W*.62/w); ox=s.r.choice([.08,.2,.34])*W; col=mix(s.p[0],s.p[1],.45)
            s.c.set_fill_rule(C.FILL_RULE_EVEN_ODD); 
            for sh in shapes:
                pts=[(ox+x*sc,s.hz-y*sc+6) for x,y in sh]; s.poly(s.c,pts); s.c.set_source_rgb(*col); s.c.fill()
            # lit windows only inside real silhouette
            for sh in shapes:
                xs=[p[0] for p in sh]; ys=[p[1] for p in sh]
                if max(xs)-min(xs)<18 or max(ys)-min(ys)<30 or len(sh)>90: continue
                s.c.save(); s.poly(s.c,[(ox+x*sc,s.hz-y*sc+6) for x,y in sh]); s.c.clip()
                X=ox+min(xs)*sc;Y=s.hz-max(ys)*sc;s.windows(X,Y,(max(xs)-min(xs))*sc,(max(ys)-min(ys))*sc,col,.3); s.c.restore()
            tx,ty=max((q for sh in shapes for q in sh),key=lambda q:q[1]); bx,by=ox+tx*sc,s.hz-ty*sc
            s.l.set_source_rgb(1,.28,.18); s.l.arc(bx,by,9,0,7); s.l.fill(); s.c.set_source_rgb(1,.5,.4); s.c.arc(bx,by,4,0,7); s.c.fill()
        s.row(mix(s.p[0],s.p[1],.16),40,150,50,120,.3)
    def deck(s,water=False):
        y=s.hz+42; g=C.LinearGradient(0,y,0,H); d=mix(s.p[0],(0,0,0),.35)
        g.add_color_stop_rgb(0,*mix(s.p[1],s.p[2],.35)); g.add_color_stop_rgb(1,*d); s.c.set_source(g); s.c.rectangle(0,y,W,H-y); s.c.fill()
        if not water:
            s.c.set_line_width(1.5)
            for i in range(-14,15):
                s.c.set_source_rgba(0,0,0,.28); s.c.move_to(W/2+i*44,y); s.c.line_to(W/2+i*150,H); s.c.stroke()
            for k in range(8): yy=y+(H-y)*(k/8)**1.7; s.c.move_to(0,yy); s.c.line_to(W,yy); s.c.stroke()
        # glass balustrade
        s.c.set_source_rgba(*s.p[3],.10); s.c.rectangle(0,y-62,W,62); s.c.fill()
        s.c.set_source_rgba(*s.p[3],.75); s.c.rectangle(0,y-64,W,4); s.c.fill()
        for x in range(30,W,140): s.c.rectangle(x,y-62,3,62); s.c.fill()
    def pool(s):
        y=s.hz+78; A=[(120,y),(W-120,y),(W+130,H),(-130,H)]
        s.c.save(); s.poly(s.c,A); s.c.clip_preserve(); g=C.LinearGradient(0,y,0,H); g.add_color_stop_rgb(0,*mix(s.p[4],s.p[3],.25)); g.add_color_stop_rgb(1,*mix(s.p[1],s.p[4],.35)); s.c.set_source(g); s.c.fill()
        for i in range(90):
            t=s.r.random(); yy=y+(H-y)*t; w=(30+150*t)*s.r.random(); x=s.r.random()*W
            s.c.set_source_rgba(*s.r.choice([s.p[3],s.p[5],s.p[4],(1,1,1)]),.12+.4*s.r.random()); s.c.set_line_width(1.5+5*t); s.c.set_line_cap(1)
            s.c.move_to(x-w,yy); s.c.curve_to(x-w/2,yy-7*t-2,x+w/2,yy+7*t+2,x+w,yy); s.c.stroke()
        s.c.restore(); s.l.save(); s.poly(s.l,A); s.l.set_source_rgb(*[v*.22 for v in s.p[4]]); s.l.fill(); s.l.restore()
        for q in range(3):
            x,yy=230+q*220+s.r.randint(-50,50),s.r.randint(y+70,H-80); R=36+50*(yy-y)/(H-y); s.c.save(); s.c.translate(x,yy); s.c.scale(1,.42)
            s.c.set_line_width(R*.5); 
            for k in range(8): s.c.set_source_rgb(*(s.p[5] if k%2 else (1,.97,.92))); s.c.arc(0,0,R,k*math.pi/4,(k+1)*math.pi/4+.02); s.c.stroke()
            s.c.restore()
    def palm(s,x,base,ht,col):
        s.c.set_source_rgb(*col); s.c.set_line_cap(1); s.c.set_line_width(ht*.045); tx=x+ht*.12; s.c.move_to(x,base); s.c.curve_to(x-ht*.03,base-ht*.5,x+ht*.05,base-ht*.8,tx,base-ht); s.c.stroke()
        for a in range(-200,30,23):
            t=math.radians(a+s.r.randint(-6,6)); Ln=ht*s.r.uniform(.36,.5); ex,ey=tx+math.cos(t)*Ln,base-ht+math.sin(t)*Ln*.75+ht*.13; mx,my=tx+math.cos(t)*Ln*.6,base-ht+math.sin(t)*Ln*.8-ht*.06
            s.c.move_to(tx,base-ht); s.c.curve_to(mx,my-ht*.04,mx,my-ht*.02,ex,ey); s.c.curve_to(mx,my+ht*.06,mx*.6+tx*.4,my+ht*.05,tx,base-ht); s.c.fill()
    def lights(s,y=None,n=3):
        for k in range(n):
            y0,y1=s.r.randint(90,330),s.r.randint(90,330); sag=s.r.randint(60,140); s.c.set_source_rgba(0,0,0,.6); s.c.set_line_width(2); s.c.move_to(-10,y0); s.c.curve_to(W*.3,(y0+y1)/2+sag,W*.6,(y0+y1)/2+sag,W+10,y1); s.c.stroke()
            for i in range(1,17):
                t=i/17;q=1-t; x=q**3*-10+3*q*q*t*W*.3+3*q*t*t*W*.6+t**3*(W+10); m=(y0+y1)/2+sag; yy=q**3*y0+3*q*q*t*m+3*q*t*t*m+t**3*y1+9
                s.c.set_source_rgb(*mix(s.p[5],(1,1,1),.55)); s.c.arc(x,yy,6,0,7); s.c.fill(); s.l.set_source_rgb(*s.p[5]); s.l.arc(x,yy,11,0,7); s.l.fill()
    def beams(s,x,y,n=7,spread=130,a=.20):
        for i in range(n):
            t=math.radians(-90-spread/2+spread*(i+.5)/n+s.r.uniform(-5,5)); dw=.035+.03*s.r.random(); D=1200; col=s.r.choice([s.p[4],s.p[5],s.p[3]])
            for c,k in((s.c,a),(s.l,a*.5)):
                g=C.RadialGradient(x,y,10,x,y,900); g.add_color_stop_rgba(0,*col,k*1.8); g.add_color_stop_rgba(1,*col,0); c.set_source(g); s.poly(c,[(x,y),(x+D*math.cos(t-dw),y+D*math.sin(t-dw)),(x+D*math.cos(t+dw),y+D*math.sin(t+dw))]); c.fill()
    def firework(s,x,y,R,col):
        n=s.r.randint(26,40)
        for i in range(n):
            a=i/n*2*math.pi+s.r.uniform(-.05,.05); r=R*s.r.uniform(.8,1); 
            for c,w,al in((s.c,2.6,.95),(s.l,6,.8)):
                ex,ey=x+math.cos(a)*r,y+math.sin(a)*r+r*r/R*.18; g=C.LinearGradient(x,y,ex,ey); g.add_color_stop_rgba(.12,*col,0); g.add_color_stop_rgba(1,*mix(col,(1,1,1),.4),al); c.set_source(g); c.set_line_width(w); c.set_line_cap(1)
                c.move_to(x+math.cos(a)*r*.15,y+math.sin(a)*r*.15); c.curve_to(x+math.cos(a)*r*.5,y+math.sin(a)*r*.5,x+math.cos(a)*r*.85,y+math.sin(a)*r*.85,ex,ey); c.stroke()
            s.c.set_source_rgb(1,1,1); s.c.arc(ex,ey,2.8,0,7); s.c.fill()
    def person(s,x,base,k,col,rim,arms,glass=False):
        c=s.c
        for dx,dy,cc in((-2.5*k/60,-3.5*k/60,rim),(0,0,col)):
            c.save(); c.translate(x+dx,base+dy); c.scale(k/100,k/100); c.set_source_rgb(*cc)
            hs=s_h=arms[2]; c.arc(0,-196,19,0,7); c.fill()
            if hs==1: c.arc(0,-219,11,0,7); c.fill()
            elif hs==2: c.move_to(-21,-200); c.curve_to(-26,-240,26,-240,21,-200); c.curve_to(30,-150,20,-140,18,-150); c.line_to(-18,-150); c.curve_to(-20,-140,-30,-150,-21,-200); c.fill()
            c.rectangle(-7,-182,14,18); c.fill()
            c.move_to(-36,-150); c.curve_to(-34,-170,-14,-168,0,-168); c.curve_to(14,-168,34,-170,36,-150); c.line_to(30,-60); c.line_to(34,60); c.line_to(-34,60); c.line_to(-30,-60); c.close_path(); c.fill()
            c.set_line_width(14); c.set_line_cap(1); c.set_line_join(1)
            for side,a in((-1,arms[0]),(1,arms[1])):
                sx,sy=side*30,-153
                e,hd={0:((44,-112),(40,-70)),1:((50,-188),(34,-240)),2:((56,-180),(66,-232)),3:((54,-122),(70,-168))}[a]
                c.move_to(sx,sy); c.line_to(side*e[0],e[1]); c.line_to(side*hd[0],hd[1]); c.stroke()
                if glass and a in(2,3) and cc is col:
                    gx,gy=side*hd[0],hd[1]; c.set_source_rgb(*s.p[3]); c.move_to(gx-7,gy-40); c.line_to(gx+7,gy-40); c.line_to(gx+3,gy-14); c.line_to(gx-3,gy-14); c.fill(); c.set_source_rgb(*cc)
            c.restore()
    def crowd(s,n=8,front=True,glass=False):
        for row,(b,k,cnt) in enumerate([(H-40,92,n),(H+75,140,max(4,n-2))] if front else [(H+70,128,n)]):
            col=mix(s.p[0],(0,0,0),.25+.4*row); rim=mix(s.p[5],s.p[4],s.r.random())
            for i in range(cnt):
                x=(i+.5)*W/cnt+s.r.randint(-22,22); s.person(x,b+s.r.randint(-22,16),k*s.r.uniform(.92,1.08),col,rim,(s.r.choice([0,1,2,3,2]),s.r.choice([0,1,2,3,1]),s.r.choice([0,0,1,2])),glass)
    def booth(s,x=None):
        x=x or W/2; y=s.hz+150; col=mix(s.p[0],(0,0,0),.4)
        s.beams(x,y-60); s.person(x,y+10,118,col,s.p[4],(2,3,0))
        s.c.set_source_rgb(*col); s.c.rectangle(x-190,y-62,380,150); s.c.fill()
        for i in range(14):
            v=s.r.randint(2,9)
            for j in range(v): 
                cc=mix(s.p[4],s.p[5],j/9); s.c.set_source_rgb(*cc); s.c.rectangle(x-176+i*25.4,y+72-j*13,19,8); s.c.fill(); s.l.set_source_rgb(*[q*.6 for q in cc]); s.l.rectangle(x-176+i*25.4,y+72-j*13,19,8); s.l.fill()
        for dx in(-105,105): s.c.save(); s.c.translate(x+dx,y-66); s.c.scale(1,.25); s.c.set_source_rgb(*s.p[4]); s.c.arc(0,0,52,0,7); s.c.fill(); s.c.set_source_rgb(*col); s.c.arc(0,0,44,0,7); s.c.fill(); s.c.restore()
        for dx in(-285,285):
            s.c.set_source_rgb(*col); s.c.rectangle(x+dx-48,y-150,96,238); s.c.fill()
            for q,rr in((-95,26),(-20,38),(52,30)): s.c.set_source_rgb(*mix(col,s.p[4],.5)); s.c.set_line_width(5); s.c.arc(x+dx,y+q,rr,0,7); s.c.stroke(); s.c.arc(x+dx,y+q,rr*.35,0,7); s.c.fill()
    def ball(s,x,y,R):
        s.c.set_source_rgba(0,0,0,.7); s.c.rectangle(x-1.5,0,3,y-R); s.c.fill(); s.c.save(); s.c.arc(x,y,R,0,7); s.c.clip(); s.c.set_source_rgb(*mix(s.p[0],(0,0,0),.2)); s.c.paint(); n=16
        for j in range(n):
            a0,a1=math.pi*(j/n-.5),math.pi*((j+1)/n-.5); y0,y1=y+R*math.sin(a0),y+R*math.sin(a1); r=R*math.cos((a0+a1)/2)
            for i in range(n):
                b0,b1=math.pi*(i/n-.5),math.pi*((i+1)/n-.5); x0,x1=x+r*math.sin(b0),x+r*math.sin(b1); t=max(0,math.cos(a0+.7)*math.cos(b0+.6)); cc=mix(mix(s.p[1],s.p[4],t),s.r.choice([s.p[3],s.p[5],s.p[2]]),s.r.random()*.65)
                s.c.set_source_rgb(*cc); s.c.rectangle(x0+1,y0+1,max(1,x1-x0-2),max(1,y1-y0-2)); s.c.fill()
                if s.r.random()<.07: s.l.set_source_rgb(1,1,1); s.l.arc(x0,y0,7,0,7); s.l.fill()
        s.c.restore()
        for _ in range(70):
            a=s.r.random()*7; d=R*s.r.uniform(1.3,4.6); X,Y=x+math.cos(a)*d,y+math.sin(a)*d; z=4+d/60; s.c.save(); s.c.translate(X,Y); s.c.rotate(a); s.c.set_source_rgba(*s.r.choice([s.p[3],s.p[4],s.p[5]]),.55); s.c.rectangle(-z,-z*.6,2*z,1.2*z); s.c.fill(); s.c.restore()
    def tree(s):
        x,b=W*s.r.uniform(.42,.6),s.hz+170; col=mix(s.p[0],(0,0,0),.3); s.c.set_source_rgb(*col); s.c.set_line_cap(1)
        for i in range(9): s.c.set_line_width(16); s.c.move_to(x+(i-4)*9,b); s.c.curve_to(x+(i-4)*6,b-200,x+(i-4)*16,b-330,x+(i-4)*68,b-430-40*math.cos((i-4)/2)); s.c.stroke()
        for i in range(620):
            a=s.r.uniform(math.pi,2*math.pi); d=s.r.random()**.5; X,Y=x+math.cos(a)*d*400,b-400+math.sin(a)*d*230+s.r.uniform(0,95)*d; cc=mix(s.p[4],s.r.choice([s.p[5],s.p[3],s.p[2]]),s.r.random()*.8); ln=s.r.uniform(8,46)
            s.c.set_source_rgba(*cc,.9); s.c.set_line_width(4); s.c.move_to(X,Y); s.c.line_to(X,Y+ln); s.c.stroke()
            if i%3==0: s.l.set_source_rgb(*[v*.6 for v in cc]); s.l.set_line_width(6); s.l.move_to(X,Y); s.l.line_to(X,Y+ln); s.l.stroke()
    def leaves(s):
        for sx in(-1,1):
            for i in range(7):
                s.c.save(); s.c.translate(0 if sx<0 else W,s.r.randint(-20,760)); s.c.scale(-sx,1); s.c.rotate(s.r.uniform(-.7,.9)); Ln=s.r.randint(150,270); s.c.set_source_rgb(*mix(s.p[0],s.p[2],s.r.uniform(.02,.3))); s.c.move_to(-20,0); s.c.curve_to(Ln*.3,-Ln*.32,Ln*.8,-Ln*.2,Ln,0); s.c.curve_to(Ln*.8,Ln*.2,Ln*.3,Ln*.32,-20,0); s.c.fill(); s.c.set_source_rgba(*s.p[4],.35); s.c.set_line_width(2); s.c.move_to(0,0); s.c.line_to(Ln*.95,0); s.c.stroke(); s.c.restore()
    def bar(s):
        y=s.hz+130; col=mix(s.p[0],(0,0,0),.35)
        for x in(150,W/2,W-150):
            x+=s.r.randint(-24,24); s.c.set_source_rgb(*col); s.c.rectangle(x-3,y-230,6,300); s.c.fill()
            for k in range(6): s.c.set_source_rgb(*((s.p[4]) if k%2 else mix(s.p[3],s.p[5],.2))); s.c.move_to(x,y-262); s.c.line_to(x-135+k*45,y-176); s.c.line_to(x-90+k*45,y-176); s.c.fill()
            s.c.set_source_rgb(*col); s.c.save(); s.c.translate(x,y); s.c.scale(1,.24); s.c.arc(0,0,84,0,7); s.c.fill(); s.c.restore(); s.l.set_source_rgb(*s.p[5]); s.l.arc(x,y-16,12,0,7); s.l.fill(); s.c.set_source_rgb(*s.p[3]); s.c.arc(x,y-14,6,0,7); s.c.fill()
    def out(s,path):
        f=lambda q:np.frombuffer(q.get_data(),np.uint8).reshape(H,q.get_stride()//4,4)[:,:W,:3].copy()
        b,l=f(s.sb),f(s.sl); sm=cv2.resize(l,(W//4,H//4),interpolation=cv2.INTER_AREA)
        for sg,k in((3,.9),(12,.9)): b=cv2.addWeighted(b,1,cv2.resize(cv2.GaussianBlur(sm,(0,0),sg),(W,H)),k,0)
        n=np.empty((H,W),np.uint8); cv2.setRNGSeed(7); cv2.randn(n,128,6); n=cv2.merge([n]*3); b=cv2.subtract(cv2.add(b,cv2.subtract(n,(128,)*4)),cv2.subtract(cv2.merge([np.full((H,W),128,np.uint8)]*3),n))
        cv2.imwrite(path,cv2.resize(b,(720,900),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,72])
def draw(pid,city,scene,pal,path):
    a=Art(zlib.crc32(pid.encode()),pal); r=a.r; a.sky(); x=r.randint(230,670)
    if scene=='sunset': a.disc(x,r.randint(400,500),r.randint(210,270),True)
    elif scene in('terrace','pool','jungle','leaves'): a.disc(x,r.randint(200,330),r.randint(70,120))
    if scene=='fireworks':
        for i in range(r.randint(4,6)): a.firework(r.randint(90,810),r.randint(110,430),r.randint(110,230),r.choice(a.p[3:]))
    if scene=='laser': a.beams(W*.12,a.hz,6,110,.26); a.beams(W*.88,a.hz,6,110,.26)
    a.skyline(city); a.deck(scene=='pool'); dark=mix(a.p[0],(0,0,0),.4)
    if scene=='pool': a.pool(); a.palm(70,a.hz+150,430,dark); a.palm(W-110,a.hz+130,360,dark); a.lights(n=1)
    elif scene=='dj': a.booth(); a.crowd(8)
    elif scene=='laser': a.booth(W*.5); a.crowd(9)
    elif scene=='disco': a.ball(x,r.randint(230,300),r.randint(120,155)); a.crowd(8)
    elif scene=='jungle': a.tree(); a.crowd(8,glass=True)
    elif scene=='leaves': a.leaves(); a.lights(n=2); a.crowd(6,glass=True)
    elif scene=='terrace': a.lights(); a.bar(); a.crowd(6,front=False,glass=True)
    elif scene=='sunset': a.palm(90,a.hz+150,330,dark); a.crowd(7,glass=True)
    elif scene=='fireworks': a.lights(n=1); a.crowd(8,glass=True)
    a.out(path)
if __name__=='__main__':
    root=sys.argv[1]; only=set(sys.argv[2:]); ps=json.load(open(f'{root}/data/parties.json'))
    jobs=[(p['id'],p['city'],*p['art'].split('/')) for p in ps]
    jobs+=[(f'live-{i}','',s,c) for i,(s,c) in enumerate([('dj','coral'),('disco','violet'),('sunset','rose'),('laser','petrol'),('terrace','gold'),('jungle','jungle')])]
    for j in jobs:
        if not only or j[0] in only: draw(*j,f'{root}/public/art/{j[0]}.webp')
    # hero skyline paths
    d={}
    for k,(w,sh) in LM.items():
        d[k]={'w':w,'h':round(max(y for q in sh for _,y in q)),'d':' '.join('M'+'L'.join(f'{x:.1f} {-y:.1f}' for x,y in q)+'Z' for q in sh)}
        tx,ty=max((q for s in sh for q in s),key=lambda q:q[1]); d[k]['tip']=[round(tx,1),round(-ty,1)]
    json.dump(d,open(f'{root}/data/landmarks.json','w'))
