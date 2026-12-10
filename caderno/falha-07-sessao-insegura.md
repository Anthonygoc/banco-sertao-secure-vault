# Caderno de Laboratório — Falha 07: Cookie ou Token Desprotegido

> **Regra do enunciado (PDF, Pág. 2):** Executar isoladamente após versão estável salva no Git, seguindo: **hipótese escrita antes → execução → evidência → correção → reteste**.  
> **Como injetar:** Remover `Secure` e `HttpOnly`, servir por HTTP e emitir token sem HMAC.  
> **Evidência esperada:** Cookie visível no Wireshark; token alterado aceito sem HMAC e rejeitado com HMAC.  
> **Diretório isolado previsto:** `falhas/07-sessao-insegura/` (ou branch isolada).

---

## 1. Identificação

- **Falha:** 07 — Cookie ou token desprotegido
- **Data e hora:** `____/____/2026 às ____:____`
- **Responsável pela execução:** `[ ] Anthony   [ ] Letícia`

---

## 2. Hipótese Anterior à Execução

*(Escrever antes de executar os comandos.)*

---

## 3. Comandos Utilizados

```bash
# Registrar os comandos exatos (serviço HTTP inseguro, captura de tráfego, manipulação do token)
```

---

## 4. Resultados Observados

*(Descrever captura em texto claro do cookie no Wireshark/tcpdump e aceitação do token adulterado sem HMAC.)*

---

## 5. Evidências

*(Incluir captura revisada em `evidencias/capturas/` e saídas de requisição HTTP antes e depois da correção.)*

---

## 6. Conclusão

- **A hipótese se confirmou?** `( ) Sim   ( ) Não   ( ) Parcialmente`
- **Justificativa:** *(Explicar os papéis distintos de TLS, `Secure`, `HttpOnly`, `SameSite` e HMAC-SHA-256.)*

---

## 7. Correção

*(Descrever restauração do HTTPS obrigatório, atributos `Secure`/`HttpOnly`/`SameSite` e verificação HMAC-SHA-256 com `hmac.compare_digest`.)*

---

## 8. Reteste

*(Registrar comandos e resultados confirmando tráfego cifrado, atributos do cookie no navegador e rejeição de token adulterado.)*

## Ciclo defensivo de 10/12/2026

Operador: automação local por Codex. Horários, comandos e observações sanitizadas constam do [registro da execução](../evidencias/falhas/ciclo/07.md).

**Controle defensivo — Comprovado.** A suíte Flask confirmou Secure, HttpOnly, SameSite=Lax e Max-Age, recusou tokens alterados e expirados e rejeitou o token após logout. Os valores de cookies, tokens e chaves ficaram em memória.

**Experimento — Pendente de demonstração supervisionada.** Documentar a observação supervisionada da sessão desprotegida e a comparação após a correção. Ocultar valores também na evidência pessoal do navegador.
