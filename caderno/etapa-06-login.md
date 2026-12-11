# Caderno de Laboratório — Etapa 06: Login e Calibração do Argon2id

> **Objetivo oficial (PDF, Pág. 2 e Pág. 4):** App mínima com cadastro e login usando `argon2-cffi`, salt aleatório, parâmetros armazenados com o hash, script medindo 20 ou mais execuções de combinações de `t`, `m` (32–256 MiB) e `p` (`1 thread`) até atingir a meta `~300 ms` no hardware da equipe.  
> **Verificação esperada:** O login leva o tempo-alvo (`~300 ms`); a mesma senha gera hashes diferentes; tabela de medições e hardware registrados.  
> **Regra:** Utilizar dados 100% sintéticos; mascarar senhas reais de teste quando necessário.

---

## 1. Identificação

- **Etapa:** 06 — Login (Argon2id)
- **Data e hora:** `____/____/2026 às ____:____`
- **Responsável pela execução:** `[ ] Anthony   [ ] Letícia`

---

## 2. Hardware Utilizado na Medição

- **Ambiente de execução (host/contêiner):** *(Preencher após execução real)*
- **CPU / Arquitetura:** *(Preencher após execução real)*
- **Memória disponível:** *(Preencher após execução real)*

---

## 3. Hipótese Anterior à Execução

*(Escrever antes de executar os comandos.)*

---

## 4. Comandos Utilizados

```bash
# Registrar os comandos exatos executados (script de benchmark e testes de login)
```

---

## 5. Tabela de Medições do Argon2id (Mínimo 20 Execuções)

MacBook Air M5, contêiner aarch64, Python 3.13.18, argon2-cffi 25.1.0. Medianas recalculadas do CSV salvo pelo instalador, com p=1 e 20 pares por linha. [Amostras](../evidencias/benchmarks/argon2-20261210T070601Z-617e89.csv)

| MiB | t | Hash (ms) | Verificação (ms) |
| ---: | ---: | ---: | ---: |
| 32 | 1 | 23.210 | 20.993 |
| 32 | 2 | 36.334 | 36.799 |
| 32 | 3 | 57.171 | 58.626 |
| 64 | 1 | 41.141 | 41.480 |
| 64 | 2 | 87.533 | 87.853 |
| 64 | 3 | 141.901 | 145.524 |
| 128 | 1 | 93.767 | 95.339 |
| 128 | 2 | 194.865 | 195.739 |
| 128 | 3 | 279.505 | 286.839 |
| 256 | 1 | 193.036 | 192.142 |
| 256 | 2 | 393.184 | 398.187 |
| 256 | 3 | 597.989 | 607.298 |

---

## 6. Resultados Observados

*(Descrever parâmetros escolhidos, tempo do login e verificação de hashes distintos para a mesma senha.)*

---

## 7. Evidências

*(Referenciar arquivo de benchmark salvo em `evidencias/benchmarks/` e logs relevantes.)*

---

## 8. Conclusão

- **A hipótese se confirmou?** `( ) Sim   ( ) Não   ( ) Parcialmente`
- **Justificativa:** *(Explicar por quê.)*

---

## 9. Correção (quando aplicável)

*(Descrever desvios encontrados e correções aplicadas.)*

---

## 10. Reteste (quando aplicável)

*(Registrar comandos e resultados após correção.)*

## Execução 08 · preparação, 10/12/2026

Consultar [execucao-aplicacao-login.txt](../execucao-aplicacao-login.txt). A implementação e a coleta de medições continuam pendentes. Cada integrante deve abrir sua própria entrada datada, escrever a hipótese antes do ensaio e referenciar o arquivo com todas as amostras. Usar ao menos 20 medições por combinação. Registrar modelo do host, RAM, CPUs e memória do Docker, limites do serviço, arquitetura e versões de Python e argon2-cffi.

| Memória (MiB) | Iterações | Paralelismo | Amostras | Mínimo (ms) | Mediana (ms) | Máximo (ms) | Distância de 300 ms |
| --- | --- | --- | --- | --- | --- | --- | --- |

Após medir, identificar a combinação selecionada, justificar pela distância da mediana à meta e registrar separadamente o tempo real de verificação de credenciais e o tempo HTTP. Anexar resultados de persistência, inspeção do SQLite, comparação de duas derivações e continuidade do transporte. Registrar desvios e retestes com data.

### Bloco 1 — imagem e resposta HTTP

A equipe informou que preencheu os três arquivos e concluiu o build em 5,9 s.
Na revisão automatizada, o Codex inspecionou a imagem local
`banco-sertao-app:etapa6` (ID `sha256:de9bd812790d1d27dd0f716aca789bd7f1d654d82c6bf211653f191c5935712e`,
linux/arm64) e iniciou um contêiner temporário com o CMD original e rede
desativada. Uma requisição HTTP interna a 127.0.0.1:8000/ retornou 200 e
o corpo “Banco Sertão — Secure Vault”. O teste cobre o serviço WSGI isolado.
Python 3.13.18, pip 26.2.2. O agente transcreveu as versões do ambiente para
`app/requirements.txt` após esse build. O pip check da imagem passou.
Cadastro, persistência, verificação de credenciais e calibração ainda pendentes.

### Revisão automática dos serviços iniciais

Na imagem ARM64 do bloco 1, com os módulos atuais montados para leitura,
o agente chamou inicializar duas vezes sobre um banco temporário e reabriu
o arquivo. Conferiu as cinco colunas, a chave primária, os quatro campos
obrigatórios e a unicidade do e-mail. O banco permaneceu vazio. Com
criar_hasher(), verificou dois hashes de uma entrada sintética com salts
distintos e parâmetros Argon2id m=65536 KiB, t=2, p=1. Tempo não medido.
Inserção, consulta e autenticação pela aplicação aguardam implementação.

### Verificação automática de inserção, consulta e autenticação

Em contêiner ARM64 descartável, com os módulos atuais montados para leitura,
o agente inseriu um usuário e fechou a conexão. Ao reabrir o SQLite, recuperou
o mesmo ID com espaços e caixa diferentes no e-mail. A tentativa de inserção
duplicada produziu SQLITE_CONSTRAINT_UNIQUE e a contagem permaneceu em um.
A senha correta passou e a remoção dos espaços da senha causou rejeição.
O hash armazenado identificou Argon2id. Duas contas com a mesma senha
apresentaram salts distintos e ambas aceitaram a senha original. O conteúdo
da senha sintética não apareceu no dump lógico nem nos bytes dos arquivos
temporários examinados. O teste cobre os serviços Python. Rotas HTTP e
calibração permanecem pendentes.

### Revisão automática de 10/12/2026

Configuração ativa de 128 MiB, t=3 e p=1. Cadastro e login passaram. [Auditoria consolidada](../docs/AUDITORIA.md)

## Rodada manual de 11/12/2026

Anthony relatou cadastro e login com a conta sintética. As capturas mostram o formulário no Safari e o cofre autenticado no Brave. O aviso de confiança do Brave permanece visível. [Registro manual de Anthony, 11/12/2026](../evidencias/testes/2026-12-11/README.md)
