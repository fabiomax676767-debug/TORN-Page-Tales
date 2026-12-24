from eng import *
def _rot(P,a,c): a=math.radians(a); P=np.asarray(P,float)-c; return np.stack([P[:,0]*math.cos(a)-P[:,1]*math.sin(a),P[:,0]*math.sin(a)+P[:,1]*math.cos(a)],1)+c
def mark(cx,cy,R,paper=BONE,second=LAMP,seed=400,line=INK):
    """logo: one written page torn in two; the halves have started to fall apart"""
    w,h=R*1.14,R*1.44; c=np.array([cx,cy]); out=[]; k=R/300
    zy=np.array([-.5,-.36,-.24,-.08,.05,.20,.31,.42,.5])*h; zx=np.array([.02,.10,-.05,.09,-.07,.06,-.06,.05,-.02])*w
    yy=np.linspace(-h/2,h/2,140); xx=np.interp(yy,zy,zx); tear=np.stack([cx+xx,cy+yy],1)
    Lp=np.vstack([[(cx-w/2,cy-h/2)],tear,[(cx-w/2,cy+h/2)]]); Rp=np.vstack([[(cx+w/2,cy-h/2)],tear,[(cx+w/2,cy+h/2)]])
    ang=(-6.5,8.5); mv=(np.array([-R*.135,-R*.03]),np.array([R*.135,R*.06]))
    def lines(sd):
        def p(col,x0,y0):
            for j in range(5):
                y=-h*.31+j*h*.155; xe=float(np.interp(y,zy,zx)); a,b=(-w*.39,xe-w*.10) if sd==0 else (xe+w*.10,w*(.39 if j<4 else .24))
                q=_rot([(cx+a,cy+y),(cx+b,cy+y)],ang[sd],c)+mv[sd]-np.array([x0,y0]); q=np.round(q*16).astype(int); cv2.line(col,tuple(int(v) for v in q[0]),tuple(int(v) for v in q[1]),tuple(float(v) for v in line),max(1,int(R*.062)),cv2.LINE_AA,4)
            return col
        return p
    return [torn(_rot(P_,ang[i],c)+mv[i],col,seed+i,rim=11*k,amp=3.2*k,shadow=(9*k,15*k,17*k,.5),paint=lines(i),rimcol=rc) for i,(P_,col,rc) in enumerate(((Lp,paper,np.minimum(paper*1.08+14,255)),(Rp,second,hexc("FFF6DC"))))]
