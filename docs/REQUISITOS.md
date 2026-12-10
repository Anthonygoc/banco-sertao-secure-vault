# Requisitos Oficiais do Projeto — Extraídos do PDF

**Documento de origem:** `referencias/Projeto_Servidor_Web_Seguro-af68f169d1ae48888d223849584c6c31.pdf` (5 páginas)  
**Ficha atribuída à equipe (Anthony e Letícia):** Ficha 03 (Página 4)

---

## 1. Requisitos Gerais e Regras do Enunciado (Páginas 1, 2 e 3)

| ID | Requisito (terminologia original) | Página |
| :--- | :--- | :--- |
| REQ-GER-01 | Projeto em duplas, laboratório isolado e dados 100% sintéticos. | Pág. 1 |
| REQ-GER-02 | Montar um servidor web com HTTPS (somente TLS 1.3) e autoridade certificadora (CA) própria. | Pág. 1 |
| REQ-GER-03 | Provocar 7 falhas de propósito para ver como cada uma aparece, como é detectada e como se corrige. | Pág. 1 |
| REQ-GER-04 | Toda decisão do relatório deve seguir a ficha de configuração atribuída à equipe (Ficha 03). | Pág. 1, Pág. 4 |
| REQ-GER-05 | Não criar algoritmos próprios (usar OpenSSL, `cryptography` ou `libsodium`). | Pág. 2 |
| REQ-GER-06 | O servidor aceita somente TLS 1.3, exceto na falha 4. | Pág. 2 |
| REQ-GER-07 | Injetar falhas apenas no ambiente da equipe. | Pág. 2 |
| REQ-GER-08 | Sem segredos no repositório e sem dados reais; as chaves do projeto não saem do laboratório. | Pág. 2 |
| REQ-GER-09 | Critérios das fichas: domínio principal sempre consta na lista de SANs; wildcard cobre um único nível de subdomínio e não cobre o próprio domínio; validade decrescente (raiz > intermediária > servidor > cliente), com servidor em no máximo 1 ano; Argon2id com no máximo 2 threads e memória >= 32 MiB. | Pág. 3 |

---

## 2. Requisitos de Construção — Parte 1 (Páginas 1 e 2)

As etapas devem ser executadas **em ordem**, pois cada uma depende da anterior. Uma etapa só termina quando a verificação passa.

### Etapa 1 — Ambiente e ficha (Página 1)
- **Finalidade:** Ter uma base organizada e saber o que a ficha exige antes de gerar qualquer chave, para não refazer trabalho.
- **Como desenvolver:**
  1. Criar o repositório Git com as pastas `ca/`, `servidor/`, `app/` e `caderno/`.
  2. Configurar o `.gitignore` para impedir que chaves e senhas sejam versionadas.
  3. Anotar no caderno os parâmetros da ficha.
- **Verificação:** `README` com a ficha; nenhuma chave no repositório.

### Etapa 2 — CA (Página 1)
- **Finalidade:** Criar a fonte de confiança do projeto. A raiz fica guardada e só assina a intermediária, que emite os certificados do dia a dia. Se a intermediária vazar, revoga-se só ela.
- **Como desenvolver:**
  1. Gerar a chave da raiz com o algoritmo da ficha (`ECDSA P-384`), protegida por senha.
  2. Criar o certificado autoassinado da raiz, com `CA:TRUE` e uso `keyCertSign` e `cRLSign` (validade: 20 anos).
  3. Gerar a chave da intermediária (`ECDSA P-384`) e uma CSR (pedido de certificado), e assiná-la com a raiz usando `pathlen:0`, para que ela não crie outras CAs (validade: 10 anos).
  4. Guardar a chave da raiz fora da pasta do servidor, como se estivesse offline. Usar OpenSSL ou `step-ca`.
- **Verificação:** `openssl x509 -text` mostra as extensões; `openssl verify` valida a intermediária.

### Etapa 3 — Certificados (Página 1)
- **Finalidade:** Dar identidade ao servidor (o cliente sabe que fala com o site certo) e ao administrador (mTLS: o servidor também sabe quem é o cliente).
- **Como desenvolver:**
  1. **Servidor:** gerar chave (`ECDSA P-384`) e CSR com os SANs da ficha (`app.banco-sertao.lab` e `*.app.banco-sertao.lab`) e assinar com a intermediária (`serverAuth`, validade: 1 ano).
  2. **Cliente:** gerar a chave (`ECDSA P-384`) na máquina do usuário, para que ela nunca trafegue; assinar a CSR (`clientAuth`, validade: 90 dias) e exportar em PKCS#12 com senha.
  3. Montar o arquivo de cadeia (certificado do servidor + intermediária), com as validades e os algoritmos da ficha.
- **Verificação:** `openssl verify` aceita a cadeia; os SANs conferem com a ficha.

### Etapa 4 — CRL (Página 1)
- **Finalidade:** Poder invalidar um certificado antes do vencimento, por exemplo o de um administrador desligado ou de uma chave vazada.
- **Como desenvolver:**
  1. Gerar a CRL (lista de certificados revogados) com a intermediária.
  2. Publicá-la por HTTP e incluir a URL na extensão `CRL Distribution Points` dos certificados.
  3. Testar com um certificado descartável revogado.
  4. Justificar no relatório o intervalo de atualização.
- **Verificação:** `openssl crl -text` lista o certificado revogado.

### Etapa 5 — Servidor web (Página 2)
- **Finalidade:** Servir o site por HTTPS aceitando exatamente o que a ficha permite, e proteger a área administrativa com mTLS.
- **Como desenvolver:**
  1. Rodar Nginx ou Caddy em Docker, com chaves em volume somente leitura.
  2. Aceitar somente TLS 1.3 (`ssl_protocols TLSv1.3`), com as curvas (`ssl_ecdh_curve`: `secp256r1`, `secp384r1`) e suítes (`ssl_conf_command Ciphersuites`: `TLS_AES_128_GCM_SHA256`, `TLS_AES_256_GCM_SHA384`) da ficha.
  3. Ativar HSTS, que obriga o navegador a usar HTTPS.
  4. Exigir certificado de cliente em `/admin` e consultar a CRL.
  5. Instalar a raiz no navegador do lab, sem desativar verificações.
- **Verificação:** `s_client` mostra TLS 1.3; `-tls1_2` é recusado; `testssl.sh` sem desvios da ficha.

### Etapa 6 — Login (Página 2)
- **Finalidade:** Guardar senhas de modo que o vazamento do banco não permita descobri-las: o Argon2id torna cada tentativa lenta e cara para o atacante.
- **Como desenvolver:**
  1. Criar uma app mínima (Flask, FastAPI ou Express) com cadastro e login, usando biblioteca consolidada (ex.: `argon2-cffi`).
  2. Escrever um script que meça 20 ou mais execuções de combinações de `t` (iterações), `m` (memória, 32–256 MiB) e `p` (paralelismo: 1 thread) dentro do limite da ficha, e escolher a mais próxima da meta (`~300 ms`).
  3. Usar salt aleatório e guardar os parâmetros junto com o hash.
  4. Registrar no caderno a tabela de medições e o hardware.
- **Verificação:** O login leva o tempo-alvo; a mesma senha gera hashes diferentes.

### Etapa 7 — Sessão (Página 2)
- **Finalidade:** Impedir que o cookie seja roubado ou o token alterado sem que o servidor perceba.
- **Como desenvolver:**
  1. Definir o cookie com `Secure` (só HTTPS), `HttpOnly` (JavaScript não lê) e `SameSite` (limita o envio entre sites), com expiração.
  2. Criar o token com usuário e expiração, assinado com HMAC-SHA-256, com a chave em variável de ambiente.
  3. Comparar assinaturas em tempo constante (`hmac.compare_digest`), para não vazar informação pelo tempo de resposta.
- **Verificação:** Um token alterado é rejeitado; os atributos do cookie aparecem no navegador.

### Etapa 8 — Dados em repouso (Página 2)
- **Finalidade:** Garantir que quem obtiver o disco do servidor não consiga ler nem alterar os arquivos sem ser detectado.
- **Como desenvolver:**
  1. A cada upload, gerar uma chave aleatória de 256 bits (DEK) só para aquele arquivo.
  2. Cifrar com AEAD (AES-GCM ou ChaCha20-Poly1305), com nonce novo a cada operação; gravar nonce, texto cifrado e tag.
  3. Cifrar a DEK com uma chave mestra mantida fora do repositório.
  4. No download, verificar a tag antes de entregar qualquer byte.
- **Verificação:** Um byte alterado faz o download falhar; o conteúdo em disco é ilegível.

---

## 3. Requisitos de Falhas Controladas — Parte 2 (Página 2)

Com uma versão estável salva no Git, provocar as falhas **uma por vez**, em cópia do ambiente (branch ou contêiner). Em cada uma seguir: **hipótese escrita antes → execução → evidência → correção → reteste**.

| # | Falha | Como injetar | Evidência esperada | Página |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Certificado expirado ou SAN errado | Emitir certificado com datas vencidas e outro com SAN diferente do domínio acessado | Erro em `curl`, navegador e `s_client`, com mensagens diferentes | Pág. 2 |
| 2 | Intermediária sem `pathLen` e `keyUsage` | Criar outra intermediária sem restrições e emitir por ela o certificado do servidor | Clientes diferentes validam de formas diferentes | Pág. 2 |
| 3 | Certificado de cliente revogado | Revogar o certificado do administrador, gerar nova CRL e recarregar o servidor | `/admin` rejeitado; tempo entre revogar e rejeitar | Pág. 2 |
| 4 | Versões antigas de TLS ou suítes fracas | Permitir TLS 1.0, 1.1 e 1.2 com suítes CBC | `testssl.sh` antes e depois; volta a recusar tudo abaixo do 1.3 | Pág. 2 |
| 5 | Hashes MD5 ou SHA-256 sem sal | Base sintética com senhas em MD5, SHA-256 sem sal e Argon2id | Script próprio de dicionário: tentativas por segundo em cada esquema | Pág. 2 |
| 6 | Nonce reutilizado no AEAD | Fixar o nonce no código e cifrar dois textos conhecidos | XOR dos cifrados = XOR dos textos claros | Pág. 2 |
| 7 | Cookie ou token desprotegido | Remover `Secure` e `HttpOnly`, servir por HTTP e emitir token sem HMAC | Cookie visível no Wireshark; token alterado aceito sem HMAC e rejeitado com HMAC | Pág. 2 |

---

## 4. Requisitos de Documentação e Caderno de Laboratório (Páginas 1 e 2)

| ID | Requisito | Página |
| :--- | :--- | :--- |
| REQ-DOC-01 | Manter caderno de laboratório cronológico na pasta `caderno/` do repositório (um arquivo Markdown por etapa ou falha). | Pág. 1 |
| REQ-DOC-02 | Cada entrada do caderno deve conter: identificação (etapa, data, hora e autor); hipótese escrita antes de executar; comandos exatos; evidência (saída ou captura); conclusão (a hipótese se confirmou? por quê?); e, nas falhas, correção e reteste. | Pág. 1 |
| REQ-DOC-03 | Nunca registrar chaves privadas ou senhas no caderno ou repositório: mascará-las sempre. | Pág. 1 |
| REQ-DOC-04 | Justificar no relatório o intervalo de atualização da CRL (Etapa 4). | Pág. 1 |
| REQ-DOC-05 | Registrar no caderno a tabela de medições (20 ou mais execuções de combinações de `t`, `m`, `p`) do Argon2id e o hardware utilizado (Etapa 6). | Pág. 2 |
| REQ-DOC-06 | Declarar no relatório o uso de IA para dúvidas conceituais, incluindo os principais prompts e uma análise crítica de onde a IA errou. | Pág. 2 |
| REQ-DOC-07 | Referências bibliográficas e normativas citadas no enunciado: Ristić (*Bulletproof TLS and PKI*), Aumasson (*Serious Cryptography*), RFC 5280, RFC 8446, RFC 9106, Mozilla Server Side TLS e NIST SP 800-52 Rev. 2. | Pág. 2 |

---

## 5. Requisitos de Arguição Oral e Uso de IA (Página 2)

| ID | Requisito | Página |
| :--- | :--- | :--- |
| REQ-ARG-01 | **Arguição presencial ao vivo:** cada aluno executa tarefas ao vivo no ambiente da equipe (exemplos no enunciado: reintroduzir a falha 2 e mostrar qual cliente a aceita; mudar a memória do Argon2id e prever o efeito antes de medir; recuperar o XOR de duas mensagens cifradas com o mesmo nonce; ou revogar um certificado e medir o tempo até a rejeição). | Pág. 2 |
| REQ-ARG-02 | **Execução individual:** todos os integrantes da dupla devem ter executado cada etapa. | Pág. 2 |
| REQ-ARG-03 | **Ajuste individual de nota:** a nota da arguição ajusta individualmente a nota coletiva dos demais itens. | Pág. 2 |
| REQ-IA-01 | **Uso de IA:** permitida para dúvidas conceituais, se declarada no relatório com os principais prompts e análise crítica de onde errou. | Pág. 2 |
| REQ-IA-02 | **Evidências genuínas:** a IA não gera as evidências, que dependem de comandos rodados nas máquinas da equipe. | Pág. 2 |
