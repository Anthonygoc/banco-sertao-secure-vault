# Caderno de Laboratório — Etapa 02: Autoridade Certificadora (CA)

> **Objetivo oficial (PDF, Pág. 1):** Criar a fonte de confiança do projeto (CA Raiz `ECDSA P-384`, 20 anos, `CA:TRUE`, `keyCertSign`, `cRLSign`, protegida por senha e fora da pasta do servidor; CA Intermediária `ECDSA P-384`, 10 anos, `pathlen:0`).  
> **Verificação esperada:** `openssl x509 -text` mostra as extensões; `openssl verify` valida a intermediária.  
> **Regra:** Nunca registre chaves privadas ou senhas reais; mascare-as sempre.

---

## 1. Identificação

- **Etapa:** 02 — Autoridade Certificadora (CA)
- **Data e hora:** `____/____/2026 às ____:____`
- **Responsável pela execução:** `[ ] Anthony   [ ] Letícia`

---

## 2. Hipótese Anterior à Execução

*(Escrever antes de executar os comandos.)*

---

## 3. Comandos Utilizados

```bash
# Registrar os comandos exatos executados (OpenSSL / configuração de CA)
```

---

## 4. Resultados Observados

*(Descrever o comportamento observado durante a geração e validação das CAs.)*

---

## 5. Evidências

*(Incluir saídas de `openssl x509 -text` e `openssl verify`, mascarando quaisquer segredos ou senhas.)*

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

## Preparação automatizada · 09/12/2026, 21h02–21h03 (Cuiabá)

Executor da conferência de ambiente: Codex. Comandos de leitura: `git fsck --full` (sucesso), `git rev-parse HEAD` (310ed3b3067ca6f275f8be672b28f169fb8eb4b7), `docker --context desktop-linux info` (Engine 29.8.0, aarch64) e `openssl version` na imagem ARM64 fixada (3.5.9). A regra `/ca/*` cobriu os oito caminhos testados de chaves, índices, seriais e números de CRL. A busca por cabeçalhos PEM de chave privada no commit retornou zero arquivos. A área da CA continha apenas as duas pastas públicas com marcadores vazios.

O [roteiro de construção e inspeção](../docs/diagramas/pki.md) descreve os critérios a observar. Anthony e Letícia ainda precisam registrar a Etapa 1 e abrir entradas pessoais da Etapa 2, com a hipótese antes da execução. Os campos de resultados acima destinam-se às observações dos alunos.

## Execução 04 · conferência técnica

A equipe relata emissão manual, proteção das duas chaves por senha e comparação positiva de cada chave com seu certificado. Na primeira tentativa de assinar a intermediária, a senha foi recusada. A equipe informa que repetiu a operação com a senha correta e que preservou as mesmas chaves.

O Codex inspecionou os dois certificados públicos no OpenSSL 3.5.9 ARM64. Ambos começam em 10/12/2026 01:45:47 UTC. A raiz termina no mesmo dia e hora em 2046 e a intermediária em 2036. Ambas apresentam P-384, assinatura SHA-384, restrições de CA e usos de assinatura de certificados e CRLs críticos. O AKI da intermediária corresponde ao SKI da raiz. A intermediária tem pathlen zero e CDP da raiz. A cadeia passou em `verify -x509_strict -check_ss_sig`. O índice da raiz contém a entrada válida 1000 (hex) da intermediária, com próximo serial 1001. O macOS indicou 700 nos diretórios privados e 600 nas duas chaves. A inspeção automatizada usou apenas certificados, registros e metadados de permissões.

**Fechamento individual.** Anthony e Letícia devem identificar em entradas próprias data, hora, comandos executados e conclusões. Anexar as saídas pessoais da cadeia, extensões, permissões e comparação das chaves públicas. Registrar o erro de senha, a correção e o reteste conforme o que cada pessoa presenciou. Se faltou hipótese prévia, declarar a lacuna e escrever a próxima hipótese antes do reteste. Recuperar também as entradas individuais da Etapa 1 antes de iniciar a Etapa 3.
