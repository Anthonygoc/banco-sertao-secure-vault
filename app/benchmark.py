import csv
import json
import platform
import statistics
import sys
from importlib.metadata import version
from time import perf_counter_ns
from services.senhas import criar_hasher


def main():
    writer = csv.writer(sys.stdout)
    writer.writerow(['m_kib','t','p','amostra','hash_ms','verify_ms'])
    senha = 'Entrada sintética exclusiva do benchmark!'
    resultados = []
    vistos = set()
    def medir(m, t):
        if (m,t) in vistos:
            return
        vistos.add((m,t))
        hasher = criar_hasher(memoria=m, iteracoes=t)
        hasher.hash(senha)  # aquecimento, fora da amostra
        h, v = [], []
        for i in range(1,21):
            ini=perf_counter_ns(); derivado=hasher.hash(senha); fim=perf_counter_ns()
            ini_v=perf_counter_ns(); assert hasher.verify(derivado, senha); fim_v=perf_counter_ns()
            a=(fim-ini)/1e6; b=(fim_v-ini_v)/1e6
            h.append(a); v.append(b)
            writer.writerow([m,t,1,i,f'{a:.6f}',f'{b:.6f}'])
        sys.stdout.flush()
        resultado={'m':m,'t':t,'p':1,'amostras':20,'mediana_ms':statistics.median(h),'min_ms':min(h),'max_ms':max(h),'verify_mediana_ms':statistics.median(v),'verify_min_ms':min(v),'verify_max_ms':max(v)}
        resultados.append(resultado)
        print(f"{m//1024} MiB t={t}: {resultado['mediana_ms']:.1f} ms", file=sys.stderr, flush=True)
    for m in (32768,65536,131072,262144):
        for t in (1,2,3):
            medir(m,t)
    melhor = min(resultados,key=lambda r:abs(r['mediana_ms']-300))
    if abs(melhor['mediana_ms']-300)>30:
        estimativa = min(12,max(1,round(melhor['t']*300/max(1,melhor['mediana_ms']))))
        for t in sorted({max(1,estimativa-1),estimativa,min(12,estimativa+1)}):
            medir(melhor['m'],t)
        melhor = min(resultados,key=lambda r:abs(r['mediana_ms']-300))
    print('RESULTADO_JSON='+json.dumps({'escolhido':melhor,'resultados':resultados,'python':platform.python_version(),'arquitetura':platform.machine(),'argon2_cffi':version('argon2-cffi')}),file=sys.stderr,flush=True)

if __name__=='__main__': main()
