# Caderno de Laboratório — Falha 02: Intermediária sem `pathLen` e `keyUsage`

> **Regra do enunciado (PDF, Pág. 2):** Executar isoladamente após versão estável salva no Git, seguindo: **hipótese escrita antes → execução → evidência → correção → reteste**.  
> **Como injetar:** Criar outra intermediária sem restrições e emitir por ela o certificado do servidor.  
> **Evidência esperada:** Clientes diferentes validam de formas diferentes.  
> **Diretório isolado previsto:** `falhas/02-intermediaria-permissiva/` (ou branch isolada).

---

## 1. Identificação

- **Falha:** 02 — Intermediária sem `pathLen` e `keyUsage`
- **Data e hora:** `____/____/2026 às ____:____`
- **Responsável pela execução:** `[ ] Anthony   [ ] Letícia`

---

## 2. Hipótese Anterior à Execução

*(Escrever antes de executar os comandos e antes de injetar a falha.)*

---

## 3. Comandos Utilizados

```bash
# Registrar os comandos exatos de injeção e teste entre clientes diferentes (ex.: openssl verify, s_client, curl, navegador, Python)
```

---

## 4. Resultados Observados

*(Comparar quais clientes aceitam e quais rejeitam ou alertam sobre a ausência de `pathLen` e `keyUsage`.)*

---

## 5. Evidências

*(Incluir saídas dos diferentes clientes e referenciar artefatos em `evidencias/`, mascarando quaisquer segredos.)*

---

## 6. Conclusão

- **A hipótese se confirmou?** `( ) Sim   ( ) Não   ( ) Parcialmente`
- **Justificativa:** *(Explicar por quê e o risco de uma intermediária sem restrições.)*

---

## 7. Correção

*(Descrever a restauração da cadeia com a intermediária restrita (`pathlen:0`, `keyUsage` correto).)*

---

## 8. Reteste

*(Registrar comandos e resultados após restauração.)*

## Ciclo defensivo de 10/12/2026

Operador: automação local por Codex. Horários, comandos e observações sanitizadas constam do [registro da execução](../evidencias/falhas/ciclo/02.md).

**Controle defensivo — Comprovado.** As duas intermediárias disponíveis têm CA:TRUE, pathlen:0 e usos críticos de assinatura de certificados e CRLs. Ambas as cadeias válidas passaram em modo comum e estrito. A raiz de ensaio explicita pathlen:1 e a raiz principal não declara esse limite.

**Experimento — Pendente de demonstração supervisionada.** Comparar clientes diante de uma intermediária permissiva no ensaio supervisionado e retestar a cadeia restrita. Os artefatos disponíveis não incluem essa intermediária.
