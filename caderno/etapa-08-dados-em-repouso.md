# Caderno de Laboratório — Etapa 08: Dados em Repouso (Envelope AEAD)

> **Objetivo oficial (PDF, Pág. 2):** Gerar DEK aleatória de 256 bits por upload; cifrar com AEAD (AES-GCM ou ChaCha20-Poly1305) com nonce novo a cada operação; gravar nonce, texto cifrado e tag; cifrar a DEK com chave mestra mantida fora do repositório; verificar a tag no download antes de entregar qualquer byte.  
> **Verificação esperada:** Um byte alterado faz o download falhar; o conteúdo em disco é ilegível.  
> **Regra:** Nunca registre chaves mestras (KEK) ou DEKs reais no caderno; mascare-as sempre.

---

## 1. Identificação

- **Etapa:** 08 — Dados em repouso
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

*(Descrever upload cifrado, inspeção do conteúdo em disco, download íntegro e falha após adulteração de 1 byte.)*

---

## 5. Evidências

*(Incluir saídas de verificação sem expor chaves mestras ou DEKs.)*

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

### Revisão automática de 10/12/2026

Isolamento, integridade e download após reinício real do contêiner Flask passaram. [Auditoria consolidada](../docs/AUDITORIA.md)

## Rodada manual de 11/12/2026

O cofre passou de zero para um arquivo de 50 bytes. Os hashes SHA-256 coincidiram antes do reinício. A captura posterior mostra o arquivo listado. A prova de recuperação íntegra complementa as verificações anteriores de cifragem em repouso. [Registro manual de Anthony, 11/12/2026](../evidencias/testes/2026-12-11/README.md)
