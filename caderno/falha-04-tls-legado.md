# Caderno de Laboratório — Falha 04: Versões Antigas de TLS ou Suítes Fracas

> **Regra do enunciado (PDF, Pág. 2):** Executar isoladamente após versão estável salva no Git, seguindo: **hipótese escrita antes → execução → evidência → correção → reteste**.  
> **Como injetar:** Permitir TLS 1.0, 1.1 e 1.2 com suítes CBC.  
> **Evidência esperada:** `testssl.sh` antes e depois; volta a recusar tudo abaixo do 1.3.  
> **Diretório isolado previsto:** `falhas/04-tls-legado/` (ou branch isolada).

---

## 1. Identificação

- **Falha:** 04 — Versões antigas de TLS ou suítes fracas
- **Data e hora:** `____/____/2026 às ____:____`
- **Responsável pela execução:** `[ ] Anthony   [ ] Letícia`

---

## 2. Hipótese Anterior à Execução

*(Escrever antes de executar os comandos.)*

---

## 3. Comandos Utilizados

```bash
# Registrar os comandos exatos (alteração temporária, testssl.sh, openssl s_client -tls1 / -tls1_1 / -tls1_2)
```

---

## 4. Resultados Observados

*(Descrever os alertas apontados pelo `testssl.sh` e negociações legadas aceitas durante a falha.)*

---

## 5. Evidências

*(Incluir comparativo `testssl.sh` antes e depois salvo em `evidencias/testes/`.)*

---

## 6. Conclusão

- **A hipótese se confirmou?** `( ) Sim   ( ) Não   ( ) Parcialmente`
- **Justificativa:** *(Explicar por quê versões antigas e suítes CBC representam risco.)*

---

## 7. Correção

*(Descrever o retorno à configuração estrita da Ficha 03: somente TLS 1.3 com `secp256r1`, `secp384r1` e suítes permitidas.)*

---

## 8. Reteste

*(Registrar comandos `testssl.sh` e `s_client` confirmando recusa de qualquer versão abaixo do TLS 1.3.)*

## Ciclo defensivo de 10/12/2026

Operador: automação local por Codex. Horários, comandos e observações sanitizadas constam do [registro da execução](../evidencias/falhas/ciclo/04.md).

**Controle defensivo — Comprovado.** As quatro combinações AES-GCM e P-256/P-384 negociaram TLS 1.3. O servidor recusou TLS 1.0–1.2, oferta exclusiva de ChaCha20 e grupo exclusivo X25519. O scanner arquivado apontou serial de dois bytes e retomada por ID/ticket inconclusiva.

**Experimento — Pendente de demonstração supervisionada.** Comparar os relatórios do ambiente isolado com perfil legado e após a correção.
