# Auditoria técnica da versão integrada

Verificações automáticas executadas pelo Codex em 10/12/2026 no Mac da equipe. Os cadernos reservam os campos de hipótese, operador e conclusão para cada integrante.

| Controle | Procedimento e resultado observado |
| --- | --- |
| Calibração | Recalculadas as medianas do CSV e comparadas ao JSON, à configuração local e à do contêiner. Foram 12 combinações de 32 a 256 MiB, com 20 hashes e 20 verificações por combinação. Em ARM64, 128 MiB, t=3 e p=1 tiveram a mediana de hash mais próxima de 300 ms entre as combinações medidas. Hash 279,505 ms (−6,83%) e verificação 286,839 ms (−4,39%). O perfil PHC encontrado no volume em execução também foi Argon2id, m=131072 KiB, t=3, p=1. São tempos da função criptográfica. Tabela no caderno 06. |
| Cadastro e login | SQL parametrizado e e-mail único normalizado. Argon2id gera salt por hash e armazena os parâmetros na string PHC. Erro genérico e verificação com hash fictício para usuário ausente. O teste existente passou para cadastro, duplicidade, login e salts distintos. |
| Sessão | Cookie de sessão com prefixo __Host-, Path=/, Secure, HttpOnly, SameSite=Lax e Max-Age de 3600 s. HMAC-SHA-256 com compare_digest antes de interpretar o conteúdo. Validação de expiração e de sessão ativa no SQLite. CSRF vinculado ao token nos POSTs. Testes passaram para adulteração, expiração, CSRF, logout e rejeição após revogação. Expiração conferida também diretamente no validador. |
| Cofre | AES-GCM com DEK aleatória de 256 bits por arquivo e nonces aleatórios de 96 bits para dados e envelope. Dono, identificador e finalidade integram os dados autenticados. O download filtra por dono e valida as tags antes de entregar os bytes. A suíte confirmou isolamento, recuperação dos bytes e rejeição após alteração de um byte no banco descartável. Nome e tamanho são metadados legíveis. |
| Reinício real | Pela interface HTTPS, cadastro e login sintéticos, upload e download. Após docker compose restart app, mesmo ID de contêiner e mesmo volume banco-sertao-secure-vault_vault_app_data. StartedAt passou de 07:07:35 para 07:16:18 UTC. A sessão anterior baixou o arquivo idêntico. Logout, novo login e download também passaram. Uma conta de auditoria e um arquivo sintético ficaram no volume. |
| HTTPS | /, /login e /cadastro retornaram 200. /admin e /admin/verificacao retornaram 403 sem certificado. HSTS de 15.552.000 s verificado inclusive no 403. OpenSSL aceitou as quatro combinações das duas suítes AES-GCM da ficha com P-256/P-384 e confirmou a identidade. TLS 1.0–1.2, oferta exclusiva de ChaCha20 e oferta exclusiva de X25519 receberam alertas remotos. |
| Scanner | testssl.sh 3.2.5 após a integração, confiança na raiz do laboratório, cadeia e hostname OK. Somente TLS 1.3 e as duas suítes da ficha. Saída 2, advertência pelo serial de dois bytes e testes inconclusivos de retomada por ID e ticket. Relatório bruto local em tmp/etapa05/testssl.nGMOJEma/relatorio.log. |
| mTLS e CRL | Certificado serverAuth apresentado como cliente recebeu 400 e erro 26 no Nginx. OpenSSL aceitou offline Anthony e Letícia com clientAuth e CRLs, rejeitou 0x1003 com erro 23. Cada CDP retornou 200 e o DER idêntico à sua cópia pública, com assinatura válida. Próximas atualizações em 11/12 às 04:21:42 e 04:37:40 UTC, raiz e intermediária respectivamente. Bundle carregado no contêiner idêntico ao do host. Acesso positivo e recusa online do revogado constam do relato anterior da equipe. A repetição com as chaves cifradas exige seus operadores. |
| Segredos | HMAC e KEK entram por ambiente. A aplicação exige 32 bytes e valores diferentes. app.env tem modo 0600 sob diretório 0700 ignorado pelo Git. O arquivo está fisicamente dentro do workspace. Administradores do Docker têm acesso ao ambiente do processo. Chaves privadas das CAs e folhas e pacotes PKCS#12 inspecionados têm modo 0600. Todas as oito montagens do Nginx são somente leitura e excluem chaves de CA e de clientes. Flask roda com UID 10001, sem porta publicada. O banco tem modo 0644 dentro do volume privado da aplicação. |

A revisão dos 95 caminhos do índice e a varredura do conteúdo do índice e do histórico alcançável não encontraram as chaves HMAC/KEK locais, as chaves privadas ou os PKCS#12 inspecionados, cabeçalhos de chave privada nem bancos SQLite. O Git ignorou o arquivo de ambiente, os backups privados e o material privado das CAs e dos clientes. Os arquivos públicos .crt e .crl compõem o checkpoint.

Comandos de regressão repetíveis na raiz do projeto

```sh
docker compose exec -T app python smoke_test.py
bash execucao-servidor-https.txt transporte
bash execucao-servidor-https.txt volumes
bash execucao-servidor-https.txt http
bash execucao-servidor-https.txt cliente servidor
bash execucao-servidor-https.txt auditoria
```

## Conferência pessoal indispensável

1. Cada titular usa a própria identidade no navegador, verifica a cadeia e abre /admin. Em conexão nova, o operador da identidade descartável já revogada confere a recusa. No terminal, os blocos cliente anthony, cliente leticia e cliente descartavel do roteiro de HTTPS solicitam a senha em prompt privado. Correlacionar a recusa com erro 23 no servidor.
2. Cada integrante entra no cofre e confere no inspetor do navegador os atributos e a expiração do cookie de sessão, ocultando seu valor. Registra suas próprias execuções, hipóteses prévias e conclusões conforme o enunciado. As medições automáticas podem ser reproduzidas durante essa execução.
3. A dupla precisa obter do professor uma decisão sobre usar o código de referência gerado pelo ChatGPT na entrega. Registrar a resposta e declarar no relatório os prompts principais e os erros encontrados. O checkpoint local preserva o trabalho técnico.
