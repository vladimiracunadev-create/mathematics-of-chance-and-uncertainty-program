"""Laboratorios educativos reproducibles. Unidades ficticias, sin dinero ni conexiones externas."""
import math, random, itertools, statistics, hashlib, json, argparse, time
from fractions import Fraction
from pathlib import Path

def choose(n,k):
    if not isinstance(n,int) or not isinstance(k,int) or not 0<=k<=n: raise ValueError('0 <= k <= n, enteros')
    return math.comb(n,k)

def coverage(n,k,t,blocks):
    if not 0<t<=k<=n<=12: raise ValueError('Instancia educativa: 0<t<=k<=n<=12')
    universe=set(itertools.combinations(range(n),t)); covered=set()
    for block in blocks:
        if len(set(block))!=k or not set(block)<=set(range(n)): raise ValueError('Bloque inválido')
        covered.update(itertools.combinations(sorted(block),t))
    return len(covered),len(universe), sorted(universe-covered)

def exact_distribution(n,k):
    # P(X=j) por intersección de dos subconjuntos de tamaño k.
    return {j: Fraction(math.comb(k,j)*math.comb(n-k,k-j),choose(n,k)) for j in range(max(0,2*k-n),k+1)}

def brier(p,y):
    if not p or len(p)!=len(y) or any(not 0<=x<=1 for x in p) or any(x not in (0,1) for x in y): raise ValueError('Datos inválidos')
    return statistics.mean((a-b)**2 for a,b in zip(p,y))

def poisson(lam,k): return math.exp(-lam)*lam**k/math.factorial(k)

def softmax(scores):
    m=max(scores); e=[math.exp(s-m) for s in scores]; return [v/sum(e) for v in e]

def run(lab,seed=42):
    r=random.Random(seed)
    if lab==1:
        return {'fraction':str(Fraction(1,3)+Fraction(1,6)), 'combinations_8_3':choose(8,3)}
    if lab==2:
        d=exact_distribution(10,3); return {'synthetic_overlap_distribution':{j:str(p) for j,p in d.items()},'sum':str(sum(d.values()))}
    if lab==3:
        # Dado equilibrado de juguete; resultados ficticios, sin estrategia.
        x=[r.randrange(6) for _ in range(6000)]; return {'frequencies':[x.count(i) for i in range(6)],'expected_each':1000}
    if lab==4:
        # Marcadores sintéticos Poisson, comparación de una distribución con masa truncada.
        p=[poisson(1.4,k) for k in range(12)]; return {'synthetic_score_pmf':p,'omitted_mass':1-sum(p)}
    if lab==5:
        # Clasificación abstracta de tres corredores; sin cuotas ni recomendación.
        return {'synthetic_class_probabilities':softmax([0.2,0.4,-0.2]),'sum':sum(softmax([.2,.4,-.2]))}
    if lab==6:
        # Diseño de pruebas de software, no cobertura de apuestas reales.
        blocks=[(0,1,2),(0,3,4),(1,3,4),(2,3,4),(0,1,4),(1,2,3)]
        got,total,missing=coverage(5,3,2,blocks); return {'covered':got,'total':total,'missing':missing}
    if lab==7:
        x=[r.randrange(2) for _ in range(1000)]; return {'ones':sum(x),'runs':1+sum(a!=b for a,b in zip(x,x[1:])),'note':'No certifica impredecibilidad'}
    if lab==8:
        a,b=.2,.200001
        for _ in range(30): a,b=3.9*a*(1-a),3.9*b*(1-b)
        return {'initial_distance':.000001,'final_distance':abs(a-b)}
    if lab==9:
        x=[r.gauss(0,1) for _ in range(1000)]; q=sorted(x)[949]; return {'synthetic_loss_q95':q,'tail_mean':statistics.mean(i for i in x if i>=q)}
    if lab==10:
        return {'hypothetical_volume':1000,'hypothetical_return':960,'gross_difference':40,'note':'No es utilidad neta ni resultado garantizado'}
    if lab==11:
        return {'synthetic_quotes':[.48,.52],'sum':1.0,'note':'Mercado ficticio; sin conexión externa'}
    if lab==12:
        # Búsqueda de expresiones para datos algebraicos exactos, no predicción de sorteos.
        data=[(i,i*i+2) for i in range(-3,4)]; candidates=[(a,b) for a in range(-3,4) for b in range(-3,4)]; best=min(candidates,key=lambda ab:sum((ab[0]*x*x+ab[1]-y)**2 for x,y in data)); return {'coefficients':best,'held_out':best[0]*16+best[1]}
    if lab==13:
        # Simulación clásica de un qubit H|0>; no hay ventaja cuántica ni hardware.
        a=1/math.sqrt(2); return {'amplitudes':[a,a],'probabilities':[a*a,a*a],'hardware':False}
    if lab==14:
        # Comprobación finita, no demostración general ni Lean ejecutado.
        return {'identity_pascal_checked':all(choose(n,k)==choose(n-1,k-1)+choose(n-1,k) for n in range(2,20) for k in range(1,n)),'scope':'2 <= n <= 19'}
    if lab==15:
        return {'formats':[{'n':n,'k':3,'space':choose(n,3)} for n in (6,8,10)],'causality':'No inferida; escenarios ficticios'}
    if lab==16:
        return {'coverage_lower_bound_toy':math.ceil(choose(6,2)/choose(3,2)),'note':'Cota inferior, no reconstrucción de Mandel'}
    if lab==17:
        a=statistics.mean(i*i for i in range(100)); b=sum(i*i for i in range(100))/100; return {'baseline':a,'candidate':b,'agree':a==b,'timing':'Medir por separado en hardware local'}
    if lab==18:
        return {'independent_event_probability':.5,'after_five_heads':.5,'note':'Modelo de moneda justa e independiente'}
    if lab==19:
        y=[0,1,1,0,1,0]; return {'baseline_brier':brier([.5]*6,y),'candidate_brier':brier([.2,.8,.6,.3,.7,.2],y),'note':'Datos sintéticos; no prueba generalización'}
    if lab==20:
        return {'catalog_sha256':hashlib.sha256(b'example research record').hexdigest(),'review_required':True}
    raise ValueError('Laboratorio 1..20')

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('lab',type=int,choices=range(1,21)); p.add_argument('--seed',type=int,default=42); a=p.parse_args(); print(json.dumps(run(a.lab,a.seed),ensure_ascii=False,indent=2))
