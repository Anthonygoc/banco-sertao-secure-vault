# AGENTS.md — Orientações Centrais para Desenvolvimento (Codex)

Este documento estabelece as regras, parâmetros técnicos e diretrizes obrigatórias para o desenvolvimento do projeto **Banco Sertão — Secure Vault**, a ser conduzido pelo Codex a partir deste workspace preparado.

---

## 1. Contexto Acadêmico

- **Disciplina / Projeto:** Projeto de Segurança de Dados — *Servidor Web Seguro e Laboratório de Falhas Controladas* (Engenharia da Computação).
- **Aplicação:** Banco Sertão — Secure Vault (cofre seguro de arquivos com identidade visual profissional inspirada em sistemas bancários, exclusivamente para fins acadêmicos e com dados 100% sintéticos).
- **Equipe:** Anthony e Letícia.
- **Ficha de configuração oficial:** Ficha 03.
- **Prazo de entrega:** 10/12/2026, às 18h.
- **Tempo disponível para desenvolvimento:** 8 horas.
- **Ambiente de desenvolvimento:** macOS com Docker (detalhes no arquivo `docs/DIAGNOSTICO_AMBIENTE.md`).
- **Entrega esperada:** Repositório GitHub bem documentado e ilustrativo, aplicação funcional e apresentação presencial com arguição em laboratório.
- **Documento oficial de referência:** `referencias/Projeto_Servidor_Web_Seguro-af68f169d1ae48888d223849584c6c31.pdf` (5 páginas).

---

## 2. Objetivos do Projeto

1. Construir um servidor web com HTTPS (exclusivamente TLS 1.3), autoridade certificadora (CA raiz + CA intermediária) própria, CRL publicada, autenticação mTLS para área administrativa (`/admin`), autenticação segura de usuários com Argon2id, tokens de sessão assinados com HMAC-SHA-256 em cookies protegidos e criptografia autenticada (AEAD) de arquivos em repouso com envelopes de chaves (DEK por arquivo cifrada por chave mestra fora do repositório).
2. Provocar e documentar, de forma controlada e isolada, as **7 falhas de segurança** previstas no enunciado, analisando como cada uma aparece, como é detectada e como é corrigida.
3. Registrar todas as etapas e falhas de maneira cronológica e verificável no diretório `caderno/`, com evidências reais executadas no ambiente da equipe.

---

## 3. Regras Obrigatórias e Inegociáveis

1. **Fonte oficial dos requisitos (PDF):** O documento original do professor em `referencias/` é a fonte única da verdade. **Não invente requisitos** nem substitua exigências por decisões próprias.
2. **Ordem estrita de desenvolvimento:** Siga exatamente a sequência das **8 etapas da Parte 1 (Construção)** e, somente após uma versão estável salva no Git, execute as **7 falhas da Parte 2 (Falhas controladas)** uma por vez:
   - Etapa 1: Ambiente e ficha
   - Etapa 2: CA (Raiz e Intermediária)
   - Etapa 3: Certificados (Servidor e Cliente mTLS)
   - Etapa 4: CRL
   - Etapa 5: Servidor web (HTTPS TLS 1.3 + HSTS + mTLS + CRL)
   - Etapa 6: Login (Argon2id calibrado no hardware da equipe)
   - Etapa 7: Sessão (Cookie seguro + HMAC-SHA-256 + `hmac.compare_digest`)
   - Etapa 8: Dados em repouso (DEK 256 bits por arquivo + AEAD + chave mestra externa)
   - Parte 2: Falhas 01 a 07, sempre no fluxo `hipótese escrita antes -> execução -> evidência -> correção -> reteste`.
3. **Validação por etapa:** Cada etapa **só termina quando a verificação correspondente passar**. Não avance para a etapa seguinte sem validar e registrar a anterior em `docs/STATUS.md`, `docs/MATRIZ_CONFORMIDADE.md` e `caderno/`.
4. **Proibição de alterar outros projetos:** Trabalhe exclusivamente dentro de `/Users/anthony/Documents/banco-sertao-secure-vault`. Nunca modifique outros projetos, diretórios pessoais ou configurações globais do macOS sem consentimento explícito da equipe (e atenção especial a eventuais testes de resolução de nomes locais para `app.banco-sertao.lab`).
5. **Proibição de expor segredos:** Nunca versione, imprima sem máscara ou registre no `caderno/`, `README.md` ou código-fonte: chaves privadas, senhas, arquivos `.p12`/`.pfx`, segredos de sessão (HMAC), chaves mestras (KEK) ou `.env`. Mascarar segredos em qualquer log ou evidência.
6. **Proibição de fabricar resultados ou evidências:** Nunca simule, invente ou preencha antecipadamente saídas de comandos, benchmarks do Argon2id, capturas do Wireshark, resultados do `testssl.sh`, datas, horários ou hipóteses dos alunos. Toda evidência deve vir de execução real no ambiente da equipe.
7. **Isolamento das falhas controladas:** Cada uma das 7 falhas deve ser provocada **uma por vez**, em cópia isolada do ambiente (branch Git específica ou contêiner/diretório isolado em `falhas/`), preservando o código principal estável e seguro.
8. **Proibição de criptografia própria:** Nunca implemente algoritmos criptográficos próprios. Utilize exclusivamente bibliotecas consolidadas: OpenSSL (ou `step-ca`), `cryptography` / `libsodium` / `argon2-cffi`, e `hmac` da biblioteca padrão.
9. **Dados 100% sintéticos:** Utilize exclusivamente usuários, arquivos e dados fictícios. Nunca utilize dados reais.
10. **Regras acadêmicas sobre IA e execução individual:**
    - A IA é permitida para dúvidas conceituais (e apoio), devendo ser declarada em `docs/USO_DE_IA.md` (e no relatório final) com os principais prompts e análise crítica de eventuais erros.
    - A IA **não gera evidências**: todas as evidências devem resultar de comandos efetivamente rodados nas máquinas da equipe.
    - **Execução individual obrigatória:** Ambos os integrantes (**Anthony e Letícia**) devem executar cada etapa e compreender e reproduzir as verificações e falhas para a arguição oral individual ao vivo. Não atribua automaticamente aos alunos ações que não tenham sido executadas por eles.

---

## 4. Configuração Obrigatória — Ficha 03 (Conferida com a Página 4 do PDF)

| Parâmetro | Valor Obrigatório (Ficha 03) |
| :--- | :--- |
| **Domínio principal** | `app.banco-sertao.lab` |
| **SANs no certificado do servidor** | `app.banco-sertao.lab`; `*.app.banco-sertao.lab` (wildcard de único nível; não cobre o domínio raiz) |
| **Validade — CA Raiz** | 20 anos |
| **Validade — CA Intermediária** | 10 anos |
| **Validade — Certificado do Servidor** | 1 ano |
| **Validade — Certificado de Cliente (mTLS)** | 90 dias |
| **Algoritmo de assinatura — CAs (Raiz e Intermediária)** | ECDSA P-384 |
| **Algoritmo de assinatura — Servidor e Cliente** | ECDSA P-384 |
| **Protocolo TLS permitido (configuração segura)** | Somente TLS 1.3 (`TLSv1.3`) |
| **Curvas / Grupos TLS** | `secp256r1`, `secp384r1` |
| **Suítes de cifra TLS 1.3** | `TLS_AES_128_GCM_SHA256`, `TLS_AES_256_GCM_SHA384` |
| **Meta de tempo do Argon2id** | `~300 ms` (no hardware da equipe) |
| **Memória do Argon2id** | `32–256 MiB` |
| **Paralelismo do Argon2id** | `1 thread` |

---

## 5. Arquitetura Inicialmente Prevista (A Validar Antes de Implementar)

- **Orquestração local:** Docker Compose.
- **Servidor HTTPS e proxy reverso:** Nginx (em contêiner Docker, com chaves em volume somente leitura).
- **Backend:** Python com Flask.
- **Frontend:** HTML e CSS (com JS mínimo apenas se estritamente necessário).
- **Persistência:** SQLite.
- **PKI / Certificados / CRL:** OpenSSL.
- **Hash de senhas:** Argon2id (`argon2-cffi`).
- **Sessão:** Cookie (`Secure`, `HttpOnly`, `SameSite`, expiração) + token assinado com HMAC-SHA-256 (chave em variável de ambiente) e verificação com `hmac.compare_digest`.
- **Dados em repouso:** DEK aleatória de 256 bits por arquivo + AES-GCM (nonce único por operação, gravando nonce, texto cifrado e tag) + DEK cifrada com chave mestra (KEK) fora do repositório.
- **Autenticação administrativa (`/admin`):** mTLS com certificado de cliente + verificação de CRL.
- **Análise e verificação:** `openssl`, `curl`, Wireshark (`tshark`) e `testssl.sh`.

> **Nota ao Codex:** Consulte `docs/DIAGNOSTICO_AMBIENTE.md` antes de iniciar. Há pontos importantes de ambiente no macOS Apple Silicon (ex.: Docker Desktop desligado no momento da preparação, ausência atual de `wireshark` e `testssl.sh` no host, `/usr/bin/openssl` sendo LibreSSL 3.3.6 enquanto `/opt/homebrew/bin/openssl` é OpenSSL 4.1.0, e Python 3.15.2 no host).

---

## 6. Padrão Visual Previsto para a Aplicação

- Interface profissional inspirada em sistemas bancários, com identidade visual própria para **Banco Sertão — Secure Vault**.
- Paleta sóbria: azul-marinho, branco e tons neutros.
- Tipografia moderna, layout responsivo e navegação intuitiva.
- Indicadores claros de segurança e mensagens de erro compreensíveis.
- **Proibições visuais:** sem elementos visuais genéricos ou excessivamente decorativos; sem setas triangulares e chevrons genéricos de expansão.
- **Idioma e dados:** interface integralmente em português; dados exclusivamente fictícios.
- O cuidado visual não deve comprometer o prazo (8 horas) nem os requisitos acadêmicos de segurança.

---

## 7. Estrutura de Diretórios do Workspace

```text
banco-sertao-secure-vault/
├── referencias/                  # PDF oficial do professor (preservado)
├── ca/
│   ├── configuracoes/            # Arquivos .cnf públicos de OpenSSL (sem chaves privadas)
│   └── templates/                # Templates de extensão / CSR
├── servidor/
│   ├── nginx/                    # Dockerfile e nginx.conf
│   └── configuracoes/            # Configurações públicas do servidor
├── app/
│   ├── templates/                # Templates HTML (Jinja2/Flask)
│   ├── static/
│   │   ├── css/
│   │   ├── js/
│   │   └── imagens/
│   └── services/                 # Módulos de negócio, Argon2id, HMAC, AEAD
├── caderno/                      # Caderno de laboratório (etapas 01-08 e falhas 01-07)
├── scripts/                      # Scripts auxiliares de automação, benchmark e testes
├── falhas/                       # Experimentos isolados das 7 falhas controladas
│   ├── 01-certificado-invalido/
│   ├── 02-intermediaria-permissiva/
│   ├── 03-certificado-revogado/
│   ├── 04-tls-legado/
│   ├── 05-hashes-inseguros/
│   ├── 06-nonce-reutilizado/
│   └── 07-sessao-insegura/
├── evidencias/
│   ├── capturas/                 # Capturas revisadas (sem segredos)
│   ├── logs/                     # Saídas de validação revisadas
│   ├── benchmarks/               # Medições reais de Argon2id / dicionário
│   └── testes/                   # Relatórios testssl.sh / pytest / curl
├── docs/
│   ├── arquitetura/
│   ├── diagramas/
│   ├── apresentacao/
│   ├── planejamento/
│   ├── REQUISITOS.md
│   ├── STATUS.md
│   ├── MATRIZ_CONFORMIDADE.md
│   ├── DIAGNOSTICO_AMBIENTE.md
│   └── USO_DE_IA.md
├── tests/                        # Testes automatizados da aplicação e criptografia
├── AGENTS.md
├── README.md
└── .gitignore
```
