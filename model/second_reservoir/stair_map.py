import sys,heapq,numpy as np,rasterio
sys.path.insert(0,'.'); S=sys.argv[1]
from scipy import ndimage as ndi
import model.rock_outlet as G
g=G.Grid(4)
with rasterio.open("data/dem/dem_z9_basin.tif") as r: R=r.read(1).astype("float32")
Zm=G.pool(R,4,"mean"); Zn=G.pool(R,4,"min"); lab=G.pool(np.load(G.TMP+"linear.npz")["lab"].astype("uint8"),2,"max")>0
n=2*int(round(3/.49))+1; Zc=ndi.minimum_filter(ndi.maximum_filter(Zm,n),n); Zc=np.where(Zc-Zm>60,Zc,Zm)   # today's inner canyons filled, 3 km radius as in marble.py
P=np.load(S+"/part.npz"); H,W=Zn.shape
o=g.ij(36.866,-111.587); sub=Zn[o[0]-2:o[0]+3,o[1]-2:o[1]+3]; u=np.unravel_index(sub.argmin(),sub.shape); o=(o[0]-2+u[0],o[1]-2+u[1])
# upper side only: wall off the lower basin with the river just below Lees Ferry
seen=~lab; seen=seen.copy(); 
import skimage.segmentation as sg
M=np.zeros(Zn.shape,np.int8)
def mk(a,b,v): i,j=g.ij(a,b); M[i-1:i+2,j-1:j+2]=v
for q in ((38.2,-109.9),(37.05,-111.3),(36.93,-111.48)): mk(*q,1)
mk(35.95,-111.4,2)
for l in ([(36.835,-111.625),(36.70,-111.69),(36.55,-111.80),(36.30,-111.87),(36.14,-111.816)],G.LCR):
    l=np.array(l); t=np.linspace(0,len(l)-1,3000)
    for a,b in zip(np.interp(t,range(len(l)),l[:,0]),np.interp(t,range(len(l)),l[:,1])): i,j=g.ij(a,b); M[i-3:i+4,j-3:j+4]=np.where(M[i-3:i+4,j-3:j+4]==1,1,2)
up=sg.watershed(Zn,M,mask=lab,connectivity=2)==1
o=min(((i,j) for i in range(o[0]-6,o[0]+7) for j in range(o[1]-6,o[1]+7) if up[i,j]),key=lambda c:Zn[c])
idx=np.full(Zn.shape,-1,np.int64); rec=[]; cells=[]; seen=~up; hp=[(float(Zn[o]),o[0],o[1],-1)]; seen[o]=True; Zl=Zn.tolist(); sl=seen.tolist()
while hp:
    z,i,j,p=heapq.heappop(hp); k=len(cells); cells.append((i,j)); rec.append(p)
    for a in (i-1,i,i+1):
        if 0<=a<H:
            for b in (j-1,j,j+1):
                if 0<=b<W and not sl[a][b]: sl[a][b]=True; heapq.heappush(hp,(max(z,Zl[a][b]),a,b,k))
C=np.array(cells); rec=np.array(rec); num=np.full(Zn.shape,-1); num[C[:,0],C[:,1]]=np.arange(len(C)); kk=g.k[C[:,0]]
def path(la,lo):
    i,j=g.ij(la,lo); w=[(a,b) for a in range(i-5,i+6) for b in range(j-5,j+6) if num[a,b]>=0]; c=num[min(w,key=lambda c:Zn[c])]; p=[]
    while c>=0: p.append(c); c=rec[c]
    return np.array(p[::-1])
p=path(38.57,-109.58); km=np.r_[0,np.cumsum(np.hypot(*np.diff(C[p],axis=0).T)*kk[p][1:])]
print("trunk km to Moab",round(km[-1]),"cells",len(C)); zc=Zc[C[:,0],C[:,1]]; A=kk**2
np.savez(S+"/stair.npz",C=C,rec=rec,p=p,km=km,zc=zc,A=A,k=kk,lat=g.lat[C[:,0]],lon=g.lon[C[:,1]])
LV=(1500,1600,1715,1800,1950,2100,2293)
def above(c):
    m=np.zeros(len(C),bool); m[c]=True; r=rec
    for n in range(c+1,len(C)):
        if r[n]>=0 and m[r[n]]: m[n]=True
    return m
for d in range(0,int(km[-1]),30):
    c=p[np.searchsorted(km,d)]; m=above(int(c)); G2=np.zeros(Zn.shape,bool); G2[C[m,0],C[m,1]]=True; oth=ndi.binary_dilation(up&~G2,np.ones((3,3)))|(ndi.binary_dilation(lab&~up,np.ones((3,3))) ); e=G2&oth; I,J=np.nonzero(e); ze=Zc[I,J]; low=np.where(G2|~lab,9e9,Zc); h=np.maximum(ze,ndi.minimum_filter(low,3)[I,J]); gd=h.min(); out=[]
    for L in LV:
        q=np.clip(L-h,0,None); V=(np.clip(L-zc[m],0,None)*A[m]).sum()/1000; out.append(f"{L}:{V:,.0f}/{(q>0).sum()*.47:.0f}km/{q.max():.0f}m")
    print(f"km {d} ({g.lat[C[c,0]]:.2f},{g.lon[C[c,1]]:.2f}) ground {gd:.0f} |"," ".join(out))
