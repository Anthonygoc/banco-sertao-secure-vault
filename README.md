<div align="center">
  <img src="evidencias/testes/2026-12-11/capturas/marca-ifmt.png" alt="Identidade visual do IFMT" width="260">
  <h1>Banco Sertão — Secure Vault</h1>
  <p><strong>Servidor Web Seguro e Laboratório de Falhas Controladas</strong></p>
  <p>IFMT · Engenharia da Computação · Anthony e Letícia · Ficha 03</p>
  <p><code>TLS 1.3</code> · <code>mTLS</code> · <code>Argon2id</code> · <code>HMAC-SHA-256</code> · <code>AES-256-GCM</code></p>
  <p><a href="#demonstração-visual">Demonstração</a> · <a href="#resultados-da-validação">Resultados</a> · <a href="#instalação-e-execução-local">Execução</a> · <a href="#matriz-dos-experimentos">Laboratório</a></p>
</div>

---

## Sobre o projeto

Um cofre digital acadêmico que demonstra segurança em diferentes camadas. Usuários cadastrados enviam e recuperam arquivos fictícios; a administração exige uma identidade digital reconhecida pelo servidor. O projeto utiliza uma PKI própria, conexão HTTPS, autenticação por senha, sessão autenticada e cifragem de arquivos em repouso.

| Aplicação | Validação | Ambiente |
| :--- | :--- | :--- |
| **Fluxo funcional demonstrado** | **15/15 controles defensivos** na bateria registrada em 10/12/2026 | Docker ARM64, Mac M5 |
| Cadastro, login, cofre e logout | Commit testado: `c00e083` | Laboratório local; dados sintéticos |
| **Rodada manual de 11/12/2026** | **7 experimentos formais ainda não integralmente comprovados** | Equipe Anthony e Letícia |

> A bateria automatizada de 15/15 pertence ao commit indicado. A versão de referência da rodada manual, `1ba6d15`, incorporou esse registro. A rodada de 11/12 é uma verificação manual complementar, não uma nova bateria de 15 testes. O enunciado exige demonstrações individuais; o uso do código assistido por IA aguarda decisão acadêmica.

## Demonstração visual

### 01 · Acesso ao sistema

O Safari exibiu HTTP 400. O log fornecido por Anthony registrou o erro 12 do OpenSSL, que identifica a expiração das CRLs. Após renovar as listas, Anthony voltou a visualizar o login.

![Safari com HTTP 400 antes da renovação](evidencias/testes/2026-12-11/capturas/01-erro-crl-expirada.png)


<img src="evidencias/testes/2026-12-11/capturas/02-login-restaurado.png" alt="Tela de login no Safari após renovação das CRLs" width="850">

*Login no Safari após a recuperação da infraestrutura de revogação.*

### 02 · Administração protegida por certificado

<img src="evidencias/testes/2026-12-11/capturas/04-administracao-mtls.png" alt="Área administrativa autenticada por certificado" width="850">

A tabela reproduz as respostas de terminal fornecidas por Anthony. A captura mostra o acesso administrativo no Safari.

| Identidade apresentada | Resposta observada | Decisão |
| :--- | :---: | :--- |
| Nenhum certificado | HTTP **403** | Acesso negado |
| Anthony Admin | HTTP **200** | Acesso permitido |
| Cliente descartável revogado | HTTP **400** | Acesso negado; erro OpenSSL 23 no log |

### 03 · Cofre de arquivos

<table>
<tr><td width="50%"><strong>Sessão autenticada</strong><br><img src="evidencias/testes/2026-12-11/capturas/05-cofre-autenticado.png" alt="Cofre autenticado antes do upload"></td><td width="50%"><strong>Upload realizado</strong><br><img src="evidencias/testes/2026-12-11/capturas/06-upload-cifrado.png" alt="Arquivo recebido e cifrado"></td></tr>
</table>

O arquivo sintético `teste-cofre.txt`, de 50 bytes, foi enviado e recuperado. A comparação do SHA-256 confirmou a igualdade do conteúdo original e do download.

<img src="evidencias/testes/2026-12-11/capturas/07-integridade-sha256.png" alt="Comparação dos hashes SHA-256" width="100%">

A comparação comprova a recuperação dos mesmos bytes. As verificações de cifragem em repouso estão no caderno da Etapa 08.

![Saída do Compose durante o reinício do serviço app](evidencias/testes/2026-12-11/capturas/08-reinicio-flask.png)

O Compose mostra o contêiner em reinício. Segundo Anthony, a captura seguinte foi feita após atualizar o navegador. O arquivo continuou listado. O logout foi confirmado pelo operador, sem captura específica.

<img src="evidencias/testes/2026-12-11/capturas/09-persistencia-cofre.png" alt="Cofre após reinício, arquivo ainda disponível" width="850">

> Os prints do Brave foram mantidos com o aviso “Não seguro” visível. Eles comprovam os fluxos da aplicação, mas não comprovam a confiança TLS do Brave. O Safari exibiu a área administrativa; a confiança do Brave deve ser verificada antes de utilizá-lo na apresentação. Nenhum dado real foi utilizado.

### 04 · Central de Testes

<img src="evidencias/testes/2026-12-11/capturas/03-central-de-testes.png" alt="Central com resultados históricos e pendências" width="850">

Menu em português, consulta dos sete temas de segurança e histórico dos resultados. O painel diferencia os resultados de execuções anteriores dos registros do commit atual.

## Resultados da validação

Em 11/12, as saídas fornecidas por Anthony registraram HTTP 200 na página pública e nos dois pontos de distribuição das CRLs. O cabeçalho HSTS exibiu `max-age=15552000` (180 dias). As capturas documentam a sessão, o envio e a comparação dos hashes. Anthony relatou o cadastro e o logout. [Registro completo, transcrições e limitações](evidencias/testes/2026-12-11/README.md)

**Histórico de 10/12/2026.** O ciclo defensivo foi documentado sobre `ba98af0`, cujo pai é o checkpoint seguro `20dea3f`. A preparação experimental permanece na branch `falha-01-certificado`. A Central registrou **15/15 controles defensivos aprovados** na `main`, commit `c00e083`, e na execução anterior da branch de ensaio, commit `7121e1b`. A Falha 01 tem evidência parcial. As Falhas 02–07 e os registros individuais permanecem pendentes. [Relatório final por requisito](docs/RELATORIO_FINAL.md) · [Roteiro presencial](docs/apresentacao/DEMONSTRACAO.md)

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

Para estudar o código, os diagramas e os resultados, basta clonar o repositório. As chaves privadas das CAs, do servidor e dos clientes não acompanham o clone. Os certificados e as CRLs de `ca/publica/` documentam a instalação original.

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

Para a apresentação, use `python3 scripts/central-testes.py --consulta`. Nesse modo, 08 e 10 mostram os critérios e 09 exibe o relatório em leitura. Use 1–10 ou 01–09 e pressione Enter. Use 0 ou 00 para sair. A tela inicial identifica a última execução, a última bateria completa e as verificações do commit aberto.

A versão em texto funciona com a biblioteca padrão. Para habilitar os painéis Rich em um ambiente Python local, execute na raiz desta cópia:

```sh
python3 -m venv tmp/central-ui
tmp/central-ui/bin/python -m pip install rich
tmp/central-ui/bin/python scripts/central-testes.py --consulta
```

As opções **01–07** explicam os experimentos e exibem registros anteriores. **09** exibe o relatório histórico, identificado por data e commit, quando a versão consultada ainda não tem medições próprias. Novas consolidações são gravadas em `evidencias/falhas/relatorio-atual.md`. Para apresentar os resultados já obtidos, basta consultá-los. No modo normal, **08** inicia uma nova rodada defensiva e **10** confere o checkpoint. [Registros de execução](evidencias/falhas/automacao/)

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

[Execução completa na main validada](evidencias/falhas/automacao/20261210T125752335040-5f897e6d.json) · [Execução anterior na branch de ensaio](evidencias/falhas/automacao/20261210T113217581314-e1bb3ef2.json)

## Matriz dos experimentos

| Falha | Evidência disponível | Demonstração individual pendente |
|---|---|---|
| 01 · Validade e identidade | **Comprovado.** curl 8.23 e OpenSSL aceitaram a folha válida, recusaram a expirada e a de SAN divergente e voltaram a aceitar a válida. OpenSSL distinguiu erros 10 e 62. O curl do macOS retornou 4 antes do handshake com as opções solicitadas. [Registro](evidencias/falhas/ciclo/01.md) | **Parcialmente comprovado.** No Safari, observar vencimento e SAN em conexões novas. Após cada correção, correlacionar domínio, porta, horário e impressão SHA-256 da folha exibida com a folha válida. Vincular as observações de cada titular. |
| 02 · Restrições da intermediária | **Comprovado.** As duas intermediárias disponíveis têm CA:TRUE, pathlen:0 e usos críticos de assinatura de certificados e CRLs. Ambas as cadeias válidas passaram em modo comum e estrito. A raiz de ensaio explicita pathlen:1 e a raiz principal não declara esse limite. [Registro](evidencias/falhas/ciclo/02.md) | **Pendente de demonstração supervisionada.** Comparar clientes diante de uma intermediária permissiva no ensaio supervisionado e retestar a cadeia restrita. Os artefatos disponíveis não incluem essa intermediária. |
| 03 · Revogação | **Comprovado.** As duas CRLs públicas tiveram assinatura confirmada. Com verificação de toda a cadeia e finalidade clientAuth, Anthony e Letícia passaram offline. O descartável foi recusado com erro 23. [Registro](evidencias/falhas/ciclo/03.md) | **Pendente de demonstração supervisionada.** Cronometrar a revogação até a recusa em /admin, registrar a atualização da lista e o acesso de controle com identidade autorizada. |
| 04 · Política TLS | **Comprovado.** As quatro combinações AES-GCM e P-256/P-384 negociaram TLS 1.3. O servidor recusou TLS 1.0–1.2, oferta exclusiva de ChaCha20 e grupo exclusivo X25519. O scanner arquivado apontou serial de dois bytes e retomada por ID/ticket inconclusiva. [Registro](evidencias/falhas/ciclo/04.md) | **Pendente de demonstração supervisionada.** Comparar os relatórios do ambiente isolado com perfil legado e após a correção. |
| 05 · Custo dos hashes | **Comprovado.** Medianas por operação em lotes sintéticos: MD5 538,0 ns e SHA-256 525,5 ns. As 480 medições históricas de Argon2id incluem 240 hashes e 240 verificações. No perfil 128 MiB, t=3, p=1, as medianas foram 279,505 e 286,839 ms. [Registro](evidencias/falhas/ciclo/05.md) | **Pendente de demonstração supervisionada.** Registrar individualmente as taxas comparativas do exercício supervisionado do PDF e o reteste. O microbenchmark mede o custo da função sobre uma entrada fixa. |
| 06 · Nonce e integridade | **Comprovado.** Em 256 arquivos sintéticos foram recuperadas 256 DEKs distintas de 256 bits, 256 nonces de dados e 256 de envelope distintos em cada conjunto. A suíte confirmou isolamento e rejeição de adulteração sem entrega dos bytes. [Registro](evidencias/falhas/ciclo/06.md) | **Pendente de demonstração supervisionada.** Concluir a demonstração supervisionada da relação entre as mensagens com nonce repetido e o reteste corrigido. |
| 07 · Proteção da sessão | **Comprovado.** A suíte Flask confirmou Secure, HttpOnly, SameSite=Lax e Max-Age, recusou tokens alterados e expirados e rejeitou o token após logout. Os valores de cookies, tokens e chaves ficaram em memória. [Registro](evidencias/falhas/ciclo/07.md) | **Pendente de demonstração supervisionada.** Documentar a observação supervisionada da sessão desprotegida e a comparação após a correção. Ocultar valores também na evidência pessoal do navegador. |

[Tabela de custos e método](evidencias/falhas/ciclo/05.md) · [Gráfico comparativo](evidencias/falhas/ciclo/hashes.svg)

## Limitações e autoria

Os resultados descrevem o ambiente e o horário registrados. O scanner apontou serial curto e testes de retomada inconclusivos. O material privado fica sob guarda do laboratório. As entradas pessoais de Anthony e Letícia, a arguição e a decisão do professor sobre incorporar código assistido por IA seguem pendentes. A declaração identifica os pedidos feitos, os trechos de referência e os erros encontrados na revisão. [Auditoria](docs/AUDITORIA.md) · [Uso de IA](docs/USO_DE_IA.md)

## Documentação

- [Relatório final](docs/RELATORIO_FINAL.md)
- [Roteiro de demonstração](docs/apresentacao/DEMONSTRACAO.md)
- [Matriz de conformidade](docs/MATRIZ_CONFORMIDADE.md)
- [Caderno de laboratório](caderno/)
- [Declaração de uso de IA](docs/USO_DE_IA.md)
- [Evidências manuais de 11/12/2026](evidencias/testes/2026-12-11/README.md)

---

<div align="center"><strong>Projeto acadêmico — IFMT</strong><br>Anthony e Letícia · Ficha 03<br>Ambiente local e dados exclusivamente fictícios.</div>
