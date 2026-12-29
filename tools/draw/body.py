"""Line-drawn 3D mannequin: poses a skeleton, projects it, inks it. x = forward, y = subject's left, z = up, in cm."""
import math, numpy as np
from PIL import Image, ImageDraw
V=lambda *a:np.array(a,float)
unit=lambda v:v/(np.linalg.norm(v) or 1)
lerp=lambda a,b,t:a+(b-a)*t
def rot(v,k,deg):  # turn v about axis k
    a=math.radians(deg);k=unit(k);return v*math.cos(a)+np.cross(k,v)*math.sin(a)+k*np.dot(k,v)*(1-math.cos(a))
def frame(pitch,side=0,twist=0,yaw=0):  # forward, left, up of a body part; pitch>0 leans forward
    f,l,u=V(1,0,0),V(0,1,0),V(0,0,1)
    def turn(k,d):
        nonlocal f,l,u;f,l,u=rot(f,k,d),rot(l,k,d),rot(u,k,d)
    turn(V(0,0,1),yaw);turn(l.copy(),pitch);turn(f.copy(),side);turn(u.copy(),twist);return f,l,u
def ik(a,t,l1,l2,pole):
    d=t-a;n=np.linalg.norm(d);n=min(max(n,abs(l1-l2)+1),l1+l2-.3);d=unit(d);t=a+d*n
    c=(l1*l1+n*n-l2*l2)/(2*n);h=math.sqrt(max(0,l1*l1-c*c));p=pole-d*np.dot(pole,d)
    if np.linalg.norm(p)<1e-3:p=np.cross(d,V(0,1,.01))
    return a+d*c+unit(p)*h,t
NAMED={}  # hand positions by name, filled in by props.py
class Pose:
    """at = pelvis; hp/cp = pelvis/chest pitch. hands and feet: per side (left, right), or one value mirrored.
    ('c',f,l,u) chest frame from the shoulder midpoint; ('w',x,y,z) world; ('s',x,y,z) world offset from the shoulder;
    feet also ('a',flex,knee,abduct) joint angles. Mirrored values give the outward distance as y or l."""
    def __init__(s,at,hp=0,cp=None,hands=('s',0,4,-60),feet=('w',0,12,8),side=0,twist=0,yaw=0,ep=None,kp=None,head=None,toe=None,hside=0,look=0):
        cp=hp if cp is None else cp;P=s.P=V(*at)
        s.pf=pf,pl,pu=frame(hp,hside,0,yaw);s.cf=cf,cl,cu=frame(cp,side,twist,yaw)
        s.W=P+pu*15; s.C=s.W+cu*20; s.N=s.C+cu*14; hd=cp*.75 if head is None else head
        s.hf=hf,hl,hu=frame(hd,side*.6,twist+look,yaw); s.H=s.N+unit(cu+hu)*8+hu*10+hf*1.5
        two=lambda v:v if isinstance(v,list) else [v,v]
        s.arm=[];s.leg=[]
        yf,yl,_=frame(0,0,0,yaw)
        for i,g in enumerate((1,-1)):
            S=s.N-cu*4+cl*g*20;h=two(hands)[i];k,a,b,c=NAMED.get(h) if isinstance(h,str) else h
            T={'c':lambda:s.N-cu*4+cf*a+cl*g*b+cu*c,'w':lambda:V(a,g*b,c),'s':lambda:S+yf*a+yl*g*b+V(0,0,c)}[k]()
            e=two(ep)[i] if ep else ('c',-.6,.5,-.8)
            pole=cf*e[1]+cl*g*e[2]+cu*e[3] if e[0]=='c' else V(e[1],g*e[2],e[3])
            E,T=ik(S,T,30,28,pole);s.arm.append((S,E,T))
            J=P+pl*g*9.5-pu*2;k,a,b,c=two(feet)[i];tt=two(toe)[i] if toe else None
            if k=='a':
                th=rot(rot(-pu,pl,-a),pf,g*c);K=J+th*43;sh=rot(th,pl,b);A=K+sh*41;ft=rot(sh,pl,tt if isinstance(tt,(int,float)) and tt else -85)
            else:
                A={'w':lambda:V(a,g*b,c),'p':lambda:J+pf*a+pl*g*b+pu*c}[k]()
                e=two(kp)[i] if kp else (1,.25,.15);K,A=ik(J,A,43,41,yf*e[0]+yl*g*e[1]+V(0,0,e[2]))
                ft=V(*tt) if tt is not None else unit(yf+yl*g*.25)
            s.leg.append((J,K,A,A+unit(ft)*17+unit(A-K)*2))
    @property
    def L(s):return s.arm[0][2]
    @property
    def R(s):return s.arm[1][2]
    @property
    def M(s):return (s.L+s.R)/2
S=3; PX=360*S
class Ink:
    """Collects parts, sorts them back to front, draws white shapes with a black outline."""
    def __init__(s,yaw=35,pitch=12):
        a,b=math.radians(yaw),math.radians(pitch)
        s.d=V(math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b));s.r=V(-math.sin(a),math.cos(a),0);s.u=np.cross(s.d,s.r);s.parts=[]
    def p(s,v):return (float(np.dot(v,s.r)),-float(np.dot(v,s.u)))
    def z(s,v):return float(np.dot(v,s.d))
    # a part = (depth, [('c',x,y,r,inked)|('h',points,inked)], [(polyline,width)])
    def add(s,depth,shapes,lines=()):s.parts.append((depth,shapes,list(lines)))
    def limb(s,a,b,rs,skip=0,end=1,bias=0,lines=(),under=None):
        n=26;sh=[]
        for i in range(n+1):
            t=i/n;x=t*(len(rs)-1);j=min(int(x),len(rs)-2);w=x-j;w=w*w*(3-2*w);c=s.p(lerp(a,b,t));sh.append(('c',*c,rs[j]+(rs[j+1]-rs[j])*w,skip<=t<=end))
        s.add(s.z((a+b)/2)+bias,sh,lines)
        if under is not None:s.add(min(under,s.z((a+b)/2)+bias)-.5,[c[:4]+(True,) for c in sh[:int(n*skip)+2]])
    def hull(s,pts):
        q=sorted(set((round(x,3),round(y,3)) for x,y in map(s.p,pts)));
        def half(q):
            o=[]
            for p in q:
                while len(o)>1 and (o[-1][0]-o[-2][0])*(p[1]-o[-2][1])-(o[-1][1]-o[-2][1])*(p[0]-o[-2][0])<=0:o.pop()
                o.append(p)
            return o[:-1]
        return half(q)+half(q[::-1])
    def solid(s,pts,bias=0,lines=()):s.add(s.z(sum(pts)/len(pts))+bias,[('h',s.hull(pts),True)],lines)
    def box(s,c,f,l,u,a,b,h,bias=0):  # centre, axes, half sizes
        k=[c+f*a*i+l*b*j+u*h*m for i in(1,-1) for j in(1,-1) for m in(1,-1)];ln=[]
        for ax,x,y,ha,hx,hy in((f,l,u,a,b,h),(l,f,u,b,a,h),(u,f,l,h,a,b)):
            g=1 if np.dot(ax,s.d)>0 else -1
            q=[c+ax*ha*g+x*hx*i+y*hy*j for i,j in((1,1),(1,-1),(-1,-1),(-1,1),(1,1))];ln.append(([s.p(v) for v in q],.7))
        s.solid(k,bias,ln)
    def rod(s,a,b,r=1.1,bias=0):
        n=max(1,int(np.linalg.norm(b-a)/18))  # in short pieces so a bar can pass both behind and in front
        for i in range(n):
            A,B=lerp(a,b,i/n),lerp(a,b,(i+1)/n);pa,pb=s.p(A),s.p(B);dx,dy=pb[0]-pa[0],pb[1]-pa[1];q=math.hypot(dx,dy) or 1;nx,ny=-dy/q*r,dx/q*r
            s.add(s.z((A+B)/2)+bias,[('h',[(pa[0]+nx,pa[1]+ny),(pb[0]+nx,pb[1]+ny),(pb[0]-nx,pb[1]-ny),(pa[0]-nx,pa[1]-ny)],False)],[([(pa[0]+nx,pa[1]+ny),(pb[0]+nx,pb[1]+ny)],.8),([(pa[0]-nx,pa[1]-ny),(pb[0]-nx,pb[1]-ny)],.8)])
    def line(s,pts,w=.9,bias=0):
        for a,b in zip(pts,pts[1:]):
            n=max(1,int(np.linalg.norm(b-a)/15))
            for i in range(n):A,B=lerp(a,b,i/n),lerp(a,b,(i+1)/n);s.add(s.z((A+B)/2)+bias,[],[([s.p(A),s.p(B)],w)])
    def disc(s,c,ax,r,t=2,bias=0,hole=1.8):
        ax=unit(ax);x=unit(np.cross(ax,V(.13,.2,1)));y=np.cross(ax,x);ring=lambda o,r:[c+ax*o+(x*math.cos(k*math.pi/16)+y*math.sin(k*math.pi/16))*r for k in range(33)]
        g=t if np.dot(ax,s.d)>0 else -t;ln=[([s.p(v) for v in ring(g,r)],.8)]
        if hole:ln.append(([s.p(v) for v in ring(g,hole)],.7))
        s.solid(ring(t,r)+ring(-t,r),bias,ln)
    def ball(s,c,r,bias=0,marks=True):
        x,y=s.p(c);a=lambda r,t0,t1,k=1:[(x+math.cos(t0+(t1-t0)*i/14)*r*k,y+math.sin(t0+(t1-t0)*i/14)*r) for i in range(15)]
        s.add(s.z(c)+bias,[('c',x,y,r,True)],[(a(r*.75,.3,1.5),.6),(a(r*.5,.4,1.3),.5)] if marks else [])
    def image(s,fit):
        x0,y0,k=fit;im=Image.new('L',(PX,PX),255);d=ImageDraw.Draw(im);T=lambda p:((p[0]-x0)*k+PX/2,(p[1]-y0)*k+PX/2);w=2.2*S*max(.9,min(1.2,k/5.2))
        def ink(q,o):
            q=[T(p) for p in q];n=len(q)-1
            for i,(a,b) in enumerate(zip(q,q[1:])):
                e=w*o*.88*(1 if n<4 else .55+.45*math.sin(math.pi*(i+.5)/n)+.1);d.line([a,b],fill=0,width=max(1,round(e)))
                for p in(a,b):d.ellipse([p[0]-e/2,p[1]-e/2,p[0]+e/2,p[1]+e/2],fill=0)
        for _,sh,ln in sorted(s.parts,key=lambda p:p[0]):
            for g in(w,0):
                for h in sh:
                    if g and not h[-1]:continue
                    if h[0]=='c':x,y=T(h[1:3]);r=h[3]*k+g;d.ellipse([x-r,y-r,x+r,y+r],fill=0 if g else 255)
                    else:
                        q=[T(p) for p in h[1]]
                        if len(q)<3:continue
                        d.polygon(q,fill=0 if g else 255)
                        if g:d.line(q+q[:2],fill=0,width=round(2*g),joint='curve')
            for q,o in ln:ink(q,o)
        return im.resize((360,360),Image.LANCZOS)
    def bounds(s):
        X=[];Y=[]
        for _,sh,ln in s.parts:
            for h in sh:
                if h[0]=='c':X+=[h[1]-h[3],h[1]+h[3]];Y+=[h[2]-h[3],h[2]+h[3]]
                else:X+=[p[0] for p in h[1]];Y+=[p[1] for p in h[1]]
            for q,_ in ln:X+=[p[0] for p in q];Y+=[p[1] for p in q]
        return min(X),min(Y),max(X),max(Y)
def body(k,o):
    """Ink one posed figure."""
    f,l,u=o.cf;pf,pl,pu=o.pf;d=k.d
    def mark(a,b,n,*seg):  # muscle lines along a limb: (t0,t1,offset0,offset1) in screen space
        pa,pb=k.p(a),k.p(b);dx,dy=pb[0]-pa[0],pb[1]-pa[1];q=math.hypot(dx,dy)
        if q<16:return[]
        nx,ny=-dy/q,dx/q;out=[]
        for t0,t1,o0,o1 in seg:
            m=(o0+o1)/2+(.8 if o0+o1>0 else -.8);pts=[]
            for i in range(9):
                t=i/8;w=(1-t)**2*o0+2*t*(1-t)*m+t*t*o1;z=t0+(t1-t0)*t;pts.append((pa[0]+dx*z+nx*w*n,pa[1]+dy*z+ny*w*n))
            out.append((pts,.6))
        return out
    # torso: rings from hips to shoulders
    R=[(o.P-pu*5,pl,pf,14.5,10),(o.P+pu*3,pl,pf,15,10),(o.P+pu*11,pl,pf,13,8.8),(o.W+u*3,l,f,13,8.8),(o.W+u*12,l,f,17,10.5),(o.C+u*3,l,f,19.5,11.5),(o.C+u*9,l,f,18.5,9.5),(o.N-u*.5,l,f,10.5,6.5)]
    ring=lambda r:[r[0]+r[1]*r[3]*math.cos(a*math.pi/12)+r[2]*r[4]*math.sin(a*math.pi/12) for a in range(24)]
    sh=[('h',k.hull(ring(a)+ring(b)),a is not R[0]) for a,b in zip(R,R[1:])];ln=[]
    def on(c,l,f,w,dp,a,h,U):  # a point on the torso surface, a = angle from straight ahead
        a=math.radians(a);return c+U*h+l*w*math.sin(a)+f*dp*math.cos(a),l*math.sin(a)+f*math.cos(a)
    def curve(q,w=.7):
        run=[]
        for v,n in q+[(None,None)]:
            if v is not None and np.dot(n,d)>.12:run.append(k.p(v))
            else:
                if len(run)>2:ln.append((run,w))
                run=[]
    T=np.linspace(0,1,10)
    for g in(1,-1):
        curve([on(o.C,l,f,17.5,11.3,g*(8+60*t),-3-5*math.sin(math.pi*t*.8)+6*t*t,u) for t in T],.9)     # chest
        curve([on(o.C,l,f,12,10,g*(12+50*t),10.5+1.5*t,u) for t in T],.6)                                   # collarbone
        curve([on(o.W,l,f,14,9.4,g*(38+4*t),9-15*t,u) for t in T],.6)                                       # side of the abs
        for h in(8,2.5,-3):curve([on(o.W,l,f,14,9.6,g*(5+22*t),h-1.2*math.sin(math.pi*t),u) for t in T],.6)  # abs
        for h in(5,1):curve([on(o.W,l,f,15.3,10,g*(58+20*t),h+5*t,u) for t in T],.55)                       # ribs
        curve([on(o.C,l,f,17,10.8,g*(172-52*t),2-9*math.sin(math.pi*t*.9),u) for t in T],.8)                # shoulder blades
        curve([on(o.W,l,f,14.5,9.6,g*(168-6*t),-6+12*t,u) for t in T],.6)
    curve([on(o.W,l,f,14,9.6,0,10-20*t,u) for t in T],.6);curve([on(o.C,l,f,16,10.6,180,11-32*t,u) for t in np.linspace(0,1,18)],.7)
    curve([on(o.P,pl,pf,14.6,9.8,a,7,pu) for a in range(-180,181,9)],.8);curve([on(o.P,pl,pf,14.4,9.6,a,9.5,pu) for a in range(-180,181,9)],.8)
    curve([on(o.P,pl,pf,15,10.3,180,5-9*t,pu) for t in T],.6)
    TZ=k.z((o.P+o.N*1.4)/2.4);k.add(TZ,sh,ln)
    # neck and head
    hf,hl,hu=o.hf;k.limb(o.N-u*3,o.H-hf*2-hu*3,[7.5,5.6,5.6],.35,bias=1)
    H=[]
    for a in range(0,180,20):
        for b in range(0,360,20):
            A,B=math.radians(a),math.radians(b);z=math.cos(A);w=math.sin(A)*(1 if z>0 else 1+.22*z);H.append(o.H+hu*z*12+hl*w*math.cos(B)*7.6+hf*(w*math.sin(B)*9.6+(1.6 if z<-.3 else 0)))
    e=[]
    for g in(1,-1):
        n=hl*g
        if np.dot(n,d)>.15:
            c=o.H+n*7.4-hf*1;e.append(([k.p(c+hu*2.6*math.sin(t)+hf*1.5*math.cos(t)) for t in np.linspace(.4,5.6,12)],.7));e.append(([k.p(o.H+n*(6.6-2.5*t)+hf*(-1+9*t)-hu*(5+5.2*t)) for t in T],.6))
    k.solid(H,2,e)
    for i,(A,B,C) in enumerate(o.arm):
        fw=unit(C-B)
        k.limb(A,B,[7.8,7.6,6.4,5.9,4.6],.22,.97,under=TZ,bias=1.5,lines=mark(A,B,1,(.12,.5,4.8,.4),(.45,.82,-1.6,-1.2),(.55,.85,2.6,2)))
        k.limb(B,C,[4.7,5.7,5,3.9,3.2],.13,.97,bias=2,under=k.z((A+B)/2)+1.5,lines=mark(B,C,1,(.12,.55,1.4,1.4),(.3,.7,-2.2,-1)))
        x,y=[],[]
        k.limb(C-fw*1,C+fw*5,[3.5,4.6,4.1],.25,bias=3,lines=mark(C-fw*6,C+fw*10,1,(.5,.78,1.6,1.8),(.5,.78,-1,-1.2)))
    for J,K,A,T_ in o.leg:
        t=unit(K-J);m=mark(J,K,1,(.6,.88,3.4,2.4),(.62,.9,-3,-2),(.6,.8,.4,.8));c=J+(K-J)*.5;x=unit(np.cross(t,d));y=np.cross(t,x)
        if np.dot(y,d)<0:y=-y
        hem=[k.p(c+(x*math.cos(a)+y*math.sin(a))*(9.6)) for a in np.linspace(0,math.pi,12)];m.append((hem,1))
        k.limb(J,K,[10.8,10.6,9.5,8,6.2],.2,.97,under=TZ,bias=1,lines=m)
        cal=mark(K,A,1,(.12,.5,3.6,1.6),(.12,.5,-3.6,-1.4),(-.06,.07,2,2.6),(-.06,.07,-2,-2.6))
        k.limb(K,A,[6.2,6.9,6.4,4.6,3.6],.1,.97,bias=.5,under=k.z((J+K)/2)+1,lines=cal)
        ax=unit(T_-A);dn=unit(A-K);h=A-ax*3.5+dn*3.2;sh=[]
        for q in range(13):
            w=q/12;p=lerp(h,T_+dn*1.2,w);c=k.p(p+(-dn)*(2.2*(1-w)));sh.append(('c',*c,4.1-1.2*w,True))
        k.add(k.z((h+T_)/2)+.8,sh+[('c',*k.p(A),3.3,False)],[])
def frames(poses,props,cam=(35,12)):
    """Two inks, one shared scale."""
    ks=[]
    for i,o in enumerate(poses):
        k=Ink(*cam)
        for q in (o if isinstance(o,list) else [o]):body(k,q)
        for p in props:p(k,o,i)
        ks.append(k)
    b=[k.bounds() for k in ks];x0=min(q[0] for q in b);y0=min(q[1] for q in b);x1=max(q[2] for q in b);y1=max(q[3] for q in b)
    z=min(330*S/max(x1-x0,1),330*S/max(y1-y0,1),7*S);return[k.image(((x0+x1)/2,(y0+y1)/2,z)) for k in ks]
