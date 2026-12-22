# Elenco do galpão: quatro soldados fictícios, adultos. Executado por praia/build/gente.py no lugar do elenco da praia.
# faixas de uv.x (oitavos): 0 calça, 1 farda, 2 colete, 3 botas, 4 balaclava, 5 capacete, 6 bolsos, 7 óculos
CURL=.95; SU=['calca','farda','colete','bota']
CAST=[C(s='male',a=.15,r={ca:.7,af:.3},m=.78,w=.5,h=.62,sk='young_caucasian_male',hr='short02',su=SU,eb='001'),
C(s='male',a=.1,r={af:1},m=.75,w=.48,h=.64,sk='young_african_male',hr='short04',su=SU,eb='002'),
C(s='male',a=.05,r={asi:1},m=.7,w=.45,h=.55,sk='young_asian_male',hr='short01',su=SU,eb='004'),
C(s='male',a=.4,r={ca:1},m=.85,w=.75,h=.72,sk='middleage_caucasian_male',hr='short03',su=SU,eb='003')]
ALT=[1.80,1.83,1.75,1.90]
_suit=suit
def suit(kind,P,arm,ta):
    x=abs(P[:,0]); y=P[:,1]; z=P[:,2]; m=np.minimum; r=np.hypot(x,z-.12)
    if kind=='calca': return m(m(1.9-y,y+6.9),(.4-arm)*4)
    if kind=='farda': return m(m(y-1.0,(6.05-y)*3),m(np.where(arm>.3,(1.90-ta)*3.2,9),np.where(y>5.3,(r-.64)*1.5,9)))
    if kind=='colete': return m(m(y-1.35,5.15-y),m((.30-arm)*4,np.where(y>4.3,(r-.80)*1.5,9)))
    if kind=='bota': return m(-5.75-y,(.4-arm)*4)
    if kind=='capuz': return m(y-5.45,9-y)
    return _suit(kind,P,arm,ta)
HEAD=W20[:,KEEP.index('head')]+W20[:,KEEP.index('neck_01')]
_bi=np.unique(F['body'][...,0]); GANCHO=V0[_bi][(abs(V0[_bi][:,0])<.06)&(V0[_bi][:,1]<3)][:,1].min()   # altura do gancho da calça
def solto(kind,at,y):
    gan=1-.9*np.exp(-(at[:,0]/.75)**2-((y-GANCHO)/.9)**2)
    return {'calca':gan*(.09+.28*np.clip((y+6.6)/1.2,0,1)*np.clip((2.2-y)/2.0,.2,1)+(.09*np.sin(y*4.3+at[:,0]*3)+.06*np.sin(y*7.9-at[:,2]*4))*np.clip((1.2-y)/2,0,1)),'farda':.17+.10*np.clip((4.6-y)/3,0,1)+.05*at[:,23]+.05*at[:,23]*np.sin(at[:,24]*9+at[:,2]*3),'colete':np.full(len(y),.40),'bota':.09+.07*np.clip((-7.2-y)/.6,0,1)}[kind]
_src=__import__('inspect').getsource if False else None
def pano(kind,v,off,it):   # versão de cloth() com folgas de farda
    global cloth; P0=V0[tu]; at=np.c_[P0,W20[tu],ARM[tu],TA[tu]]; sv,sq,at=sub(v[tu],TQ,at); t=tris(sq); f=suit(kind,at[:,:3],at[:,23],at[:,24]); y=at[:,1]
    sv=lap(sv,t,it,np.full(len(sv),.5)); n=norms(sv,t); sv=sv+n*(off+solto(kind,at,y))[:,None]; bn=norms(v,BT); bi=np.unique(BT); bi=bi[suit(kind,V0[bi],ARM[bi],TA[bi])>-.6]; kd=cKDTree(v[bi])
    for _ in range(3): d,j=kd.query(sv,4); j=bi[j]; s=((sv[:,None]-v[j])*bn[j]).sum(2).max(1); pen=np.maximum(off-s,0)*(d[:,0]<1.2); pen=np.maximum(pen,lap(pen[:,None],t,4,np.full(len(sv),.6))[:,0]); sv+=n*pen[:,None]; n=norms(sv,t)
    n=lap(n,t,2,np.full(len(sv),.5)); A=np.c_[sv,n,at[:,:23],f]; f3=f[t]; k=(f3>0).sum(1); tri=[A[t[k==3]].reshape(-1,3,A.shape[1])]
    for a in t[(k==1)|(k==2)]:
        g=f[a]; one=(g>0).sum()==1; i=int(np.argmax(g>0)) if one else int(np.argmin(g>0)); a=np.roll(a,-i); p,q_,r=A[a]; fp,fq,fr=f[a]; L=lambda u,w,fu,fw: u+(w-u)*(fu/(fu-fw)); m1,m2=L(p,q_,fp,fq),L(p,r,fp,fr)
        tri.append(np.array([[p,m1,m2]]) if one else np.array([[m1,q_,r],[m1,r,m2]])); a_,b_=(m1,m2) if one else (m2,m1); c_,d_=a_.copy(),b_.copy(); h=.22 if kind=='colete' else .06; c_[:3]-=a_[3:6]*h; d_[:3]-=b_[3:6]*h; tri.append(np.array([[b_,a_,c_],[b_,c_,d_]]))
    A=np.concatenate(tri).reshape(-1,A.shape[1]); A,ix=np.unique(np.round(A,4),axis=0,return_inverse=True); T_=ix.reshape(-1,3); p0=A[:,6:9]
    return dict(p=A[:,:3],n=A[:,3:6],uv=np.c_[np.arctan2(p0[:,2]-.2,p0[:,0])/6.2832+.5,(p0[:,1]+8)/16],w=A[:,9:29],e=np.clip(A[:,29]/.5,0,1),t=T_)
def osso(*b): w=np.zeros(20); [w.__setitem__(KEEP.index(k),x) for k,x in b]; return w
def peca(p,t,w,uv=None):
    p=np.array(p,float); t=np.array(t); q=p[t].reshape(-1,3); n=np.repeat(np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]),3,0); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); return dict(p=q,n=n,uv=np.full((len(q),2),.5) if uv is None else uv,w=np.repeat(w[None],len(q),0),e=np.ones(len(q)),t=np.arange(len(q)).reshape(-1,3))
def caixa(c,h,R,w,ch=.06):   # bolso com cantos chanfrados, base em c, eixos nas colunas de R
    X=[];
    for z,s in((0,1),(h[2]*2-ch,1),(h[2]*2,1-ch*2.2/min(h[0],h[1]))): X+=[(a*h[0]*s,b*h[1]*s,z) for a,b in((-1,-.86),(-.86,-1),(.86,-1),(1,-.86),(1,.86),(.86,1),(-.86,1),(-1,.86))]
    T=[(16,16+i,17+i) for i in range(1,7)]; T+=[q for l in(0,8) for i in range(8) for q in((l+i,l+(i+1)%8,l+8+i),(l+(i+1)%8,l+8+(i+1)%8,l+8+i))]; return peca(np.array(X)@R.T+c,T,w)
def junta(L): o=0; T=[]; 
def capacete(v):
    hb=np.unique(F['body'][...,0]); hb=hb[W20[hb,KEEP.index('head')]>.6]; P=v[hb]; top=P[:,1].max(); eye=(cube(v,'joint-l-eye')+cube(v,'joint-r-eye'))/2; up=P[P[:,1]>eye[1]+.35]; c=np.array([0,eye[1]+.18,(up[:,2].max()+up[:,2].min())/2]); r=np.array([np.abs(up[:,0]).max()+.17,top-c[1]+.17,(up[:,2].max()-up[:,2].min())/2+.18])
    nu,nv=44,16; X=[];N=[];U=[]
    low=lambda a: -.02+(-.42)*np.clip(1-np.abs(np.abs(a)-1.75)/.55,0,1)**.7-.30*np.clip((np.abs(a)-2.2)/.5,0,1)+.24*np.clip(1-np.abs(a)/.75,0,1)
    for j in range(nv+1):
        for i in range(nu+1):
            a=(i/nu*2-1)*np.pi; e0=np.arcsin(np.clip(low(a),-.9,.9)); e=e0+(np.pi/2-e0)*(j/nv); d=np.array([np.sin(a)*np.cos(e),np.sin(e),np.cos(a)*np.cos(e)]); k=1+.035*(j==0); X.append(c+d*r*k); N.append(d/r); U.append((i/nu,j/nv))
    # aba interna
    b=len(X)
    for i in range(nu+1): X.append(c+(np.array(X[i])-c)*.90); N.append(-np.array(N[i])); U.append((i/nu,0))
    T=[q for j in range(nv) for i in range(nu) for q in((j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i),(j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i))]+[q for i in range(nu) for q in((b+i,b+i+1,i),(b+i+1,i+1,i))]
    N=np.array(N); N/=np.linalg.norm(N,axis=1,keepdims=True); H=osso(('head',1.)); cas=dict(p=np.array(X),n=N,uv=np.array(U),w=np.repeat(H[None],len(X),0),e=np.ones(len(X)),t=np.array(T))
    X=[];T=[];N=[]; n=18                      # óculos erguidos na frente do capacete
    for i in range(n+1):
        a=(i/n*2-1)*.92
        for e,k in((.30,1.0),(.34,1.13),(.60,1.12),(.66,1.0)): d=np.array([np.sin(a)*np.cos(e),np.sin(e),np.cos(a)*np.cos(e)]); X.append(c+d*r*k); N.append(d/r+(0,(e-.47)*2.2,0))
    for i in range(n):
        for k in range(3): q=i*4+k; T+=[(q,q+4,q+1),(q+4,q+5,q+1)]
    N=np.array(N); N/=np.linalg.norm(N,axis=1,keepdims=True); oc=dict(p=np.array(X),n=N,uv=np.full((len(X),2),.5),w=np.repeat(H[None],len(X),0),e=np.ones(len(X)),t=np.array(T)); side=[]
    for s in(-1,1): R=np.array([[0,0,s],[0,1,0],[-s,0,0]],float); side.append(caixa(c+np.array([s*r[0]*.93,.02,0]),(.34,.16,.05),R,H))
    return cas,oc,side
def vestir(c,v):
    out=[(0,pano('calca',v,.05,14)),(1,pano('farda',v,.05,14)),(3,pano('bota',v,.05,16))]; col=pano('colete',v,.12,26); out.append((2,col))
    # balaclava: a própria pele da cabeça, afastada, menos a faixa dos olhos
    q=F['body'][...,0]; eye=(V0[np.unique(F['joint-l-eye'][...,0])].mean(0)); y=V0[:,1]; z=V0[:,2]; cob=((HEAD>.30)&(y>4.7)); jan=(z>.55)&(y>eye[1]-.30)&(y<eye[1]+.36)&(abs(V0[:,0])<.82); ori=V0[:,2]; q=q[(cob[q]&~jan[q]).all(1)]; bn=norms(v,BT); n=lap(bn,BT,3,np.full(len(v),.5)); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); al=lap(v,BT,3,np.full(len(v),.5)); p=np.where(((al-v)*n).sum(1)[:,None]>0,al,v)+n*.045; u,ix=np.unique(q.reshape(-1),return_inverse=True); bw=W20[u]/np.maximum(W20[u].sum(1,keepdims=True),1e-6)
    out.append((4,dict(p=p[u],n=n[u],uv=np.c_[np.full(len(u),.5),V0[u,1]/16+.5],w=bw,e=np.ones(len(u)),t=tris(ix.reshape(-1,4)))))
    cas,oc,side=capacete(v); out+=[(5,cas),(7,oc)]+[(6,s) for s in side]
    def sup(x,y,s):   # ponto e base na superfície do colete
        d=np.hypot(col['p'][:,0]-x,(col['p'][:,1]-y)); d=d+9*(col['n'][:,2]*s<.2); i=np.argsort(d)[:6]; p=col['p'][i].mean(0); n=col['n'][i].mean(0); n/=np.linalg.norm(n); X=np.cross([0,1,0],n); X/=np.linalg.norm(X); return np.array([x,y,p[2]])-n*.03,np.c_[X,np.cross(n,X),n]
    yv=col['p'][:,1]; y0,y1=yv.min(),yv.max(); lo,hi=osso(('spine_01',.3),('spine_02',.7)),osso(('spine_03',1.))
    for x in(-.62,0,.62): p,R=sup(x,y0+(y1-y0)*.24,1); out.append((6,caixa(p,(.27,.42,.15),R,lo)))
    for x,yf,h,s in((.72,.70,(.19,.36,.12),1),(-.55,.68,(.42,.20,.07),1),(0,.62,(.70,.85,.24),-1),(-.6,.22,(.34,.30,.18),-1),(.6,.22,(.34,.30,.18),-1)): p,R=sup(x,y0+(y1-y0)*yf,s); out.append((6,caixa(p,h,R,hi if yf>.4 else lo)))
    return out,8
_prox=prox
def prox(nm,*a):   # cabelo fica todo sob a balaclava: guarda só um triângulo, a sobrancelha e os olhos
    d=_prox(nm,*a)
    if nm.startswith('hair_'): d['t']=d['t'][:1]
    return d
