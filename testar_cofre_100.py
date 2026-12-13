#!/usr/bin/env python3
import sys
sys.path.insert(0,'.')
from cofre import Cofre
checks=[]
for i in range(50):
    c=Cofre(f"senha-{i}-forte"); checks.append((f"abre {i}",c.tentar(f"senha-{i}-forte")=="ABERTO"))
for i in range(50):
    c=Cofre("certa")
    for _ in range(5): c.tentar("errada",ip=f"203.0.113.{i}")
    checks.append((f"trava {i}",c.travado and len(c.registro)==5))
for n,ok in checks:
    if not ok: print("FALHOU -",n)
print(f"OK - {sum(o for _,o in checks)}/{len(checks)} verificacoes aprovadas")
sys.exit(0 if all(o for _,o in checks) else 1)
