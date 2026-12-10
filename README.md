# Banco Sertão — Secure Vault

**IFMT · Engenharia da Computação · Projeto de Segurança de Dados**

Anthony e Letícia · Ficha 03 · Entrega prevista em 10/12/2026 às 18h

O Banco Sertão é um cofre de arquivos sintéticos. O titular entra com sua conta para enviar e baixar documentos. O administrador usa um certificado pessoal para acessar uma área separada. O projeto permite demonstrar no laboratório o que acontece quando uma dessas proteções falha.

**Situação em 10/12/2026.** A candidata deriva diretamente do checkpoint seguro `20dea3f`. A preparação experimental permanece na branch `falha-01-certificado`. A central registrou **15/15 controles defensivos aprovados** na branch de ensaio, commit `7121e1b`. A Falha 01 tem evidência parcial. As Falhas 02–07 e os registros individuais permanecem pendentes. [Relatório final por requisito](docs/RELATORIO_FINAL.md) · [Roteiro presencial](docs/apresentacao/DEMONSTRACAO.md)

## Arquitetura e identidade

```mermaid
flowchart LR
    U["Navegador do laboratório"] -->|"HTTPS em 8443"| N["Nginx · TLS 1.3 e HSTS"]
    N -->|"rotas do cofre · rede interna"| F["Gunicorn e Flask"]
    F -->|"usuários, sessões e arquivos cifrados"| D[("SQLite em volume local")]
    N -->|"identidade mTLS validada"| A["Área administrativa"]
    U -->|"HTTP em 8080"| R["CRLs públicas no Nginx"]
```

```mermaid
flowchart TD
    R["CA raiz · 20 anos"] -->|"assina"| I["CA intermediária · 10 anos · pathLen 0"]
    I --> S["Servidor · serverAuth · 1 ano"]
    I --> C["Identidades pessoais · clientAuth · 90 dias"]
    R --> LR["CRL da raiz"]
    I --> LI["CRL da intermediária"]
```

**Ficha 03.** As CAs e as folhas usam ECDSA P-384. O certificado identifica `app.banco-sertao.lab` e `*.app.banco-sertao.lab`. O nome explícito cobre o domínio principal e o wildcard cobre um nível abaixo dele. O servidor aceita TLS 1.3 com os grupos `secp256r1` e `secp384r1` e as suítes `TLS_AES_128_GCM_SHA256` e `TLS_AES_256_GCM_SHA384`. O Nginx verifica o certificado de cliente e as CRLs para autorizar `/admin`. [Certificados públicos](ca/publica/) · [Configuração do Nginx](servidor/nginx/nginx.conf)

**Conta e sessão.** O formulário HTML/Jinja envia as credenciais por HTTPS. O Flask verifica o hash Argon2id com `argon2-cffi`. Cada cadastro recebe um salt aleatório. Após o login, a aplicação assina o token com HMAC-SHA-256 e envia o cookie `__Host-vault-session` com `Secure`, `HttpOnly`, `SameSite=Lax`, caminho raiz e validade de uma hora. A autorização verifica a assinatura com `hmac.compare_digest`, a expiração e o registro da sessão. Sair revoga a sessão. [Implementação](app/wsgi.py) · [Validação do token](app/services/sessao.py)

**Arquivos.** Cada upload recebe uma chave de dados (DEK) de 256 bits. A biblioteca `cryptography` usa AES-GCM para cifrar o arquivo e para proteger a DEK sob uma chave mestra (KEK), com nonces independentes. O SQLite guarda o conteúdo cifrado, o envelope, os nonces e as tags. No download, o servidor filtra pelo dono e valida a integridade antes de entregar bytes. Nome e tamanho do arquivo continuam legíveis como metadados. [Serviço do cofre](app/services/cofre.py)

## Instalação e execução local

O ambiente documentado usa macOS Apple Silicon, Docker Desktop com Compose, Git, Python 3 e OpenSSL do Homebrew. As bibliotecas da aplicação são instaladas pela imagem Docker. A central usa a biblioteca padrão do Python. [Ambiente e versões](docs/DIAGNOSTICO_AMBIENTE.md) · [Dependências](app/requirements.txt)

1. **Em um laboratório novo**, prepare a cópia local do repositório e abra o Docker Desktop no contexto local. Siga em ordem o [roteiro de criação das CAs](execucao-pratica-pki.txt) e o [roteiro de emissão e CRLs](execucao-certificados-crl.txt) para criar o material local. Na cópia nova e isolada, reserve as cópias públicas históricas de `ca/publica/` em outro diretório local antes de exportar sua cadeia, pois os roteiros de emissão preservam arquivos existentes. Eles descrevem as imagens ARM64, as montagens e a preparação do material privado local. Cada laboratório gera as próprias identidades. O Compose exige a imagem Nginx pelo digest declarado em [compose.yaml](compose.yaml) já no cache. O roteiro de PKI também usa uma imagem Python por digest. Para preparar o cache em uma máquina nova, use `docker pull --platform linux/arm64` para cada referência exata indicada nesses arquivos.
2. **Somente na instalação nova**, provisione `.vault-private/app.env` com `VAULT_HMAC_KEY` e `VAULT_KEK`, cada uma com 32 bytes aleatórios distintos em hexadecimal. O bloco abaixo cria o arquivo exclusivamente se ele ainda não existir, com acesso restrito ao titular. A instalação preparada da equipe reutiliza as chaves correspondentes ao seu volume.

   ```sh
   python3 - <<'PY'
   import os, secrets
   from pathlib import Path
   os.umask(0o077)
   pasta = Path(".vault-private")
   pasta.mkdir(mode=0o700, exist_ok=True)
   with (pasta / "app.env").open("x") as arquivo:
       for nome in ("VAULT_HMAC_KEY", "VAULT_KEK"):
           arquivo.write(f"{nome}={secrets.token_hex(32)}\n")
   PY
   ```

3. **Com PKI, CRLs e segredos preparados**, execute na raiz do projeto. No laboratório já em funcionamento, basta consultar `docker compose ps` e abrir a aplicação.

   ```sh
   docker compose config --quiet
   docker compose up -d --build app
   bash execucao-servidor-https.txt preparar
   docker compose up -d nginx
   docker compose ps
   ```

   Para retomar os serviços já provisionados no Mac da equipe, use `docker compose up -d --no-build --no-recreate --pull never app nginx`. Execute esse comando na raiz do workspace que contém as montagens privadas do laboratório.

4. No navegador de laboratório, use a resolução local aprovada do domínio para `127.0.0.1`, a confiança na raiz pública da instalação e a identidade pessoal do titular para mTLS. Acesse `https://app.banco-sertao.lab:8443/`, cadastre um usuário fictício, entre, envie um arquivo sintético de até 100 KiB, baixe-o e encerre a sessão. Abra `/admin` em uma nova conexão para demonstrar a autorização por certificado. A porta `9443` pertence ao ensaio isolado da Falha 01.

## Central de Testes

```sh
python3 scripts/central-testes.py
```

As opções **01–07** explicam os experimentos e exibem registros anteriores. **09** exibe o relatório histórico, identificado por data e commit, quando a versão consultada ainda não tem medições próprias. Novas consolidações são gravadas em `evidencias/falhas/relatorio-atual.md`. Para apresentar os resultados já obtidos, basta consultá-los. **08** inicia uma nova rodada defensiva e **10** confere o checkpoint. [Registros de execução](evidencias/falhas/automacao/)

## Resultados defensivos

Em ARM64, a dupla tem um conjunto de **12 combinações com 20 amostras por combinação**. A meta da ficha é aproximadamente 300 ms com 32–256 MiB e uma thread. O perfil escolhido foi **128 MiB, t=3, p=1**. As medianas foram **279,505 ms** para gerar o hash e **286,839 ms** para verificá-lo. São medições da função Argon2id. [Amostras CSV e resumo JSON](evidencias/benchmarks/) · [Hardware e tabela](caderno/etapa-06-login.md)

| Critérios aprovados | Resultado registrado |
|---|---|
| 1a, 1b | SANs, vigência, cadeia e finalidade válidos. Folha servida em 8443 idêntica à pública. |
| 2a, 3a | CAs com os usos previstos e intermediária com pathLen 0. Dois clientes aceitos offline e descartável recusado com erro 23. |
| 4a, 4b, 4c | Política TLS conforme a ficha, HTTPS com HSTS, início 200, admin sem certificado 403 e TLS 1.2 recusado. |
| 5a, 5b | Perfil do benchmark confirmado. Cadastro, autenticação e salts distintos passaram na suíte. |
| 6a, 6b | Fonte do cofre igual ao checkpoint. Integridade, isolamento e nonces da amostra passaram. |
| 7a, 7b | Fonte de sessão igual ao checkpoint. Cookie, autenticação, expiração e logout passaram. |
| 8a, 9a | Serviços app e nginx em execução. Checkpoint, ancestralidade e arquivos protegidos conferidos. |

[Execução completa com horários, comandos e resultados](evidencias/falhas/automacao/20261210T113217581314-e1bb3ef2.json)

## Matriz dos experimentos

| Falha | Evidência disponível | Demonstração individual pendente |
|---|---|---|
| 01 · Vencimento e SAN | A equipe relata recusa por curl/OpenSSL e alerta do Safari. A central identificou a folha vencida em 9443 às 11h33 de 10/12. [Observação](evidencias/falhas/observacoes/20261210T113306016308.md) | Identificar no Safari a folha do reteste, vincular os registros e completar a comparação do SAN e os retestes. |
| 02 · Restrições da intermediária | Extensões da cadeia segura conferidas. | Comparação entre clientes e reteste da cadeia corrigida. |
| 03 · Revogação | Erro 23 offline com CRLs públicas. | Medição do intervalo até a recusa em /admin e controle positivo. |
| 04 · TLS legado | Auditoria da configuração segura e recusa de TLS 1.2. | Comparação dos relatórios do ensaio e reteste após correção. |
| 05 · Hashes inseguros | Benchmark Argon2id e salts distintos. | Taxas comparativas dos três esquemas sintéticos e reteste. |
| 06 · Reutilização de nonce | Suíte segura verificou nonces da amostra e rejeição de adulteração. | Demonstração supervisionada da relação entre as duas mensagens e reteste. |
| 07 · Sessão sem proteção | Suíte segura verificou atributos e recusou sessão adulterada ou expirada. | Observação supervisionada, evidência sanitizada e reteste da sessão protegida. |

## Limitações e autoria

Os resultados descrevem o ambiente e o horário registrados. O scanner apontou serial curto e testes de retomada inconclusivos. O material privado fica sob guarda do laboratório. As entradas pessoais de Anthony e Letícia, a arguição e a decisão do professor sobre incorporar código assistido por IA seguem pendentes. A declaração identifica os pedidos feitos, os trechos de referência e os erros encontrados na revisão. [Auditoria](docs/AUDITORIA.md) · [Uso de IA](docs/USO_DE_IA.md)
