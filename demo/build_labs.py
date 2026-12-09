"""Generate reproducible public demos. All sales and inspection images are synthetic."""
import json, csv, random
from pathlib import Path
import numpy as np
import cv2
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
from tratar_vendas import tratar
ROOT=Path(__file__).resolve().parents[1]
A=ROOT/'assets'; A.mkdir(exist_ok=True)
valid, rejected, summary=tratar(ROOT/'demo/vendas.csv')
with open(ROOT/'demo/vendas.csv', encoding='utf-8') as f: raw=list(csv.DictReader(f))
pipeline=dict(raw=raw, valid=valid.to_dict('records'), rejected=rejected.fillna('').to_dict('records'), summary=summary.to_dict('records'))
rng=random.Random(42); sales=[]
for month in range(1,13):
 for region in ['Metropolitana','Interior','Zona da Mata']:
  for category,price in [('Alimentos',32),('Bebidas',18),('Higiene',24)]:
   orders=rng.randint(75,160)+month*6; units=orders*rng.randint(2,5); revenue=units*price
   sales.append(dict(month=month,region=region,category=category,orders=orders,units=units,revenue=revenue))
with open(ROOT/'demo/sales_analytics.csv','w',newline='',encoding='utf-8') as f:
 w=csv.DictWriter(f,fieldnames=sales[0]);w.writeheader();w.writerows(sales)
from train_digits import train
network=train()
def inspect(img,threshold=110):
 b,g,r=cv2.split(img); mask=((r.astype(int)-g.astype(int)>threshold)&(r.astype(int)-b.astype(int)>threshold)&(r>140)).astype('uint8')
 n,labels,stats,centers=cv2.connectedComponentsWithStats(mask,connectivity=8)
 return [dict(x=int(x),y=int(y),w=int(w),h=int(h),area=int(area)) for x,y,w,h,area in stats[1:] if area>=16]
vision=[]
for name,defects in [('normal',[]),('scratch',[(120,83,59,5)]),('multiple',[(115,76,12,17),(204,110,34,6)])]:
 img=np.full((200,320,3),(31,42,54),np.uint8);cv2.rectangle(img,(66,32),(254,169),(160,185,202),-1);cv2.rectangle(img,(79,47),(240,155),(204,220,230),2);cv2.putText(img,'MASS / QC',(92,65),cv2.FONT_HERSHEY_SIMPLEX,.48,(45,59,73),1,cv2.LINE_AA);cv2.putText(img,'LOT 042',(92,145),cv2.FONT_HERSHEY_SIMPLEX,.45,(45,59,73),1,cv2.LINE_AA)
 for x,y,w,h in defects: cv2.rectangle(img,(x,y),(x+w-1,y+h-1),(20,35,240),-1)
 cv2.imwrite(str(A/f'vision-{name}.png'),img);vision.append(dict(name=name,boxes=inspect(img)))
(A/'labs-data.js').write_text('window.LABS='+json.dumps(dict(pipeline=pipeline,sales=sales,network=network,vision=vision),ensure_ascii=False,allow_nan=False)+';\n',encoding='utf-8')
print('MLP test accuracy:',network['accuracy'],'train/test',network['train'],network['test'],'vision',vision)
