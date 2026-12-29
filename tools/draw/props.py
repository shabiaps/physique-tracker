"""Pose shorthands and equipment used by moves.py."""
from body import *
Y=V(0,1,0);X_=V(1,0,0);Z=V(0,0,1)
F=(35,12);SD=(68,10);BK=(215,12);FR=(12,10);TOP=(50,28)
hand=dict(down=('s',0,3,-57),rack=('c',13,22,-1),over=('c',2,22,57),front=('c',56,18,0),side=('c',4,76,2),curl=('c',26,19,-14),chest=('c',18,26,-6),press=('c',55,20,0),hips=('c',12,16,-46),
  hang=('s',4,2,-56),head=('c',4,12,16),behind=('c',-10,12,14),neck=('c',-6,28,4),row=('c',8,24,-24),goblet=('c',16,6,-8),fly=('c',12,70,0),flyin=('c',56,5,0),long=('c',56,8,0),ears=('c',2,12,12),cross=('c',14,-8,-4),wide=('c',4,48,40),fwd=('s',56,2,0),knees=('c',35,8,-30),thighs=('c',16,20,-50),belly=('c',14,16,-28),run1=('c',26,14,-16),run2=('c',-14,24,-34))
NAMED.update(hand)
def h_(h):
    g=lambda x:hand[x] if isinstance(x,str) else x
    return [g(x) for x in h] if isinstance(h,list) else g(h)
def st(h='down',lean=0,z=93,w=12,x=0,**k):return Pose((x-lean*.12,0,z-lean*.02),lean,hands=h_(h),**{'feet':('w',0,w,8),**k})
def sq(d,h='down',w=15,lean=None,**k):
    a=d*36 if lean is None else lean;return Pose((-d*31,0,93-d*44),a,hands=h_(h),**{'feet':('w',0,w,8),'kp':(1,.35,.15),**k})
def hg(a,h='hang',bend=.15,w=12,**k):return Pose((-a*.32-bend*6,0,93-a*.05-bend*24),a,hands=h_(h),**{'feet':('w',0,w,8),**k})
def sit(h='down',seat=45,lean=0,ft=45,w=14,x=0,**k):return Pose((x,0,seat+11),lean,hands=h_(h),**{'feet':('w',x+ft,w,8),**k})
def ln(h,b=45,**k):return Pose((0,0,b+11),-90,hands=h_(h),**{'feet':('w',50,20,8) if b>20 else ('w',45,12,8),**k})
def inc(h,a=40,b=42,**k):return Pose((0,0,b+11),a-90,hands=h_(h),**{'feet':('w',50,18,8),**k})
def dec(h,a=20,b=52,**k):return Pose((0,0,b+11),-90-a,hands=h_(h),**{'feet':('w',58,10,b-22),'kp':(.3,.2,1),**k})
def pr(h,a=0,b=45,**k):return Pose((0,0,b+11),90-a,hands=h_(h),**{'feet':('a',0,8,4),**k})
def kn(h='down',lean=0,sitb=0,x=0,cp=None,**k):return Pose((x-sitb*30-lean*.1,0,52-sitb*28),lean,cp,hands=h_(h),**{'feet':('w',x-42,12,5),'toe':(-1,0,-.1),**k})
def pu(d,hx=50,hw=22,hz=5,fz=10,fx=-78,z0=0,fw=8,**k):  # push-up: d=0 top, 1 bottom
    sh=lerp(hz+55,hz+16,d);a=math.degrees(math.asin(max(-1,min(1,(sh-fz)/134))));q=math.radians(a);x=hx-4-134*math.cos(q)
    P=V(x+88*math.cos(q),0,fz+88*math.sin(q)+4);return Pose(P,90-a,**{'hands':('w',hx,hw,hz),'feet':('w',x,fw,fz),'toe':(.25,0,-1),'ep':('c',-.2,1,-.5),**k})
B=230
def hang(up=0,w=30,h=B,**k):return Pose((0-up*6,0,h-101+up*38),-up*8,hands=('w',0,w,h),**{'feet':('a',5,25,2),'ep':('c',-.2,.8,-1),**k})
def lu(d,h='down',fx=38,bx=-42,lean=4,z0=88,**k):return Pose((0,0,lerp(z0,54,d)),lean,hands=h_(h),**{'feet':[('w',fx,10,8),('w',bx,10,17)],'toe':[(1,0,0),(.75,0,-1)],**k})
grip=lambda o,i:o.arm[i][2]+unit(o.arm[i][2]-o.arm[i][1])*3.5
# --- equipment: each returns prop(ink, pose, frame index)
def bar(half=78,plate=18,at=None,ax=None,ez=False,chain=False,band=0,only=None):
    def p(k,o,i):
        L,R=grip(o,0),grip(o,1);c=(L+R)/2 if at is None else at(o);a=unit(L-R) if ax is None else ax
        if only is not None:c=grip(o,only)
        if at is None and ax is None and abs(a[1])<.9:a=Y
        k.rod(c-a*half,c+a*half,1.1)
        for g in(1,-1):
            q=c+a*g*(half-12)
            if plate:k.disc(q,Y if abs(a[1])>.9 else a,plate);k.disc(q-a*g*4,a,plate*.72,1.5)
            if chain:k.line([q+a*g*4+V(math.sin(t*2.2)*1.5,0,-t*(q[2]-3)/14) for t in range(15)],2.2)
            if band:e=V(q[0],q[1]+g*3,2 if band>0 else 235);k.line([q+a*g*3,e],1.6)
    return p
onback=lambda o:o.N-o.cf[0]*11+o.cf[2]*1
def db(ax='y',r=7,only=None):
    def p(k,o,i):
        for j in (0,1) if only is None else (only,):
            c=grip(o,j);f,l,u=o.cf;fw=unit(o.arm[j][2]-o.arm[j][1]);a={'y':Y,'x':X_,'z':Z,'f':f,'l':l,'u':u}.get(ax[i] if isinstance(ax,(list,tuple)) else ax)
            a=unit(a-fw*np.dot(a,fw)) if np.linalg.norm(a-fw*np.dot(a,fw))>.3 else a
            k.rod(c-a*9,c+a*9,1.6,bias=2)
            for g in(1,-1):k.disc(c+a*g*9,a,r,2.6,bias=2.5,hole=0)
    return p
def one(r=7,ax=Z,off=8):  # one dumbbell held in both hands
    def p(k,o,i):
        c=(grip(o,0)+grip(o,1))/2;a=ax(o,i) if callable(ax) else ax;k.rod(c-a*(off-2),c+a*(off+6),1.6,2)
        for g in(1,-1):k.disc(c+a*(g*10+off-6),a,r,2.6,3,0)
    return p
def kb(d=None,only=1,r=9):  # d: direction handle -> bell, per frame
    def p(k,o,i):
        for j in (0,1) if only is None else (only,):
            g=1 if j==0 else -1
            c=grip(o,j);q=d[i] if isinstance(d,list) else d;q=-Z if q is None else unit(q*V(1,g,1));x=unit(np.cross(q,o.arm[j][2]-o.arm[j][1]+V(.01,.02,.03)))
            k.ball(c+q*14,r,4,False);k.line([c+q*7+x*6,c+q*1+x*5,c-q*1,c+q*1-x*5,c+q*7-x*6],2.4,4.5)
    return p
kb2=lambda:lambda k,o,i:(k.ball((grip(o,0)+grip(o,1))/2-Z*14,9,4,False),k.line([(grip(o,0)+grip(o,1))/2+Y*6-Z*7,(grip(o,0)+grip(o,1))/2+Y*5,(grip(o,0)+grip(o,1))/2-Y*5,(grip(o,0)+grip(o,1))/2-Y*6-Z*7],2.4,4.5))
def disc(r=14,ax=X_):return lambda k,o,i:k.disc((grip(o,0)+grip(o,1))/2,ax(o) if callable(ax) else ax,r,2.5,2)
def held(r=13,off=None):return lambda k,o,i:k.ball((grip(o,0)+grip(o,1))/2+(off(o) if off else 0*Z),r,1)
def fly(a,b,r=13):return lambda k,o,i:k.ball((grip(o,0)+grip(o,1))/2 if i==0 else V(*b),r,1)
def cable(*anchors,only=None,post=True,att='rope',w=1):
    def p(k,o,i):
        for A in anchors:
            A=V(*A)
            if post:
                k.box(V(A[0],A[1],112),X_,Y,Z,4,4,112,-8);k.disc(A+0*Z,Y,5,1.5,2)
        gs=[grip(o,j) for j in((0,1) if only is None else (only,))]
        if len(anchors)>1:
            for g,A in zip(gs,anchors):k.line([g,V(*A)],w)
        else:
            m=sum(gs)/len(gs);k.line([m,V(*anchors[0])],w)
            if len(gs)>1:
                if att=='bar':k.rod(gs[1]+(gs[1]-gs[0])*.2,gs[0]+(gs[0]-gs[1])*.2,1.3,3)
                else:
                    for g in gs:k.line([m+(V(*anchors[0])-m)*.04,g],1.6)
    return p
def band(*anchors,only=None):  # elastic: double line from hands to anchors
    def p(k,o,i):
        for n,j in enumerate((0,1) if only is None else (only,)):
            g=grip(o,j);A=V(*anchors[n%len(anchors)]);k.line([g+Z*.8,A+Z*.8],.9);k.line([g-Z*.8,A-Z*.8],.9)
    return p
hb=lambda k,o,i:(k.line([grip(o,0)+Z,grip(o,1)+Z],1),k.line([grip(o,0)-Z,grip(o,1)-Z],1))
def bench(a=0,h=45,x0=-62,x1=16,w=14,legs=True,z=-6):  # a = back angle from horizontal (negative: decline); hinge near x=0
    def p(k,o,i):
        q=math.radians(a);d=V(-math.cos(q),0,math.sin(q));u=V(math.sin(q),0,math.cos(q));s=V(x1,0,h-4)
        if a==0:k.box(V((x0+x1)/2,0,h-4),X_,Y,Z,(x1-x0)/2,w,3.5,z)
        else:
            e=V(-2,0,h-4);k.box(e+d*37,d,Y,u,36,w,3.5,z)
            if a>0:k.box(V(10,0,h-4),X_,Y,Z,11,w,3.5,z)
            else:k.box(V(24,0,h-7),X_,Y,Z,24,w,3.5,z)
        if legs:
            for x,t in((x1-6,h-8),((x0+8) if a==0 else -28,h-8 if a==0 else h-8+math.sin(q)*24)):k.rod(V(x,0,3),V(x,0,t),2,z-3);k.rod(V(x,-15,2),V(x,15,2),2,z-3)
    return p
def seat(h=45,back=0,x=-2,w=15):  # stool, or a chair with an upright pad
    def p(k,o,i):
        k.box(V(x,0,h-4),X_,Y,Z,16,w,3.5,-6);k.rod(V(x,0,3),V(x,0,h-8),2.4,-8);k.rod(V(x,-16,2),V(x,16,2),2,-8)
        if back:k.box(V(x-19,0,h+28),X_,Y,Z,3,14,28,-7)
    return p
def box(x,h,y=0,a=22,b=24):return lambda k,o,i:k.box(V(x,y,h/2),X_,Y,Z,a,b,h/2,-4)
def pbar(h=B,w=62,x=0):return lambda k,o,i:k.rod(V(x,-w,h),V(x,w,h),1.5,-1)
def rails(h=B,y=26,x0=-45,x1=45,legs=False):return lambda k,o,i:[(k.rod(V(x0,g*y,h),V(x1,g*y,h),1.7),legs and [k.rod(V(x,g*y,2),V(x,g*y,h),1.7) for x in(x0+4,x1-4)]) for g in(1,-1)]
def smith(x=0):return lambda k,o,i:[k.rod(V((o.M[0] if x is None else x),g*58,0),V((o.M[0] if x is None else x),g*58,225),1.8,-2) for g in(1,-1)]
def ball(x,y,z,r=30):return lambda k,o,i:k.ball(V(x,y,z),r,-3)
def rodp(a,b,r=1.5):return lambda k,o,i:k.rod(V(*a),V(*b),r)
def two(a,b):return lambda k,o,i:(a,b)[i](k,o,i)
def blk(c,s,ax=None):return lambda k,o,i:k.box(V(*c),X_,Y,Z,*s,-3)
def wall(x=50,h=200):return lambda k,o,i:k.box(V(x,0,h/2),X_,Y,Z,2,50,h/2,-30 if x<0 else 0)
def lever(piv,ends=None,grips=True):  # machine arms: pivot (x,y,z) mirrored to each hand
    def p(k,o,i):
        for j,g in((0,1),(1,-1)):
            c=grip(o,j);k.rod(c-Y*7,c+Y*7,1.6,3);k.rod(c+Y*g*7,V(piv[0],g*piv[1],piv[2]),1.8)
            k.rod(V(piv[0],g*piv[1],2),V(piv[0],g*piv[1],piv[2]),2,-2)
    return p
def anklebands(anchor=None):
    def p(k,o,i):
        a,b=o.leg[0][2],o.leg[1][2]
        if anchor:k.line([b+Z*.8,V(*anchor)+Z*.8],1);k.line([b-Z*.8,V(*anchor)-Z*.8],1)
        else:k.line([a+Z,b+Z],1);k.line([a-Z,b-Z],1)
    return p
def bike(k,o,i):
    for x in(-52,58):
        k.disc(V(x,0,33),Y,33,1.5,-2,3);k.disc(V(x,0,33),Y,29,1.5,-2,0)
    for a,b in(((-2,0,88),(4,0,28)),((-52,0,33),(4,0,28)),((-52,0,33),(0,0,78)),((0,0,76),(44,0,88)),((4,0,28),(44,0,84)),((46,0,96),(58,0,33))):k.rod(V(*a),V(*b),1.5)
    k.box(V(-4,0,91),X_,Y,Z,11,6,2);k.rod(V(46,-22,98),V(46,22,98),1.5);k.disc(V(4,-4,28),Y,9,1)
def tread(k,o,i):
    k.box(V(0,0,6),X_,Y,Z,75,26,6,-12)
    for g in(1,-1):k.rod(V(70,g*25,10),V(58,g*25,112),2,-4)
    k.box(V(58,0,114),X_,Y,Z,4,27,8,-2)
