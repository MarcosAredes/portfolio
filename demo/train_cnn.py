"""CNN on normalized sklearn digits resized to 28x28 (not MNIST)."""
import json
from pathlib import Path
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from train_digits import normalize, GLYPHS

def train():
 torch.manual_seed(42); torch.set_num_threads(2)
 rng=np.random.default_rng(42); X,y=load_digits(return_X_y=True); X=X/16
 xt,xv,yt,yv=train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
 data=[]; labels=[]
 def add(a,k): data.append(normalize(a)); labels.append(k)
 for a,k in zip(xt,yt):
  add(a,k); add(a>.45,k); add(a>rng.uniform(.2,.65),k)
 for k,patterns in GLYPHS.items():
  for pattern in patterns:
   a=np.array([[int(v) for v in r] for r in pattern.split('/')],float); H,W=a.shape
   for _ in range(30):
    hh=int(rng.integers(max(3,H-1),min(8,H+3))); ww=int(rng.integers(max(1,W-1),min(8,W+3)))
    b=np.zeros((8,8)); yy=np.floor(np.arange(hh)*H/hh).astype(int); xx=np.floor(np.arange(ww)*W/ww).astype(int)
    b[0:hh,0:ww]=a[yy[:,None],xx]; add(b,k)
 def tensor(a): return F.interpolate(torch.tensor(np.array(a),dtype=torch.float32).reshape(-1,1,8,8),size=(28,28),mode='bilinear',align_corners=False)
 tx=tensor(data); ty=torch.tensor(labels); vx=tensor([normalize(a) for a in xv]); bx=tensor([normalize(a>.45) for a in xv]); vy=torch.tensor(yv)
 model=nn.Sequential(nn.Conv2d(1,8,3,stride=2,padding=1),nn.ReLU(),nn.AvgPool2d(2),nn.Conv2d(8,12,3,padding=1),nn.ReLU(),nn.Flatten(),nn.Linear(12*7*7,10)); opt=torch.optim.Adam(model.parameters(),lr=.003)
 for epoch in range(20):
  for ids in torch.randperm(len(tx)).split(128):
   opt.zero_grad(); loss=F.cross_entropy(model(tx[ids]),ty[ids]); loss.backward(); opt.step()
 with torch.no_grad():
  accuracy=(model(vx).argmax(1)==vy).float().mean().item(); binary=(model(bx).argmax(1)==vy).float().mean().item()
 def out(layer): return dict(w=layer.weight.detach().numpy().round(7).tolist(),b=layer.bias.detach().numpy().round(7).tolist())
 cnn=dict(conv1=out(model[0]),conv2=out(model[3]),dense=out(model[6]),accuracy=accuracy,binary_accuracy=binary,train=len(tx),test=len(vx))
 path=Path(__file__).resolve().parents[1]/'assets/labs-data.js'; data=json.loads(path.read_text().strip().removeprefix('window.LABS=').removesuffix(';'));data['cnn']=cnn;path.write_text('window.LABS='+json.dumps(data,ensure_ascii=False,allow_nan=False)+';\n')
 print('CNN held-out:',accuracy,'binary:',binary,'train:',len(tx),flush=True)
if __name__=='__main__': train()
