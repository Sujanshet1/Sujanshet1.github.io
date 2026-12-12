import random, math, json
from pathlib import Path
rng=random.Random(72)
classes={'normal':[58,1.8,8.2,1490],'bearing':[73,7.8,9.3,1460],'cooling':[98,2.6,9.1,1480],'overload':[85,4.5,15.5,1340]}
noise=[3.5,.65,.7,22]
features=['temperature','vibration','current','rpm']
def sample(c):return [rng.gauss(m,s) for m,s in zip(classes[c],noise)]
train={c:[sample(c) for _ in range(240)] for c in classes}
centroids={c:[sum(r[i] for r in rows)/len(rows) for i in range(4)] for c,rows in train.items()}
scales=[math.sqrt(sum((r[i]-centroids[c][i])**2 for c,rows in train.items() for r in rows)/(960-4)) for i in range(4)]
def predict(x):return min(centroids,key=lambda c:sum(((v-m)/s)**2 for v,m,s in zip(x,centroids[c],scales)))
test=[(c,sample(c)) for c in classes for _ in range(100)]
correct=sum(predict(x)==c for c,x in test)
model={'centroids':centroids,'scales':scales,'training_samples':960,'test_samples':400,'test_correct':correct,'features':features}
if __name__=='__main__':
 Path(__file__).with_name('sentinel-model.json').write_text(json.dumps(model,indent=2))
 print(f'{correct}/400 correct on synthetic holdout; not real-world accuracy.')
