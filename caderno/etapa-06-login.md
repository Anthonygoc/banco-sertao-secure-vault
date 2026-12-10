# Caderno de Laboratório — Etapa 06: Login e Calibração do Argon2id

> **Objetivo oficial (PDF, Pág. 2 e Pág. 4):** App mínima com cadastro e login usando `argon2-cffi`, salt aleatório, parâmetros armazenados com o hash, script medindo 20 ou mais execuções de combinações de `t`, `m` (32–256 MiB) e `p` (`1 thread`) até atingir a meta `~300 ms` no hardware da equipe.  
> **Verificação esperada:** O login leva o tempo-alvo (`~300 ms`); a mesma senha gera hashes diferentes; tabela de medições e hardware registrados.  
> **Regra:** Utilizar dados 100% sintéticos; mascarar senhas reais de teste quando necessário.

---

## 1. Identificação

- **Etapa:** 06 — Login (Argon2id)
- **Data e hora:** `____/____/2026 às ____:____`
- **Responsável pela execução:** `[ ] Anthony   [ ] Letícia`

---

## 2. Hardware Utilizado na Medição

- **Ambiente de execução (host/contêiner):** *(Preencher após execução real)*
- **CPU / Arquitetura:** *(Preencher após execução real)*
- **Memória disponível:** *(Preencher após execução real)*

---

## 3. Hipótese Anterior à Execução

*(Escrever antes de executar os comandos.)*

---

## 4. Comandos Utilizados

```bash
# Registrar os comandos exatos executados (script de benchmark e testes de login)
```

---

## 5. Tabela de Medições do Argon2id (Mínimo 20 Execuções)

*(Preencher exclusivamente com medições reais obtidas na máquina/contêiner da equipe.)*

| # | `t` (iterações) | `m` (memória KiB / MiB) | `p` (threads) | Tempo médio medido (ms) | Observação |
| :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | — | — | 1 | — | *A preencher após execução* |

---

## 6. Resultados Observados

*(Descrever parâmetros escolhidos, tempo do login e verificação de hashes distintos para a mesma senha.)*

---

## 7. Evidências

*(Referenciar arquivo de benchmark salvo em `evidencias/benchmarks/` e logs relevantes.)*

---

## 8. Conclusão

- **A hipótese se confirmou?** `( ) Sim   ( ) Não   ( ) Parcialmente`
- **Justificativa:** *(Explicar por quê.)*

---

## 9. Correção (quando aplicável)

*(Descrever desvios encontrados e correções aplicadas.)*

---

## 10. Reteste (quando aplicável)

*(Registrar comandos e resultados após correção.)*
