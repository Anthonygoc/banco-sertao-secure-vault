# Banco Sertão — Secure Vault

IFMT · Engenharia da Computação · Anthony e Letícia

Ficha 03 · app.banco-sertao.lab e *.app.banco-sertao.lab · ECDSA P-384 em todas as identidades. Raiz 20 anos, intermediária 10 anos, servidor 1 ano e cliente 90 dias. TLS 1.3, secp256r1 e secp384r1, TLS_AES_128_GCM_SHA256 e TLS_AES_256_GCM_SHA384. Argon2id ~300 ms, 32–256 MiB e p=1.

Consolidação em 2026-12-10T11:33:06-04:00 · falha-01-certificado · 7121e1b62197426afac61e51079519b673c2ed16

## Construção

Situação registrada em [STATUS](../../docs/STATUS.md) e na [auditoria técnica](../../docs/AUDITORIA.md). A conferência individual permanece em aberto.

- 1. **Ambiente e ficha** — Pendente. [Caderno](../../caderno/etapa-01-ambiente.md)
- 2. **Autoridade certificadora (CA)** — Emitida e conferida. [Caderno](../../caderno/etapa-02-ca.md)
- 3. **Certificados** — Emitidos e conferidos. [Caderno](../../caderno/etapa-03-certificados.md)
- 4. **CRL** — Publicada e conferida. [Caderno](../../caderno/etapa-04-crl.md)
- 5. **Servidor web** — Operacional. [Caderno](../../caderno/etapa-05-servidor-web.md)
- 6. **Login** — Validada em automação. [Caderno](../../caderno/etapa-06-login.md)
- 7. **Sessão** — Validada em automação. [Caderno](../../caderno/etapa-07-sessao.md)
- 8. **Dados em repouso** — Validada em automação. [Caderno](../../caderno/etapa-08-dados-em-repouso.md)

## Verificações defensivas

15/15 critérios defensivos comprovados (100.0%).
Cada critério abaixo conta uma vez. Usa-se o último registro do commit indicado. O horário identifica o estado observado. A porcentagem cobre apenas este inventário técnico.

- **APROVADO** · Cadeia, vigência, finalidade e SANs da folha pública do servidor. notBefore=Dec 10 03:27:31 2026 GMT · notAfter=Dec 10 03:27:31 2027 GMT [2026-12-10T11:32:10-04:00](automacao/20261210T113217581314-e1bb3ef2.json)
- **APROVADO** · Folha de 8443 autenticada e idêntica à folha pública. Folha de 8443 confirmada. SHA-256 be60a07f19d16c899baee02390404d47c889ceeee4f649dd3b66f5ef52d36eb3 [2026-12-10T11:32:11-04:00](automacao/20261210T113217581314-e1bb3ef2.json)
- **APROVADO** · Cadeia estrita e restrições de assinatura das CAs. Ambas assinam certificados e CRLs. A intermediária tem pathlen:0. [2026-12-10T11:32:11-04:00](automacao/20261210T113217581314-e1bb3ef2.json)
- **APROVADO** · Clientes vigentes aceitos e descartável recusado por revogação. Duas identidades aceitas offline. Descartável rejeitado com erro 23. [2026-12-10T11:32:11-04:00](automacao/20261210T113217581314-e1bb3ef2.json)
- **APROVADO** · Diretivas TLS do Nginx conforme a Ficha 03. Configuração do checkpoint com as duas curvas e as duas suítes da ficha. [2026-12-10T11:32:11-04:00](automacao/20261210T113217581314-e1bb3ef2.json)
- **APROVADO** · Página HTTPS em TLS 1.3 com HSTS e /admin protegido. TLS 1.3 autenticado. Início 200 e /admin sem identidade 403, ambos com HSTS. [2026-12-10T11:32:11-04:00](automacao/20261210T113217581314-e1bb3ef2.json)
- **APROVADO** · Recusa explícita do TLS 1.2 pelo servidor. Servidor respondeu com alerta de versão de protocolo. [2026-12-10T11:32:11-04:00](automacao/20261210T113217581314-e1bb3ef2.json)
- **APROVADO** · Perfil ativo igual à combinação medida mais próxima de 300 ms. 12 combinações. Perfil 128 MiB, t=3, p=1. Medianas de hash e verificação 279.505 e 286.839 ms. [2026-12-10T11:32:11-04:00](automacao/20261210T113217581314-e1bb3ef2.json)
- **APROVADO** · Cadastro, login e salts individuais na suíte Flask. As asserções correspondentes passaram no banco descartável. [2026-12-10T11:32:17-04:00](automacao/20261210T113217581314-e1bb3ef2.json)
- **APROVADO** · Fonte do cofre auditado preservada (DEK, nonces e envelope). app/services/cofre.py idêntico à implementação revisada em docs/AUDITORIA.md. [2026-12-10T11:32:17-04:00](automacao/20261210T113217581314-e1bb3ef2.json)
- **APROVADO** · Integridade, nonces da amostra e isolamento entre usuários na suíte. As asserções correspondentes passaram no banco descartável. [2026-12-10T11:32:17-04:00](automacao/20261210T113217581314-e1bb3ef2.json)
- **APROVADO** · Fonte auditada de HMAC-SHA-256 e comparação constante preservada. app/services/sessao.py idêntico à implementação revisada em docs/AUDITORIA.md. [2026-12-10T11:32:17-04:00](automacao/20261210T113217581314-e1bb3ef2.json)
- **APROVADO** · Atributos de cookie, autenticação, expiração e logout na suíte. As asserções correspondentes passaram no banco descartável. [2026-12-10T11:32:17-04:00](automacao/20261210T113217581314-e1bb3ef2.json)
- **APROVADO** · Serviços locais app e nginx em execução. app e nginx em execução. [2026-12-10T11:32:17-04:00](automacao/20261210T113217581314-e1bb3ef2.json)
- **APROVADO** · Checkpoint em main, ancestralidade e arquivos protegidos íntegros. main aponta para o checkpoint, ancestral de HEAD. Arquivos rastreados da aplicação, PKI e infraestrutura conferem. [2026-12-10T11:32:48-04:00](automacao/20261210T113248515568-727de427.json)

## Experimentos e registros individuais

0/14 registros individuais preenchidos · 0/7 experiências com registros dos dois integrantes. A revisão do conteúdo cabe à dupla.

### 01 · Certificado vencido e SAN incorreto

Equipe relata rejeição por curl e OpenSSL e alerta no Safari para a folha vencida. Faltam vincular evidências individuais, identificar a folha do reteste no Safari e confirmar a rodada de SAN.

Comparar curl, OpenSSL e navegador para ambas as folhas e após a correção. No Safari, registrar horário, porta e SHA-256 da folha exibida.

[Caderno da falha](../../caderno/falha-01-certificado-invalido.md)

Material local disponível · [ca/publica/etapas-03-04/servidor.crt](../../ca/publica/etapas-03-04/servidor.crt), `tmp/falha01/valido.crt` (somente no laboratório), `tmp/falha01/vencido.crt` (somente no laboratório), `tmp/falha01/san-errado.crt` (somente no laboratório), [evidencias/falhas/observacoes/20261210T113306016308.md](../../evidencias/falhas/observacoes/20261210T113306016308.md)

### 02 · Restrições da CA intermediária

Demonstração, correção e reteste individuais aguardam conferência no caderno.

Documentar a comparação supervisionada entre clientes, as extensões e o reteste da cadeia restrita.

[Caderno da falha](../../caderno/falha-02-intermediaria-permissiva.md)

Material local disponível · [ca/publica/raiz.crt](../../ca/publica/raiz.crt), [ca/publica/intermediaria.crt](../../ca/publica/intermediaria.crt)

### 03 · Revogação de certificado

Demonstração, correção e reteste individuais aguardam conferência no caderno.

Registrar o intervalo entre revogação e recusa em /admin, o controle positivo e o reteste.

[Caderno da falha](../../caderno/falha-03-certificado-revogado.md)

Material local disponível · [ca/publica/etapas-03-04/raiz.crl](../../ca/publica/etapas-03-04/raiz.crl), [ca/publica/etapas-03-04/intermediaria.crl](../../ca/publica/etapas-03-04/intermediaria.crl), [ca/publica/etapas-03-04/descartavel.crt](../../ca/publica/etapas-03-04/descartavel.crt)

### 04 · Protocolos e cifras TLS

Demonstração, correção e reteste individuais aguardam conferência no caderno.

Vincular os relatórios comparativos do testssl.sh e a negociação após restaurar a política segura.

[Caderno da falha](../../caderno/falha-04-tls-legado.md)

Material local disponível · [servidor/nginx/nginx.conf](../../servidor/nginx/nginx.conf), [caderno/etapa-05-servidor-web.md](../../caderno/etapa-05-servidor-web.md)

### 05 · Segurança dos hashes

Demonstração, correção e reteste individuais aguardam conferência no caderno.

Registrar as medições comparativas supervisionadas e o resultado após a correção.

[Caderno da falha](../../caderno/falha-05-hashes-inseguros.md)

Material local disponível · [evidencias/benchmarks/argon2-20261210T070601Z-617e89.csv](../../evidencias/benchmarks/argon2-20261210T070601Z-617e89.csv), [evidencias/benchmarks/argon2-20261210T070601Z-617e89.json](../../evidencias/benchmarks/argon2-20261210T070601Z-617e89.json)

### 06 · Unicidade do nonce

Demonstração, correção e reteste individuais aguardam conferência no caderno.

Registrar a análise individual dos resultados do ensaio e a verificação após a correção.

[Caderno da falha](../../caderno/falha-06-nonce-reutilizado.md)

Material local disponível · [caderno/etapa-08-dados-em-repouso.md](../../caderno/etapa-08-dados-em-repouso.md), [docs/AUDITORIA.md](../../docs/AUDITORIA.md)

### 07 · Proteção de cookies e sessões

Demonstração, correção e reteste individuais aguardam conferência no caderno.

Registrar a observação supervisionada, os atributos no navegador com o valor oculto, a correção e o reteste.

[Caderno da falha](../../caderno/falha-07-sessao-insegura.md)

Material local disponível · [caderno/etapa-07-sessao.md](../../caderno/etapa-07-sessao.md), [docs/AUDITORIA.md](../../docs/AUDITORIA.md)

## Conclusão

As verificações acima cobrem a versão segura e os artefatos públicos. A validação acadêmica das sete experiências depende das evidências e conclusões pessoais de Anthony e Letícia. A incorporação de código gerado à entrega aguarda decisão do professor. [Declaração de uso de IA](../../docs/USO_DE_IA.md)
