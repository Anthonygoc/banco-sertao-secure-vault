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
