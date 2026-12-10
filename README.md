# Banco Sertão — Secure Vault

> **Situação atual:** CAs emitidas e cadeia conferida. A conclusão individual das Etapas 1 e 2 aguarda os registros da dupla.

## Identificação

- **Projeto acadêmico:** Servidor Web Seguro e Laboratório de Falhas Controladas
- **Curso:** Engenharia da Computação
- **Aplicação:** Banco Sertão — Secure Vault
- **Equipe:** Anthony e Letícia
- **Ficha de configuração:** Ficha 03
- **Prazo de entrega:** 10/12/2026, às 18h

---

## Objetivo Acadêmico

Construir um servidor web HTTPS (exclusivamente TLS 1.3) apoiado por infraestrutura de chaves públicas (PKI) própria — CA raiz e CA intermediária com publicação de CRL e autenticação mútua (mTLS) na área administrativa — integrado a uma aplicação web de cofre seguro de arquivos com autenticação resistente a força bruta (Argon2id), proteção de sessão (cookies seguros com HMAC-SHA-256) e criptografia autenticada de dados em repouso (AEAD). Em seguida, provocar e analisar sete falhas controladas de segurança para compreender como cada proteção atua, como é detectada e como deve ser corrigida.

---

## Descrição da Aplicação Proposta

O **Banco Sertão — Secure Vault** será um cofre seguro de arquivos com identidade visual profissional inspirada em sistemas bancários (paleta sóbria em azul-marinho, branco e tons neutros, interface integralmente em português e dados 100% sintéticos). A aplicação permitirá cadastro/autenticação de usuários, sessão autenticada, envio e download cifrado de arquivos e acesso administrativo protegido por certificado de cliente (mTLS).

*(Nenhuma funcionalidade encontra-se implementada neste estágio.)*

---

## Configuração Obrigatória — Ficha 03

| Item | Parâmetro da Ficha 03 |
| :--- | :--- |
| **Domínio principal** | `app.banco-sertao.lab` |
| **SANs no certificado** | `app.banco-sertao.lab`; `*.app.banco-sertao.lab` (wildcard) |
| **Validade dos certificados** | Raiz: 20 anos · Intermediária: 10 anos · Servidor: 1 ano · Cliente: 90 dias |
| **Algoritmo das CAs** | ECDSA P-384 |
| **Algoritmo do servidor e cliente** | ECDSA P-384 |
| **Versão de TLS permitida** | Somente TLS 1.3 |
| **Curvas TLS** | `secp256r1`, `secp384r1` |
| **Suítes TLS** | `TLS_AES_128_GCM_SHA256`, `TLS_AES_256_GCM_SHA384` |
| **Meta de tempo do Argon2id** | `~300 ms` (no hardware da equipe) |
| **Memória do Argon2id** | `32–256 MiB` |
| **Paralelismo do Argon2id** | `1 thread` |

---

## Tecnologias Previstas

- **Orquestração:** Docker Compose
- **Servidor HTTPS / Proxy reverso:** Nginx
- **Backend:** Python + Flask
- **Frontend:** HTML + CSS
- **Banco de dados:** SQLite
- **PKI / Certificados / CRL:** OpenSSL
- **Hash de senhas:** Argon2id
- **Sessão:** Cookies seguros + HMAC-SHA-256
- **Criptografia de arquivos:** AES-GCM (AEAD) com DEK por arquivo e KEK externa
- **Auditoria e captura de tráfego:** `testssl.sh` e Wireshark

---

## Estrutura do Repositório

```text
banco-sertao-secure-vault/
├── referencias/       # Enunciado oficial do projeto (PDF)
├── ca/                # Configurações e templates da CA (sem chaves privadas versionadas)
├── servidor/          # Configurações do Nginx e proxy reverso
├── app/               # Código-fonte previsto da aplicação Flask, templates e estáticos
├── caderno/           # Caderno de laboratório (Etapas 01–08 e Falhas 01–07)
├── scripts/           # Scripts de apoio, benchmarks e verificação
├── falhas/            # Experimentos isolados das 7 falhas controladas
├── evidencias/        # Capturas, logs, benchmarks e resultados de testes revisados
├── docs/              # Requisitos, status, matriz de conformidade, diagnóstico e uso de IA
├── tests/             # Testes automatizados
├── AGENTS.md          # Guia de desenvolvimento para o Codex
├── README.md          # Este arquivo
└── .gitignore         # Proteção contra versionamento de segredos e artefatos sensíveis
```

---

## Arquitetura

A topologia, as dependências e as fronteiras de confiança estão em [Arquitetura do laboratório](docs/arquitetura/laboratorio.md).

A [hierarquia PKI](docs/diagramas/pki.md) identifica as duas autoridades, a guarda das chaves e os pontos de distribuição das futuras CRLs. Os certificados públicos estão em `ca/publica/`.

## Instalação

Consulte a atualização da Execução 01 no [diagnóstico](docs/DIAGNOSTICO_AMBIENTE.md) e o [cronograma de oito horas](docs/planejamento/oito-horas.md).

## Execução

*Seção reservada. Será preenchida após a conclusão da infraestrutura Docker e da aplicação.*

## Segurança

*Seção reservada. Documentará o modelo de PKI, mTLS, CRL, política TLS 1.3, Argon2id, sessão HMAC e criptografia AEAD.*

## Experimentos (Falhas Controladas)

*Seção reservada. Consolidará os 7 experimentos descritos em `caderno/falha-01-*` a `caderno/falha-07-*`.*

## Evidências

*Seção reservada. Referenciará os artefatos revisados em `evidencias/` e as medições reais da equipe.*

## Apresentação

*Seção reservada. Referenciará os materiais em `docs/apresentacao/` e o roteiro para arguição em laboratório.*
