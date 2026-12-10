# Caderno de Laboratório — Etapa 01: Ambiente e Ficha

> **Objetivo oficial (PDF, Pág. 1):** Ter uma base organizada e saber o que a ficha exige antes de gerar qualquer chave, para não refazer trabalho.  
> **Verificação esperada:** `README.md` com a Ficha 03; repositório Git inicializado; `.gitignore` configurado; nenhuma chave no repositório; parâmetros da ficha anotados.  
> **Regra:** Nunca registre chaves privadas, tokens ou senhas reais; mascare-os sempre.

---

## 1. Identificação

- **Etapa:** 01 — Ambiente e ficha
- **Data e hora:** `____/____/2026 às ____:____`
- **Responsável pela execução:** `[ ] Anthony   [ ] Letícia`
- **Ficha de configuração:** Ficha 03

---

## 2. Parâmetros Obrigatórios da Ficha 03 (Conferência)

- **Domínio principal:** `app.banco-sertao.lab`
- **SANs no certificado:** `app.banco-sertao.lab`; `*.app.banco-sertao.lab` (wildcard)
- **Validades:** Raiz `20 anos` · Intermediária `10 anos` · Servidor `1 ano` · Cliente `90 dias`
- **Algoritmo das CAs:** `ECDSA P-384`
- **Algoritmo do servidor e cliente:** `ECDSA P-384`
- **TLS permitido:** Somente `TLS 1.3`
- **Curvas TLS:** `secp256r1`, `secp384r1`
- **Suítes TLS:** `TLS_AES_128_GCM_SHA256`, `TLS_AES_256_GCM_SHA384`
- **Argon2id:** Meta `~300 ms` · Memória `32–256 MiB` · `1 thread`

---

## 3. Hipótese Anterior à Execução

*(Escrever antes de executar os comandos.)*

---

## 4. Comandos Utilizados

```bash
# Registrar os comandos exatos executados no laboratório
```

---

## 5. Resultados Observados

*(Descrever o comportamento observado durante a execução.)*

---

## 6. Evidências

*(Colar saídas relevantes ou referenciar arquivos salvos em `evidencias/`, mascarando quaisquer dados sensíveis.)*

---

## 7. Conclusão

- **A hipótese se confirmou?** `( ) Sim   ( ) Não   ( ) Parcialmente`
- **Justificativa:** *(Explicar por quê.)*

---

## 8. Correção (quando aplicável)

*(Descrever desvios encontrados e correções aplicadas.)*

---

## 9. Reteste (quando aplicável)

*(Registrar comandos e resultados após correção.)*

## Reprodução individual da Etapa 1

Preparação automatizada pelo Codex em 09/12/2026. Cada integrante deve abrir uma entrada própria neste arquivo, identificar autor e hora local e escrever sua hipótese antes da sua execução. Conferir o README com as páginas 3 e 4 do PDF. Usar estes comandos como roteiro e registrar as próprias saídas e conclusão.

```sh
date '+%F %T %Z'
git rev-parse --show-toplevel
git status --short --branch
git ls-tree -r --name-only HEAD
git check-ignore -v --no-index .env ca/raiz/private/raiz.pem cliente.p12 app/uploads/exemplo.txt
git check-ignore --no-index scripts/verificar.sh ca/configuracoes/raiz.cnf
docker info --format '{{.ServerVersion}} {{.Architecture}} {{.NCPU}} {{.MemTotal}}'
docker compose version
```

No último teste de ignore, o código 1 e a ausência de saída indicam que os dois arquivos públicos podem ser versionados. Inspecionar nomes e conteúdo do commit localmente para conferir a ausência de chaves. Registrar separadamente as verificações de Anthony e Letícia antes da Etapa 2.
