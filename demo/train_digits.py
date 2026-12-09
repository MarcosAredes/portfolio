"""Grid-aware MLP. Original handwritten test partition remains untouched."""
import json
from pathlib import Path
import numpy as np
from scipy.ndimage import shift, gaussian_filter
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
from threadpoolctl import threadpool_limits
GLYPHS={0:['111/101/101/101/111','0110/1001/1001/1001/0110'],1:['010/110/010/010/111','01/11/01/01/01'],2:['111/001/111/100/111','0110/1001/0010/0100/1111'],3:['111/001/111/001/111','1110/0001/0110/0001/1110'],4:['101/101/111/001/001','1001/1001/1111/0001/0001','010/110/101/111/001'],5:['111/100/111/001/111','1111/1000/1110/0001/1110'],6:['111/100/111/101/111','0111/1000/1110/1001/0110'],7:['111/001/010/010/010','1111/0001/0010/0100/0100'],8:['111/101/111/101/111','0110/1001/0110/1001/0110','1111/1001/1111/1001/1111'],9:['111/101/111/001/111','0110/1001/0111/0001/1110']}
def normalize(arr):
 a=np.asarray(arr).reshape(8,8); ys,xs=np.where(a>.08); out=np.zeros((8,8))
 if not len(xs): return out.ravel()
 a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; H,W=a.shape
 scale=6/max(H,W); h=max(1,int(np.floor(H*scale+.5))); w=max(1,int(np.floor(W*scale+.5)))
 for y in range(h):
  sy=0 if h==1 else y*(H-1)/(h-1); y0=int(sy); y1=min(H-1,y0+1); dy=sy-y0
  for x in range(w):
   sx=0 if w==1 else x*(W-1)/(w-1); x0=int(sx); x1=min(W-1,x0+1); dx=sx-x0
   out[(8-h)//2+y,(8-w)//2+x]=(1-dy)*((1-dx)*a[y0,x0]+dx*a[y0,x1])+dy*((1-dx)*a[y1,x0]+dx*a[y1,x1])
 return out.ravel()
def train():
 X,y=load_digits(return_X_y=True); X=X/16
 xt,xv,yt,yv=train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
 rng=np.random.default_rng(42); trainX=[]; trainY=[]
 def add(a,k): trainX.append(normalize(a)); trainY.append(k)
 for a,k in zip(xt,yt):
  a=a.reshape(8,8); add(a,k)
  for _ in range(4):
   b=shift(a,rng.uniform(-.65,.65,2),order=1,mode='constant',prefilter=False)
   if rng.random()<.65: b=(b>rng.uniform(.24,.66)).astype(float)
   add(b,k)
 synthetic=0
 for k,patterns in GLYPHS.items():
  for pattern in patterns:
   a=np.array([[int(v) for v in row] for row in pattern.split('/')],float); H,W=a.shape
   for _ in range(120):
    hh=int(rng.integers(max(3,H-1),min(8,H+3))); ww=int(rng.integers(max(1,W-1),min(8,W+3)))
    yy=np.floor(np.arange(hh)*H/hh).astype(int); xx=np.floor(np.arange(ww)*W/ww).astype(int)
    b=np.zeros((8,8)); oy=int(rng.integers(0,9-hh)); ox=int(rng.integers(0,9-ww)); b[oy:oy+hh,ox:ox+ww]=a[yy[:,None],xx]
    if rng.random()<.45: b=gaussian_filter(b,rng.uniform(.18,.55))
    if rng.random()<.25: b=np.clip(b+rng.normal(0,.035,b.shape),0,1)
    add(b,k); synthetic+=1
 with threadpool_limits(limits=2):
  model=MLPClassifier(hidden_layer_sizes=(96,48),max_iter=150,random_state=42,early_stopping=True,validation_fraction=.12,n_iter_no_change=12,batch_size=128,learning_rate_init=.002).fit(trainX,trainY)
 pred=model.predict(np.array([normalize(a) for a in xv])); pb=model.predict(np.array([normalize((a>.45).astype(float)) for a in xv]))
 network=dict(weights=[w.round(8).tolist() for w in model.coefs_],biases=[b.round(8).tolist() for b in model.intercepts_],accuracy=float(accuracy_score(yv,pred)),binary_accuracy=float(accuracy_score(yv,pb)),train=len(xt),augmented_train=len(trainX),synthetic=synthetic,test=len(xv),confusion=confusion_matrix(yv,pred).tolist(),samples=[dict(label=int(k),pixels=xv[np.where(yv==k)[0][0]].tolist()) for k in range(10)],architecture=[64,96,48,10])
 print('Held-out handwritten:',network['accuracy'],'binary:',network['binary_accuracy'],'training examples:',len(trainX))
 return network
if __name__=='__main__':
 path=Path(__file__).resolve().parents[1]/'assets/labs-data.js'; data=json.loads(path.read_text().strip().removeprefix('window.LABS=').removesuffix(';')); data['network']=train(); path.write_text('window.LABS='+json.dumps(data,ensure_ascii=False,allow_nan=False)+';\n')
