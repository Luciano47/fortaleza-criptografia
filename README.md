# Fortaleza — Criptografia ponta a ponta em 5 linguagens 🏰

O **mesmo protocolo de proteção** implementado em **PHP, Python,
C++, Java e JavaScript**: mensagem cifrada em qualquer uma das
cinco é decifrada nas outras quatro. É a ideia de proteção
ponta a ponta: só quem tem a senha lê — nem o servidor no meio.

## As camadas de proteção (princípios de nível militar)
1. **Chaves de 256 bits** — o mesmo tamanho usado em padrões
   militares e bancários (AES-256).
2. **PBKDF2-HMAC-SHA256 com 200.000 iterações** — transformar a
   senha em chave é caro de propósito: força bruta fica inviável.
3. **Nonce aleatório de 128 bits** em cada mensagem — cifrar o
   mesmo texto duas vezes gera pacotes totalmente diferentes.
4. **Encrypt-then-MAC (HMAC-SHA256)** — qualquer adulteração de
   1 bit no pacote é detectada e a decifração é recusada.
5. **Comparação em tempo constante** da etiqueta de integridade —
   sem vazar informação pelo tempo de resposta.
6. **Senha errada = nada** — sem a senha, não sai nem um caractere.

Formato do pacote: `base64(nonce16 | etiqueta32 | texto cifrado)`.

## Como usar (igual nas 5)
```bash
python3 python/fortaleza.py cifrar "minha-senha" "mensagem secreta"
php php/fortaleza.php decifrar "minha-senha" "PACOTE_BASE64"
g++ -std=c++17 -O2 -o fortaleza cpp/fortaleza.cpp -lcrypto
./fortaleza cifrar "minha-senha" "mensagem secreta"
cd java && javac Fortaleza.java && java Fortaleza cifrar "minha-senha" "mensagem"
node javascript/fortaleza.js cifrar "minha-senha" "mensagem secreta"
```
Cada programa tem `--teste` (ida e volta, senha errada e
adulteração detectadas).

## Prova de que tudo funciona
```bash
python3 testar_tudo.py
```
Roda o teste de cada linguagem **e** a compatibilidade cruzada:
cada uma cifra e as outras quatro decifram.
Resultado: **25/25 verificações aprovadas — 🏰✅ FORTALEZA APROVADA**.

## Bateria de ataques contra a barreira 🛡️
```bash
python3 testar_barreira.py
```
Ataques **simulados** (nenhum vírus/malware real): força bruta com
20 senhas comuns, adulteração de bits em 56 posições, truncamento,
pacotes lixo, mistura/replay de pacotes, cargas de SQL injection,
XSS, comando shell e nota de resgate como conteúdo, mensagem
gigante e senha quase certa.
Resultado: **9/9 ataques bloqueados — 🏰🛡️ BARREIRA APROVADA**.
A bateria inclusive achou e corrigiu uma falha real: pacote com
lixo colado no fim do base64 era aceito — agora as 5 linguagens
exigem o pacote no formato exato.

## Honestidade técnica
Este é um protocolo educacional construído com primitivas padrão
(SHA-256/HMAC/PBKDF2) seguindo os princípios acima. Para produção
real, o caminho é usar bibliotecas auditadas com **AES-256-GCM**
ou **ChaCha20-Poly1305** e troca de chaves (X25519) — os conceitos
de nonce, autenticação e derivação lenta são exatamente os mesmos
praticados aqui.
