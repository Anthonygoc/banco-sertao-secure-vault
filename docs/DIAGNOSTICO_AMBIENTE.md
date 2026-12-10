# Diagnóstico Técnico do Ambiente (macOS)

**Data da inspeção:** 09/12/2026 (inspeção somente leitura, sem instalação ou alteração de ferramentas)  
**Host avaliado:** Máquina de desenvolvimento da equipe (Anthony)

---

## 1. Hardware e Sistema Operacional

| Item | Valor Observado |
| :--- | :--- |
| **Modelo do computador** | MacBook Air (`Mac17,3` · `MDHE4LL/A`) |
| **Chip / Arquitetura** | Apple M5 (`arm64`) |
| **Versão do macOS** | macOS `26.5` (Build `25F71`) |
| **Núcleos de CPU** | `10` núcleos (`4 Super` + `6 Efficiency`) |
| **Memória RAM** | `16 GB` (`17.179.869.184` bytes) |
| **Espaço disponível em disco** | `22 GiB` disponíveis em `/System/Volumes/Data` (`460 GiB` totais, `394 GiB` usados, `95%` de ocupação) |

---

## 2. Ferramentas Disponíveis e Versões

| Ferramenta | Status | Caminho / Versão Observada | Observações |
| :--- | :---: | :--- | :--- |
| **Docker CLI** | Instalado | `/Applications/Docker.app/Contents/Resources/bin/docker` · `Docker version 29.8.0, build 88096ef` | Contexto ativo: `desktop-linux`. `/Applications/Docker.app` presente. |
| **Docker Compose** | Instalado | `Docker Compose version v5.5.1` | Plugin CLI ativo. |
| **Docker Engine (Daemon)** | **Inativo** | Erro ao conectar em `unix:///Users/anthony/.docker/run/docker.sock` | Docker Desktop não estava em execução no momento da inspeção. |
| **Recursos do Docker** | Não mensurável (daemon parado) | `~/Library/Group Containers/group.com.docker/settings-store.json` sem overrides explícitos de CPU/RAM/disco | Verificar `docker info` após iniciar o Docker Desktop. |
| **Git** | Instalado | `/usr/bin/git` · `git version 2.50.1 (Apple Git-155)` | Repositório ainda não inicializado neste projeto. |
| **GitHub CLI (`gh`)** | Instalado | `/opt/homebrew/bin/gh` · `gh version 2.97.0 (2026-07-31)` | — |
| **Autenticação `gh`** | Autenticado | Conta `Anthonygoc` via `keyring` (`https`, escopos `gist`, `read:org`, `repo`, `workflow`) | Credenciais/tokens omitidos intencionalmente. |
| **Python 3** | Instalado | `/opt/homebrew/bin/python3` (`Python 3.15.2`) e `/usr/bin/python3` (`Python 3.9.6`) | Binário `python` (sem `3`) ausente no `PATH`. |
| **OpenSSL** | Instalado (duas variantes) | `/opt/homebrew/bin/openssl` (`OpenSSL 4.1.0 23 Oct 2026`) e `/usr/bin/openssl` (`LibreSSL 3.3.6`) | Atenção à precedência de `PATH` entre Homebrew OpenSSL e LibreSSL do sistema. |
| **curl** | Instalado | `/usr/bin/curl` · `curl 8.7.1 (x86_64-apple-darwin25.0)` (`SecureTransport`, `LibreSSL/3.3.6`, `nghttp2/1.68.1`) | Não há `curl` do Homebrew instalado (`/opt/homebrew/opt/curl/bin/curl` ausente). |
| **Homebrew** | Instalado | `/opt/homebrew/bin/brew` · `Homebrew 7.0.18` | — |
| **Codex CLI** | Instalado | `codex-cli 0.174.0` | Disponível no terminal do usuário. |
| **Wireshark / `tshark`** | **Ausente** | Não encontrado em `PATH` nem em `/Applications/Wireshark.app` | Necessário para inspeção visual de tráfego (ex.: Falha 07). |
| **`testssl.sh`** | **Ausente** | Não encontrado no `PATH` nem em `/opt/homebrew/bin` | Necessário na Etapa 5 e na Falha 04 (pode ser instalado ou rodado via Docker). |
| **`step` / `step-ca`** | Ausente | Não encontrado no `PATH` | Opcional (OpenSSL já atende integralmente às etapas de PKI). |

---

## 3. Verificação de Portas (Somente Leitura)

Inspeção realizada via `lsof` e `nc -z` em `127.0.0.1` e `::1`:

| Porta | Status | Observação |
| :---: | :---: | :--- |
| **443** | Disponível | Nenhum listener local detectado. No macOS, portas `< 1024` são privilegiadas para processos diretos no host (no Docker Desktop costumam mapear normalmente quando não há conflito). |
| **8443** | Disponível | Nenhum listener local detectado. Excelente alternativa não privilegiada caso necessário. |
| **8080** | Disponível | Nenhum listener local detectado. Útil para publicação HTTP da CRL na Etapa 4 / redirecionamento HTTP→HTTPS na Etapa 5 / teste HTTP da Falha 07. |
| **8000** | Disponível | Nenhum listener local detectado. |

---

## 4. Incompatibilidades Potenciais e Recomendações para o Codex

1. **Docker Desktop desligado:** Antes de iniciar a Etapa 5 (ou qualquer teste em contêiner), a equipe precisa abrir o Docker Desktop e confirmar `docker info` ativo e saudável.
2. **Espaço em disco restrito (`22 GiB` livres / `95%` usado):** Evitar imagens Docker pesadas (preferir bases enxutas como `python:3.12-slim` / `nginx:alpine`) e limpar containers/imagens temporárias após uso.
3. **Arquitetura Apple Silicon (`arm64`):**
   - Garantir que todas as imagens Docker rodem nativamente em `linux/arm64` (sem `--platform linux/amd64` sob emulação QEMU/Rosetta), pois a emulação altera drasticamente o desempenho e invalidaria a calibração de `~300 ms` do Argon2id.
   - Registrar explicitamente no caderno (Etapa 6) se o benchmark do Argon2id foi executado no contêiner `linux/arm64` onde a aplicação roda em produção local.
4. **Conflito OpenSSL 4.1.0 vs LibreSSL 3.3.6:**
   - `/usr/bin/openssl` é `LibreSSL 3.3.6`, que difere do OpenSSL oficial em flags de TLS 1.3 (`-ciphersuites`, saída de `s_client` e geração/verificação de extensões X.509/CRL).
   - Os scripts devem invocar explicitamente `/opt/homebrew/bin/openssl` (ou executar os comandos OpenSSL dentro de um contêiner Linux com OpenSSL 3.x) e registrar a versão exata no caderno.
   - Nota adicional: o Homebrew possui `OpenSSL 4.1.0` — validar compatibilidade de sintaxe caso alguma flag tenha mudado em relação ao OpenSSL 3.x, ou padronizar via contêiner Linux se houver divergência.
5. **Comportamento do `/usr/bin/curl` no macOS:**
   - O `curl` nativo usa `SecureTransport` + `LibreSSL 3.3.6` (e roda em slice `x86_64`), podendo apresentar limitações ou mensagens específicas em testes de TLS 1.3 restrito a curvas/suítes específicas ou mTLS com `.p12`/ECDSA P-384.
   - Recomenda-se instalar `curl` via Homebrew (compilado com OpenSSL) ou executar testes paralelos a partir de um contêiner Linux (`curl` + OpenSSL), comparando clientes conforme pedido nas Falhas 01 e 02.
6. **Python `3.15.2` no host:**
   - Versão muito recente no Homebrew (`3.15.2`). Bibliotecas com extensões nativas (`argon2-cffi`, `cryptography`) podem não ter wheels pré-compiladas para Python 3.15 no host. Recomenda-se manter a aplicação e scripts de benchmark dentro do contêiner Docker com Python `3.12` ou `3.13` (ou criar `.venv` com versão compatível caso execute no host).
7. **Ferramentas ausentes (`testssl.sh` e Wireshark):**
   - `testssl.sh`: instalar via `brew install testssl` ou usar imagem Docker `drwetter/testssl.sh` na rede do Docker Compose para auditar o Nginx na Etapa 5 e na Falha 04.
   - Wireshark / `tshark`: instalar no macOS (ou capturar pacotes dentro da rede Docker com `tcpdump` em `.pcap` e analisar no Wireshark após instalação) para a Falha 07.
8. **Resolução local do domínio `app.banco-sertao.lab`:**
   - Não editar `/etc/hosts` sem autorização expressa da equipe. Para testes via CLI, preferir `curl --resolve app.banco-sertao.lab:443:127.0.0.1` e `openssl s_client -connect 127.0.0.1:443 -servername app.banco-sertao.lab`; para o navegador do laboratório, combinar com a equipe a configuração temporária de resolução local quando chegar à Etapa 5.

## Execução 01 · atualização de 09/12/2026, America/Cuiaba

O levantamento acima preserva a inspeção anterior. Os resultados abaixo são verificações técnicas automatizadas do Codex no Mac da equipe.

| Verificação | Resultado observado |
| --- | --- |
| Docker Desktop | Iniciado com `open -a Docker`. Contexto desktop-linux, Engine e CLI 29.8.0, Compose 5.5.1. Host arm64, Engine e contêineres aarch64. |
| Capacidade | 10 CPUs e 8.319.504.384 bytes de RAM (7,75 GiB) na VM. O overlay reportou 413,6 GiB disponíveis no sistema virtual. O volume de dados do Mac tinha **32 GiB livres** ao final da instalação. |
| Bases oficiais | `nginx:stable-alpine` executou Nginx 1.30.9 com OpenSSL 3.5.10 em runtime. `python:3.13-slim-trixie` executou Python 3.13.18 e a CLI OpenSSL 3.5.9. Ambas em linux/arm64, disponíveis no cache local. |
| Digests para reproduzir o ambiente | nginx@sha256:839a46320b970364a4b36235bc6460ebd59ef390e04aee23c55ade270301fc5c e python@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7 |
| Portas | Bind de 8443, 8080 e 8000 bem-sucedido em 127.0.0.1 e ::1. Na 443, nenhum listener apareceu no lsof, mas o bind sem privilégio foi negado. Reservar 8443 para HTTPS e 8080 para CRL no loopback IPv4. |
| testssl.sh | Uma instalação Homebrew 3.2.5. O comando de versão identificou OpenSSL 4.1.0 ARM64. Reutilizar o mesmo executável e versão nas comparações locais. |
| Wireshark | O cask oficial baixou o DMG 5.0.0, mas o instalador de pacotes exigiu sudo interativo. O agente copiou o app desse mesmo DMG para /Applications, validou a assinatura com codesign e executou tshark. O app está instalado diretamente, fora do inventário de casks instalados. |
| Captura | dumpcap enumerou lo0 e recusou abrir /dev/bpf0 por falta de permissão. No Wireshark, abrir **Wireshark → About Wireshark → Folders → macOS Extras**, abrir **Install ChmodBPF.pkg** e autenticar no instalador do macOS. Reabrir o Wireshark. Se necessário, encerrar a sessão do macOS e entrar novamente. |
| Git | Repositório inicializado no workspace em main. Check-ignore aprovou 19 caminhos privados e 10 públicos de exemplo, inclusive evidências revisadas. O PDF está preservado localmente. |

Comandos de conferência de ferramentas (sem alvo externo):

```sh
docker run --rm --pull=never --platform linux/arm64 python:3.13-slim-trixie openssl version
docker run --rm --pull=never --platform linux/arm64 nginx:stable-alpine nginx -V
OPENSSL=/opt/homebrew/bin/openssl testssl.sh --version
/Applications/Wireshark.app/Contents/MacOS/tshark --version
/Applications/Wireshark.app/Contents/MacOS/dumpcap -i lo0 -f 'tcp port 8443 and host 127.0.0.1' -a duration:1 -w /dev/null
```

Executar a PKI com o OpenSSL 3.5.9 da base Python fixada pelo digest. Nas auditorias futuras com o serviço em execução, usar o domínio da ficha e direcionar o testssl.sh ao loopback do laboratório. Nesta execução foram consultadas versões, sem varredura TLS.

Fontes dos pacotes e do procedimento de captura: [Nginx oficial](https://hub.docker.com/_/nginx), [Python oficial](https://hub.docker.com/_/python), [testssl no Homebrew](https://formulae.brew.sh/formula/testssl) e [manual do Wireshark para macOS](https://www.wireshark.org/docs/wsug_html_chunked/ChBuildInstallOSXInstall.html).
