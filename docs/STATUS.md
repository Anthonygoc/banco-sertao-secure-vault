# Status do Projeto — Banco Sertão — Secure Vault

**Equipe:** Anthony e Letícia · **Ficha:** 03 · **Prazo:** 10/12/2026 às 18h  
**Fase atual** — Aplicação integrada auditada. Conferência pessoal e autorização acadêmica em aberto. [Resultados e pendências](AUDITORIA.md)

---

## Quadro Geral de Acompanhamento (12 Etapas)

| # | Etapa | Status | Verificação Obrigatória | Responsáveis | Observações |
| :---: | :--- | :---: | :--- | :--- | :--- |
| 1 | **Ambiente e ficha** | Pendente | `README.md` com Ficha 03; repositório Git inicializado; nenhuma chave no repositório; parâmetros anotados no caderno. | Anthony / Letícia | Git local em main. Reproduzir a conferência individual conforme o caderno. |
| 2 | **Autoridade certificadora (CA)** | Emitida e conferida | `openssl x509 -text` exibe extensões (`CA:TRUE`, `keyCertSign`, `cRLSign`, `pathlen:0`); `openssl verify` valida intermediária; chave raiz fora do servidor. | Anthony / Letícia | Cadeia estrita OK. Faltam entradas individuais e evidências sanitizadas nos cadernos das Etapas 1 e 2. |
| 3 | **Certificados** | Emitidos e conferidos | `openssl verify` aceita cadeia; SANs (`app.banco-sertao.lab`, `*.app.banco-sertao.lab`), validades e algoritmo ECDSA P-384 conferem com Ficha 03; PKCS#12 do cliente com senha. | Anthony / Letícia | Folhas 0x1000–0x1003. Faltam evidências pessoais. |
| 4 | **CRL** | Publicada e conferida | `openssl crl -text` lista certificado descartável revogado; CRL publicada por HTTP; `CRL Distribution Points` nos certificados; justificativa do intervalo. | Anthony / Letícia | Descartável revogado. Erro 23 no OpenSSL. Faltam registros pessoais. |
| 5 | **Servidor web** | Operacional | `openssl s_client` mostra TLS 1.3; `-tls1_2` recusado; `testssl.sh` sem desvios da Ficha 03; HSTS ativo; `/admin` exige mTLS e consulta CRL; raiz instalada no navegador. | Anthony / Letícia | Equipe relata 200 para Anthony e Letícia, 400 e erro 23 para o descartável e acesso pelo Safari. Vincular registros pessoais ao caderno 05. |
| 6 | **Login** | Validada em automação | Benchmark de 20 ou mais execuções de combinações (`t`, `32 MiB <= m <= 256 MiB`, `p = 1`); login atinge meta `~300 ms` no hardware da equipe; mesma senha gera hashes distintos; tabela registrada no caderno. | Anthony / Letícia | Conferência pessoal em aberto. [Auditoria](AUDITORIA.md) |
| 7 | **Sessão** | Validada em automação | Cookie com `Secure`, `HttpOnly`, `SameSite` e expiração visível no navegador; token assinado com HMAC-SHA-256; comparação via `hmac.compare_digest`; token alterado rejeitado. | Anthony / Letícia | Conferência pessoal em aberto. [Auditoria](AUDITORIA.md) |
| 8 | **Dados em repouso** | Validada em automação | DEK 256 bits por upload; AES-GCM com nonce único; DEK cifrada com KEK externa; 1 byte alterado faz download falhar; arquivo em disco ilegível. | Anthony / Letícia | Conferência pessoal em aberto. [Auditoria](AUDITORIA.md) |
| 9 | **Falhas controladas (01 a 07)** | Pendente | Todas as 7 falhas reproduzidas isoladamente com hipótese prévia, execução, evidência, correção e reteste em `caderno/falha-01` a `falha-07`. | Anthony / Letícia | Requer versão estável da Parte 1 salva no Git. |
| 10 | **Documentação** | Pendente | `README.md`, `MATRIZ_CONFORMIDADE.md`, `caderno/`, `evidencias/`, `USO_DE_IA.md` e relatório completos e revisados sem segredos. | Anthony / Letícia | Atualização contínua ao longo das etapas. |
| 11 | **Publicação no GitHub** | Pendente | Repositório Git configurado, `.gitignore` auditado sem segredos/chaves, histórico limpo e publicado no GitHub. | Anthony / Letícia | Realizar somente após validação local e auditoria de segredos. |
| 12 | **Apresentação em laboratório** | Pendente | Slides/roteiro em `docs/apresentacao/`, ensaio de execução ao vivo por Anthony e Letícia para arguição individual. | Anthony / Letícia | Ambos os integrantes devem dominar todas as etapas e falhas. |

---

## Detalhamento de Verificações Pendentes — Falhas Controladas

| # | Falha | Caderno | Pasta de Experimento | Status |
| :---: | :--- | :--- | :--- | :---: |
| 01 | Certificado expirado ou SAN errado | `caderno/falha-01-certificado-invalido.md` | `falhas/01-certificado-invalido/` | Pendente |
| 02 | Intermediária sem `pathLen` e `keyUsage` | `caderno/falha-02-intermediaria-permissiva.md` | `falhas/02-intermediaria-permissiva/` | Pendente |
| 03 | Certificado de cliente revogado | `caderno/falha-03-certificado-revogado.md` | `falhas/03-certificado-revogado/` | Pendente |
| 04 | Versões antigas de TLS ou suítes fracas | `caderno/falha-04-tls-legado.md` | `falhas/04-tls-legado/` | Pendente |
| 05 | Hashes MD5 ou SHA-256 sem sal | `caderno/falha-05-hashes-inseguros.md` | `falhas/05-hashes-inseguros/` | Pendente |
| 06 | Nonce reutilizado no AEAD | `caderno/falha-06-nonce-reutilizado.md` | `falhas/06-nonce-reutilizado/` | Pendente |
| 07 | Cookie ou token desprotegido | `caderno/falha-07-sessao-insegura.md` | `falhas/07-sessao-insegura/` | Pendente |

## Rodada manual de 11/12/2026

Anthony documentou a recuperação após a expiração das CRLs, o controle de acesso administrativo e a recuperação do arquivo sintético. O logout consta como relato.

A bateria histórica aprovou 15/15 controles em `c00e083` em 10/12. A Central mostrava `1ba6d15` na rodada manual, com 0/7 experimentos integrais e 0/14 fichas individuais. A Falha 01 segue parcial, as Falhas 02–07 aguardam demonstração e o professor ainda precisa avaliar o uso de código assistido por IA. [Registro manual de Anthony, 11/12/2026](../evidencias/testes/2026-12-11/README.md)
