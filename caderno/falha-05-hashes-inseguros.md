# Caderno de Laboratório — Falha 05: Hashes MD5 ou SHA-256 sem Sal

> **Regra do enunciado (PDF, Pág. 2):** Executar isoladamente após versão estável salva no Git, seguindo: **hipótese escrita antes → execução → evidência → correção → reteste**.  
> **Como injetar:** Base sintética com senhas em MD5, SHA-256 sem sal e Argon2id.  
> **Evidência esperada:** Script próprio de dicionário: tentativas por segundo em cada esquema.  
> **Diretório isolado previsto:** `falhas/05-hashes-inseguros/` (ou branch isolada).

---

## 1. Identificação

- **Falha:** 05 — Hashes MD5 ou SHA-256 sem sal
- **Data e hora:** `____/____/2026 às ____:____`
- **Responsável pela execução:** `[ ] Anthony   [ ] Letícia`

---

## 2. Hipótese Anterior à Execução

*(Escrever antes de executar os comandos.)*

---

## 3. Comandos Utilizados

```bash
# Registrar os comandos exatos (geração da base sintética e execução do script próprio de dicionário)
```

---

## 4. Resultados Observados

*(Registrar a taxa real de tentativas por segundo obtida para MD5, SHA-256 sem sal e Argon2id no hardware da equipe.)*

---

## 5. Evidências

*(Incluir saída do benchmark de dicionário e arquivo salvo em `evidencias/benchmarks/`, usando dados 100% sintéticos.)*

---

## 6. Conclusão

- **A hipótese se confirmou?** `( ) Sim   ( ) Não   ( ) Parcialmente`
- **Justificativa:** *(Explicar o impacto de ausência de sal e de funções rápidas vs Argon2id calibrado.)*

---

## 7. Correção

*(Confirmar que a aplicação utiliza exclusivamente Argon2id calibrado conforme Ficha 03 com salt aleatório.)*

---

## 8. Reteste

*(Registrar verificação confirmando remoção/não utilização de esquemas fracos na aplicação principal.)*

## Ciclo defensivo de 10/12/2026

Operador: automação local por Codex. Horários, comandos e observações sanitizadas constam do [registro da execução](../evidencias/falhas/ciclo/05.md).

**Controle defensivo — Comprovado.** Medianas por operação em lotes sintéticos: MD5 538,0 ns e SHA-256 525,5 ns. As 480 medições históricas de Argon2id incluem 240 hashes e 240 verificações. No perfil 128 MiB, t=3, p=1, as medianas foram 279,505 e 286,839 ms.

**Experimento — Pendente de demonstração supervisionada.** Registrar individualmente as taxas comparativas do exercício supervisionado do PDF e o reteste. O microbenchmark mede o custo da função sobre uma entrada fixa.

[Gráfico comparativo](../evidencias/falhas/ciclo/hashes.svg) · [Tabela e método](../evidencias/falhas/ciclo/05.md)
