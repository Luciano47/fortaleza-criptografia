#!/usr/bin/env python3
"""Teste de prova da Fortaleza: cada linguagem no seu --teste E
compatibilidade cruzada - mensagem cifrada numa linguagem e
decifrada nas outras quatro (prova do ponta a ponta)."""
import subprocess, sys, tempfile, pathlib
RAIZ = pathlib.Path(__file__).parent
def rodar(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    return r.returncode, r.stdout.strip()
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(['g++','-std=c++17','-O2','-o',f'{tmp}/fortaleza',
                    str(RAIZ/'cpp/fortaleza.cpp'),'-lcrypto'], check=True)
    subprocess.run(['javac','-d',tmp,str(RAIZ/'java/Fortaleza.java')], check=True)
    linguagens = {
        'Python': ['python3', str(RAIZ/'python/fortaleza.py')],
        'PHP': ['php', str(RAIZ/'php/fortaleza.php')],
        'C++': [f'{tmp}/fortaleza'],
        'Java': ['java','-cp',tmp,'Fortaleza'],
        'JavaScript': ['node', str(RAIZ/'javascript/fortaleza.js')],
    }
    total = aprovadas = 0
    for nome, cmd in linguagens.items():
        codigo, saida = rodar(cmd + ['--teste'])
        total += 1; aprovadas += codigo == 0 and 'OK' in saida
        print(f"{'✅' if codigo == 0 else '❌'} {nome}: teste proprio")
    mensagem = 'Mensagem secreta ponta a ponta - Fortaleza'
    for origem, cmd_o in linguagens.items():
        codigo, pacote = rodar(cmd_o + ['cifrar','senha-forte',mensagem])
        for destino, cmd_d in linguagens.items():
            if destino == origem: continue
            codigo, texto = rodar(cmd_d + ['decifrar','senha-forte',pacote])
            total += 1; ok = codigo == 0 and texto == mensagem
            aprovadas += ok
            print(f"{'✅' if ok else '❌'} {origem} cifra -> {destino} decifra")
    print(f"\n{aprovadas}/{total} verificacoes aprovadas")
    if aprovadas == total: print('🏰✅ FORTALEZA APROVADA')
    sys.exit(0 if aprovadas == total else 1)
