# Caderno de Laboratório — Falha 03: Certificado de Cliente Revogado

> **Regra do enunciado (PDF, Pág. 2):** Executar isoladamente após versão estável salva no Git, seguindo: **hipótese escrita antes → execução → evidência → correção → reteste**.  
> **Como injetar:** Revogar o certificado do administrador, gerar nova CRL e recarregar o servidor.  
> **Evidência esperada:** `/admin` rejeitado; tempo medido entre revogar e rejeitar.  
> **Diretório isolado previsto:** `falhas/03-certificado-revogado/` (ou branch isolada).

---

## 1. Identificação

- **Falha:** 03 — Certificado de cliente revogado
- **Data e hora:** `____/____/2026 às ____:____`
- **Responsável pela execução:** `[ ] Anthony   [ ] Letícia`

---

## 2. Hipótese Anterior à Execução

*(Escrever antes de executar os comandos.)*

---

## 3. Comandos Utilizados

```bash
# Registrar os comandos exatos (revogação, nova CRL, reload no Nginx, acesso a /admin)
```

---

## 4. Resultados Observados

*(Registrar comportamento antes do reload, após o reload e o tempo exato medido entre revogar e rejeitar.)*

---

## 5. Evidências

*(Incluir saída de `openssl crl -text`, logs HTTP/mTLS de rejeição em `/admin` e medição de tempo, mascarando segredos.)*

---

## 6. Conclusão

- **A hipótese se confirmou?** `( ) Sim   ( ) Não   ( ) Parcialmente`
- **Justificativa:** *(Explicar por quê e discutir a janela de atualização da CRL.)*

---

## 7. Correção

*(Descrever a emissão de novo certificado válido de administrador e restauração do acesso autorizado a `/admin`.)*

---

## 8. Reteste

*(Registrar comandos e resultados confirmando acesso com o novo certificado e recusa do revogado.)*

## Ciclo defensivo de 10/12/2026

Operador: automação local por Codex. Horários, comandos e observações sanitizadas constam do [registro da execução](../evidencias/falhas/ciclo/03.md).

**Controle defensivo — Comprovado.** As duas CRLs públicas tiveram assinatura confirmada. Com verificação de toda a cadeia e finalidade clientAuth, Anthony e Letícia passaram offline. O descartável foi recusado com erro 23.

**Experimento — Pendente de demonstração supervisionada.** Cronometrar a revogação até a recusa em /admin, registrar a atualização da lista e o acesso de controle com identidade autorizada.

## Rodada manual de 11/12/2026

A recusa do cliente previamente revogado permaneceu efetiva após a renovação das listas. A medição entre revogar uma nova identidade e observar a primeira recusa online permanece pendente. [Registro manual de Anthony, 11/12/2026](../evidencias/testes/2026-12-11/README.md)
