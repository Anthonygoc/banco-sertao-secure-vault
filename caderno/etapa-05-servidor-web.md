# Caderno de Laboratório — Etapa 05: Servidor Web (HTTPS TLS 1.3 + HSTS + mTLS)

> **Objetivo oficial (PDF, Pág. 2):** Servir o site por HTTPS em Docker (chaves em volume somente leitura), aceitando somente TLS 1.3, curvas `secp256r1` e `secp384r1`, suítes `TLS_AES_128_GCM_SHA256` e `TLS_AES_256_GCM_SHA384`, com HSTS, mTLS + CRL em `/admin` e raiz instalada no navegador do lab.  
> **Verificação esperada:** `s_client` mostra TLS 1.3; `-tls1_2` é recusado; `testssl.sh` sem desvios da Ficha 03.  
> **Regra:** Nunca registre chaves privadas ou senhas reais; mascare-as sempre.

---

## 1. Identificação

- **Etapa:** 05 — Servidor web
- **Data e hora:** `____/____/2026 às ____:____`
- **Responsável pela execução:** `[ ] Anthony   [ ] Letícia`

---

## 2. Hipótese Anterior à Execução

*(Escrever antes de executar os comandos.)*

---

## 3. Comandos Utilizados

```bash
# Registrar os comandos exatos executados (Docker Compose, openssl s_client, testssl.sh, curl)
```

---

## 4. Resultados Observados

*(Descrever comportamento do servidor, negociação TLS 1.3, recusa de TLS 1.2, HSTS e mTLS em `/admin`.)*

---

## 5. Evidências

*(Incluir saídas de `openssl s_client`, recusa `-tls1_2`, relatório `testssl.sh` em `evidencias/testes/` e teste do navegador.)*

---

## 6. Conclusão

- **A hipótese se confirmou?** `( ) Sim   ( ) Não   ( ) Parcialmente`
- **Justificativa:** *(Explicar por quê.)*

---

## 7. Correção (quando aplicável)

*(Descrever desvios encontrados e correções aplicadas.)*

---

## 8. Reteste (quando aplicável)

*(Registrar comandos e resultados após correção.)*
