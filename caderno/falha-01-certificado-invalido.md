# Caderno de Laboratório — Falha 01: Certificado Expirado ou SAN Errado

> **Regra do enunciado (PDF, Pág. 2):** Executar isoladamente após versão estável salva no Git, seguindo: **hipótese escrita antes → execução → evidência → correção → reteste**.  
> **Como injetar:** Emitir certificado com datas vencidas e outro com SAN diferente do domínio acessado.  
> **Evidência esperada:** Erro em `curl`, navegador e `openssl s_client`, com mensagens diferentes.  
> **Diretório isolado previsto:** `falhas/01-certificado-invalido/` (ou branch isolada).

---

## 1. Identificação

- **Falha:** 01 — Certificado expirado ou SAN errado
- **Data e hora:** `____/____/2026 às ____:____`
- **Responsável pela execução:** `[ ] Anthony   [ ] Letícia`

---

## 2. Hipótese Anterior à Execução

*(Escrever antes de executar os comandos e antes de injetar a falha.)*

---

## 3. Comandos Utilizados

```bash
# Registrar os comandos exatos para injeção e testes em curl, navegador e openssl s_client
```

---

## 4. Resultados Observados

*(Descrever as mensagens de erro distintas observadas em cada cliente para certificado expirado e SAN errado.)*

---

## 5. Evidências

*(Incluir saídas e referenciar capturas em `evidencias/`, mascarando quaisquer segredos.)*

---

## 6. Conclusão

- **A hipótese se confirmou?** `( ) Sim   ( ) Não   ( ) Parcialmente`
- **Justificativa:** *(Explicar por quê e qual proteção cada validação garante.)*

---

## 7. Correção

*(Descrever como a configuração válida da Ficha 03 foi restaurada.)*

---

## 8. Reteste

*(Registrar comandos e resultados confirmando que `curl`, navegador e `s_client` voltaram a validar corretamente.)*

## Evidência disponível na candidata

A equipe relatou rejeição da folha expirada por curl e OpenSSL e alerta no Safari. A central identificou a folha vencida em 9443 em uma conexão de 10/12/2026 às 11h33. Falta correlacionar a folha vista pelo Safari com o reteste, completar a comparação de SAN e registrar as rodadas individuais. O procedimento experimental fica na branch local `falha-01-certificado`, commit `7121e1b`. [Observação automatizada](../evidencias/falhas/observacoes/20261210T113306016308.md)

## Ciclo defensivo de 10/12/2026

Operador: automação local por Codex. Horários, comandos e observações sanitizadas constam do [registro da execução](../evidencias/falhas/ciclo/01.md).

**Controle defensivo — Comprovado.** curl 8.23 e OpenSSL aceitaram a folha válida, recusaram a expirada e a de SAN divergente e voltaram a aceitar a válida. OpenSSL distinguiu erros 10 e 62. O curl do macOS retornou 4 antes do handshake com as opções solicitadas.

**Experimento — Parcialmente comprovado.** No Safari, observar vencimento e SAN em conexões novas. Após cada correção, correlacionar domínio, porta, horário e impressão SHA-256 da folha exibida com a folha válida. Vincular as observações de cada titular.
