# Caderno de Laboratório — Etapa 02: Autoridade Certificadora (CA)

> **Objetivo oficial (PDF, Pág. 1):** Criar a fonte de confiança do projeto (CA Raiz `ECDSA P-384`, 20 anos, `CA:TRUE`, `keyCertSign`, `cRLSign`, protegida por senha e fora da pasta do servidor; CA Intermediária `ECDSA P-384`, 10 anos, `pathlen:0`).  
> **Verificação esperada:** `openssl x509 -text` mostra as extensões; `openssl verify` valida a intermediária.  
> **Regra:** Nunca registre chaves privadas ou senhas reais; mascare-as sempre.

---

## 1. Identificação

- **Etapa:** 02 — Autoridade Certificadora (CA)
- **Data e hora:** `____/____/2026 às ____:____`
- **Responsável pela execução:** `[ ] Anthony   [ ] Letícia`

---

## 2. Hipótese Anterior à Execução

*(Escrever antes de executar os comandos.)*

---

## 3. Comandos Utilizados

```bash
# Registrar os comandos exatos executados (OpenSSL / configuração de CA)
```

---

## 4. Resultados Observados

*(Descrever o comportamento observado durante a geração e validação das CAs.)*

---

## 5. Evidências

*(Incluir saídas de `openssl x509 -text` e `openssl verify`, mascarando quaisquer segredos ou senhas.)*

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
