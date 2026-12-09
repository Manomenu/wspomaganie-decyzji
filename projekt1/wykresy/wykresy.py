import csv, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False})
OUT=sys.argv[1]; R=list(csv.DictReader(open(sys.argv[2])))
for r in R:
    for k in ('w1','f1','f2','x1','x2'): r[k]=float(r[k])
ser=lambda s:sorted([r for r in R if r['seria']==s],key=lambda r:r['w1'])
V={'P1':(0,3),'P2':(1.25,1.5),'P3':(2.5,1),'P4':(19/6,1),'P5':(0,4.8)}
F=lambda x:(400*x[0]+200*x[1],1200-300*x[0]-250*x[1])
EN,SV,GR='#d9580b','#2f8a46','#1d4a2a'
# 1 Q
fig,ax=plt.subplots(figsize=(6,4.4)); import numpy as np; t=np.linspace(0,5.2,10)
for a,b,c,l,col in [(60,50,150,'białko: 60x₁+50x₂ ≥ 150','gray'),(24,60,120,'sole: 24x₁+60x₂ ≥ 120','gray'),(300,250,1200,'budżet: 300x₁+250x₂ ≤ 1200',EN)]:
    ax.plot(t,(c-a*t)/b,color=col,lw=1.2,ls='--' if col=='gray' else '-',label=l)
ax.axhline(1,color='gray',lw=1.2,ls=':',label='witaminy: 10x₂ ≥ 10')
P=[V[k] for k in ['P1','P2','P3','P4','P5']]; ax.fill(*zip(*P),color=SV,alpha=.18,label='zbiór dopuszczalny Q')
ax.plot(*zip(V['P2'],V['P3'],V['P4']),color=GR,lw=4,label='rozwiązania efektywne')
for k,v in V.items(): ax.plot(*v,'ko',ms=4); ax.annotate(k,v,xytext=(5,5),textcoords='offset points')
ax.set_xlim(0,5.2);ax.set_ylim(0,5.2);ax.set_xlabel('x₁ – K1 [kg/dzień]');ax.set_ylabel('x₂ – K2 [kg/dzień]');ax.legend(fontsize=8,loc='upper right');fig.tight_layout();fig.savefig(OUT+'/q.pdf');plt.close()
# 2 A
fig,ax=plt.subplots(figsize=(6,4.2)); Y={k:F(v) for k,v in V.items()}
ax.fill(*zip(*[Y[k] for k in ['P1','P2','P3','P4','P5']]),color='gray',alpha=.15,label='zbiór ocen osiągalnych A')
ax.plot(*zip(Y['P2'],Y['P3'],Y['P4']),color=GR,lw=4,label='N(A) – wektory niezdominowane')
for k,y in Y.items(): ax.plot(*y,'ko',ms=4); ax.annotate(f'{k} ({y[0]:.0f}; {y[1]:.0f})',y,xytext=(6,4),textcoords='offset points',fontsize=8)
ax.plot(1466.67,450,'s',mfc='none',mec='k');ax.annotate('yᵘ utopia',(1466.67,450),xytext=(-60,-14),textcoords='offset points')
ax.plot(800,0,'s',mfc='none',mec='k');ax.annotate('yⁿ nadir',(800,0),xytext=(-20,10),textcoords='offset points')
ax.set_xlabel('f₁ – energia [kcal]');ax.set_ylabel('f₂ – oszczędność [zł]');ax.set_xlim(500,1600);ax.set_ylim(-20,500);ax.legend(fontsize=8,loc='center left',bbox_to_anchor=(0.0,0.45));fig.tight_layout();fig.savefig(OUT+'/a.pdf');plt.close()
# 3 weighted sum vs w1
fig,axs=plt.subplots(1,2,figsize=(7.6,3.3),sharey=True)
for ax,s,tt in [(axs[0],'wazona-surowa','oceny w jednostkach oryginalnych'),(axs[1],'wazona-norm','oceny znormalizowane')]:
    d=ser(s); w=[r['w1'] for r in d]
    ax.step(w,[r['f1'] for r in d],where='mid',color=EN,label='f₁ energia [kcal]');ax.step(w,[r['f2'] for r in d],where='mid',color=SV,label='f₂ oszczędność [zł]')
    ax.plot(w,[r['f1'] for r in d],'.',color=EN,ms=4);ax.plot(w,[r['f2'] for r in d],'.',color=SV,ms=4)
    ax.set_title(tt,fontsize=10);ax.set_xlabel('waga w₁ (w₂ = 1 − w₁)')
axs[0].legend(fontsize=8);fig.tight_layout();fig.savefig(OUT+'/ws.pdf');plt.close()
# 4 maximin on frontier
fig,ax=plt.subplots(figsize=(6.4,4.2))
ax.plot(*zip(Y['P2'],Y['P3'],Y['P4']),color='lightgray',lw=6,zorder=0,label='N(A)')
for s,col,m,l in [('maksymin-surowy',EN,'o','maksymin – oceny oryginalne'),('maksymin-norm',GR,'s','maksymin – oceny znormalizowane')]:
    d=[r for r in ser(s) if abs(r['w1']*20-round(r['w1']*20))<1e-9]
    ax.plot([r['f1'] for r in d],[r['f2'] for r in d],m,color=col,ms=5,label=l,alpha=.85)
    for r in d:
        if (s=='maksymin-norm' and round(r['w1']*20)%4==0) or (s=='maksymin-surowy' and round(r['w1']*20) in (1,4,7)): ax.annotate(f"{r['w1']:.2f}",(r['f1'],r['f2']),xytext=(8,-4) if s=='maksymin-norm' else (-30,-4),textcoords='offset points',fontsize=7,color=col)
d=ser('wazona-norm'); ax.plot([r['f1'] for r in d],[r['f2'] for r in d],'D',mfc='none',mec='k',ms=9,label='średnia ważona (wszystkie wagi)')
ax.annotate('w₁ ≥ 0,36: maksymin oryginalny\nzawsze daje P2',(800,450),xytext=(830,470),fontsize=7,color=EN)
ax.set_xlabel('f₁ – energia [kcal]');ax.set_ylabel('f₂ – oszczędność [zł]');ax.legend(fontsize=8,loc='lower left');fig.tight_layout();fig.savefig(OUT+'/mm.pdf');plt.close()
print('ok')
