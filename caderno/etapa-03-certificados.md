# Caderno de Laboratório — Etapa 03: Certificados (Servidor e Cliente mTLS)

> **Objetivo oficial (PDF, Pág. 1):** Dar identidade ao servidor (`ECDSA P-384`, 1 ano, `serverAuth`, SANs `app.banco-sertao.lab` e `*.app.banco-sertao.lab`) e ao administrador (`ECDSA P-384`, 90 dias, `clientAuth`, chave gerada na máquina do usuário, exportado em PKCS#12 com senha), além de montar a cadeia (servidor + intermediária).  
> **Verificação esperada:** `openssl verify` aceita a cadeia; os SANs conferem com a Ficha 03.  
> **Regra:** Nunca registre chaves privadas, arquivos `.p12` ou senhas reais; mascare-os sempre.

---

## 1. Identificação

- **Etapa:** 03 — Certificados
- **Data e hora:** `____/____/2026 às ____:____`
- **Responsável pela execução:** `[ ] Anthony   [ ] Letícia`

---

## 2. Hipótese Anterior à Execução

*(Escrever antes de executar os comandos.)*

---

## 3. Comandos Utilizados

```bash
# Registrar os comandos exatos executados
```

---

## 4. Resultados Observados

*(Descrever geração das chaves/CSRs, assinatura pela intermediária, montagem da cadeia e exportação PKCS#12.)*

---

## 5. Evidências

*(Incluir saídas de `openssl verify`, `openssl x509 -text` com SANs/validades/algoritmo e referência a arquivos em `evidencias/`, sem expor chaves ou senhas.)*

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
