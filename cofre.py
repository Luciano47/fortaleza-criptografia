#!/usr/bin/env python3
"""Cofre defensivo: trava apos tentativas erradas e registra IP/hora
para o dono decidir denunciar. Somente no seu sistema."""
import json, sys, time
class Cofre:
    def __init__(self,senha,limite=5):
        self.senha=senha; self.limite=limite; self.falhas=0; self.travado=False; self.registro=[]
    def tentar(self,senha,ip="127.0.0.1"):
        if self.travado:
            self.registro.append({"ip":ip,"hora":time.time(),"resultado":"travado"})
            return "TRAVADO"
        if senha==self.senha:
            self.falhas=0; return "ABERTO"
        self.falhas+=1
        self.registro.append({"ip":ip,"hora":time.time(),"resultado":"senha errada"})
        if self.falhas>=self.limite: self.travado=True; return "TRAVADO - intruso registrado"
        return f"ERRADA ({self.falhas}/{self.limite})"
def teste():
    c=Cofre("segredo-forte")
    checks=[('abre certo',c.tentar("segredo-forte")=="ABERTO")]
    for i in range(5): r=c.tentar("chute",ip="203.0.113.9")
    checks += [('trava apos 5',c.travado),('registrou IP',any(x["ip"]=="203.0.113.9" for x in c.registro)),
               ('nem senha certa abre travado',c.tentar("segredo-forte")=="TRAVADO")]
    for n,ok in checks: print(('ok - ' if ok else 'FALHOU - ')+n)
    print(f"OK - {sum(o for _,o in checks)}/{len(checks)} verificacoes aprovadas")
    return 0 if all(o for _,o in checks) else 1
if __name__=='__main__':
    if '--teste' in sys.argv: sys.exit(teste())
    print(Cofre("troque-esta-senha").tentar("chute"))
