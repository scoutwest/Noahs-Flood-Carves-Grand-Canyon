import sys, json, numpy as np, rasterio
sys.path.insert(0,'.')
from scipy import ndimage as ndi
from skimage.segmentation import watershed
import model.rock_outlet as G
SC=sys.argv[1]
g=G.Grid(2)
with rasterio.open("data/dem/dem_z9_basin.tif") as r: Zm=G.pool(r.read(1).astype("float32"),2,"mean"); r_=None
with rasterio.open("data/dem/dem_z9_basin.tif") as r: Zn=G.pool(r.read(1).astype("float32"),2,"min")
import os
lab=None
for h in ("linear","close10","raw"):
    p=G.TMP+h+".npz"
    if os.path.exists(p):
        q=np.load(p); lab=q["lab"]; print("basin mask from",h,"rim lowest",q["h"].min()); break
if lab is None:
    G.build("linear"); lab=np.load(G.TMP+"linear.npz")["lab"]
A=np.broadcast_to((g.k**2)[:,None],g.shape)
# split basin at Lees Ferry on raw low ground
M=np.zeros(g.shape,np.int8)
def mk(a,b,v): i,j=g.ij(a,b); M[i-3:i+4,j-3:j+4]=v
mk(38.2,-109.9,1); mk(37.05,-111.3,1); mk(36.93,-111.48,1)
mk(35.95,-111.40,2); mk(36.55,-111.75,2); mk(36.70,-111.68,2)
for l in ([(36.835,-111.625),(36.70,-111.69),(36.55,-111.80),(36.30,-111.87),(36.14,-111.816)],G.LCR):
    l=np.array(l); t=np.linspace(0,len(l)-1,4000)
    for a,b in zip(np.interp(t,np.arange(len(l)),l[:,0]),np.interp(t,np.arange(len(l)),l[:,1])): i,j=g.ij(a,b); M[i-6:i+7,j-6:j+7]=np.where(M[i-6:i+7,j-6:j+7]==1,1,2)
W=watershed(Zn,M,mask=lab,connectivity=2); up=W==1; lo=W==2
print("areas km2 up/lower",round(A[up].sum()),round(A[lo].sum()))
# divide cells
B=up&ndi.binary_dilation(lo,np.ones((3,3))); I,J=np.nonzero(B)
Zl=np.where(lo,Zm,9e9); hn=ndi.minimum_filter(Zl,3)
h=np.maximum(Zm[I,J],hn[I,J]); lat,lon=g.lat[I],g.lon[J]; k=g.k[I]
print("divide cells",len(I),"length ~km",round(k.sum()*1.1))
lee=(abs(lat-36.866)<.12)&(abs(lon+111.6)<.15)
o=np.argsort(h)
print("lowest divide ground:"); seen=[]
for n in o:
    if all(np.hypot(lat[n]-a,(lon[n]-b)*.8)>.12 for a,b in seen):
        seen.append((lat[n],lon[n])); print(round(float(h[n])),round(float(lat[n]),3),round(float(lon[n]),3))
        if len(seen)>=14: break
z=Zm.copy(); lv=np.arange(1100,3601,10.)
def store(m):
    zz=np.sort(z[m]); a=A[m][np.argsort(z[m])]; c=np.r_[0,np.cumsum(a)]; d=np.r_[0,np.cumsum(a*zz)]; i=np.searchsorted(zz,lv); return (lv*c[i]-d[i])/1000
VU,VL=store(up),store(lo)
print("level  Vup  Vlow  dividing dam: km long, mean tall, max tall (from 1130), body km3 base4")
for L in (1500,1715,1800,1860,1950,2100,2293,2400,2510,2700,3000):
    d=np.clip(L-np.maximum(h,1130),0,None); m=d>0; i=int((L-1100)/10) ; vu=np.interp(L,lv,VU); vl=np.interp(L,lv,VL)
    kk=k*.95
    print(L,round(float(vu)),round(float(vl)),"|",round(float(kk[m].sum())),round(float((d*kk)[m].sum()/max(kk[m].sum(),1e-9))),round(float(d.max())),round(float((d*d*2*kk).sum()/1e6),1))
np.savez(SC+"/part.npz",lv=lv,VU=VU,VL=VL,h=h,lat=lat,lon=lon,k=k)

# opening at Lees Ferry: connected width of divide ground below level, containing the gap
s_=np.argsort(np.hypot(lat-36.866,(lon+111.587)*.8))[0]; print("nearest divide cell",lat[s_],lon[s_],h[s_])
for L in (1130,1200,1300,1400,1500,1600,1715,1800,1950,2100,2293,2510,3000):
    m=np.zeros(g.shape,bool); m[I[h<L],J[h<L]]=1; l,n=ndi.label(m,np.ones((3,3))); v=l[I,J]; near=np.hypot(lat-36.86,(lon+111.6)*.8)<.06; ids=set(v[near&(h<L)])-{0}; q=np.isin(v,list(ids)); print(L,"opening at Lees Ferry km",round(float(k[q].sum()*.95),1),"other low divide km",round(float(k[(h<L)&~q].sum()*.95),1))
