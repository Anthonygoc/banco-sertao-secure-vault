# Caderno de Laboratório — Etapa 07: Sessão Segura (Cookies + HMAC-SHA-256)

> **Objetivo oficial (PDF, Pág. 2):** Definir cookie com `Secure`, `HttpOnly`, `SameSite` e expiração; emitir token com usuário e expiração assinado com HMAC-SHA-256 (chave em variável de ambiente); comparar assinaturas em tempo constante (`hmac.compare_digest`).  
> **Verificação esperada:** Um token alterado é rejeitado; os atributos do cookie aparecem no navegador.  
> **Regra:** Nunca registre segredos HMAC reais no caderno; mascare-os sempre.

---

## 1. Identificação

- **Etapa:** 07 — Sessão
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

*(Descrever validação dos atributos do cookie e rejeição do token adulterado.)*

---

## 5. Evidências

*(Incluir capturas/cabeçalhos `Set-Cookie` mascarando valores secretos de sessão e resposta de rejeição de token adulterado.)*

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

Atributos, expiração, CSRF, assinatura e logout passaram nos testes automáticos. [Auditoria consolidada](../docs/AUDITORIA.md)

## Rodada manual de 11/12/2026

O cofre exibiu sessão autenticada. Anthony confirmou o logout por relato, sem captura específica ou reteste documentado da rota protegida nesta rodada. [Registro manual de Anthony, 11/12/2026](../evidencias/testes/2026-12-11/README.md)
