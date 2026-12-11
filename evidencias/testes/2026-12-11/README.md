# Validação manual — 11 de dezembro de 2026

**Banco Sertão — Secure Vault | IFMT | Engenharia da Computação | Ficha 03**

**Operador:** Anthony (relato e capturas enviados na conversa).

**Ambiente:** MacBook Air, Docker, Nginx e Flask. Fuso America/Cuiaba (UTC−4).

**Versão de referência:** `1ba6d15`, exibida pela Central de Testes. Não foi coletada uma nova medição Git independente antes de cada teste.

## 1. Escopo e proveniência

Este registro consolida as saídas de terminal, as capturas e os relatos do operador. Não se trata de uma nova execução automatizada nem de uma reprodução de hipóteses prévias. Quando o horário não foi exibido, não foi inventado. Os arquivos de imagem foram recortados e/ou redimensionados para excluir áreas alheias ao laboratório. Consulte o [manifesto](manifesto-capturas.json) para a descrição de cada recorte.

A rodada demonstra o funcionamento atual dos controles seguros e do fluxo do cofre. Não substitui os sete experimentos de falhas, a execução individual de Letícia, nem a autorização acadêmica para o código assistido por IA. A elaboração deste registro e da proposta visual do README recebeu apoio de IA.

## 2. Incidente: expiração das listas de revogação

O Safari apresentou HTTP 400 com a mensagem `The SSL certificate error`.

![Erro HTTP 400](capturas/01-erro-crl-expirada.png)

O trecho relevante dos logs informa:

```text
2026/12/11 18:51:05 [info] ... client SSL certificate verify error: (12:CRL has expired) ... request: "GET / HTTP/1.1" ...
[11/Dec/2026:18:51:05 +0000] "GET / HTTP/1.1" 400 ...
```

A causa foi confirmada: CRLs expiradas. Anthony executou a renovação com o roteiro local já preparado, usando senhas somente em prompts privados. Não houve necessidade de reemitir a PKI ou apagar dados.

## 3. Renovação e reteste

Saídas fornecidas pelo operador, em UTC:

```text
verify OK
lastUpdate=Dec 11 18:56:38 2026 GMT
nextUpdate=Dec 12 18:56:38 2026 GMT
crlNumber=0x1001
verify OK
lastUpdate=Dec 11 18:56:50 2026 GMT
nextUpdate=Dec 12 18:56:50 2026 GMT
crlNumber=0x1002
ca/lab04/emissao/anthony.crt: OK
ca/lab04/emissao/leticia.crt: OK
error 23 at 0 depth lookup: certificate revoked
nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
nginx: configuration file /etc/nginx/nginx.conf test is successful
2026/12/11 18:57:36 [notice] ... signal process started
CRL HTTP conferida: raiz
CRL HTTP conferida: intermediaria
/ sem certificado: HTTP 200
/admin sem certificado: HTTP 403
anthony /admin: HTTP/1.1 200 OK
descartavel /admin: HTTP/1.1 400 Bad Request
... (23:certificate revoked) ...
```

| CRL | Número | Nova vigência em UTC | Vencimento em Cuiabá |
| :--- | :--- | :--- | :--- |
| Raiz | `0x1001` | 11/12 18:56:38 – 12/12 18:56:38 | 12/12/2026, 14:56:38 |
| Intermediária | `0x1002` | 11/12 18:56:50 – 12/12 18:56:50 | 12/12/2026, 14:56:50 |

As assinaturas passaram e os certificados autorizados permaneceram válidos na conferência offline; a revogação anterior permaneceu efetiva. Os horários acima comprovam uma renovação, não o intervalo da Falha 03 entre a revogação inicial de uma nova identidade e sua rejeição online.

![Login restaurado no Safari](capturas/02-login-restaurado.png)

## 4. HTTPS e controle administrativo

Anthony executou o roteiro existente na raiz do projeto e registrou:

```text
CDP raiz · HTTP 200
CDP intermediaria · HTTP 200
/ · HTTP 200
Strict-Transport-Security: max-age=15552000
/admin · HTTP 403
/admin/verificacao · HTTP 403
```

Com a identidade Anthony:

```text
/admin · HTTP 200
Strict-Transport-Security: max-age=15552000
```

Com a identidade descartável já revogada:

```text
/admin · HTTP 400
2026/12/11 19:03:08 ... client SSL certificate verify error: (23:certificate revoked) ... request: "GET /admin HTTP/1.1"
```

A área administrativa também foi exibida no Safari. A tela informa que o servidor autenticou o acesso por certificado de cliente. O certificado foi apresentado automaticamente pelo navegador na ocasião; a tela por si só não identifica seu titular, mas o teste explícito do Anthony retornou HTTP 200.

![Área administrativa](capturas/04-administracao-mtls.png)

**Conclusão:** as respostas observadas são compatíveis com a política de acesso administrativo, HSTS e revogação. O certificado de Letícia foi verificado offline nesta rodada; o teste online com sua identidade é uma evidência anterior, não uma execução pessoal nova da colega.

## 5. Cadastro, login e sessão

A captura do cofre mostra o usuário sintético “Usuário Demonstração”, a sessão autenticada e zero arquivos antes do envio. O operador realizou o cadastro e entrou na conta.

![Cofre autenticado](capturas/05-cofre-autenticado.png)

**Ressalva:** o Brave mostra “Não seguro”. Esta captura comprova acesso funcional à aplicação, não confiança TLS validada nesse navegador. O login e a administração também foram exibidos no Safari. Não se deve ignorar avisos de segurança nem utilizar dados reais.

## 6. Upload e download

Arquivo de demonstração: `teste-cofre.txt`, 50 bytes. A interface apresentou “Arquivo recebido e cifrado”, e o contador de arquivos passou para 1. Horário exibido pela aplicação: 11/12/2026 19:06:19 UTC (15:06:19 em Cuiabá).

![Upload realizado](capturas/06-upload-cifrado.png)

Após baixar o arquivo, o operador calculou os hashes do original e do recuperado:

```text
7d75c71ff0ae3d9a6f150587371f5842e0d829d2af29c81ac45bff2371339bd6  Desktop/teste-cofre.txt
7d75c71ff0ae3d9a6f150587371f5842e0d829d2af29c81ac45bff2371339bd6  Downloads/teste-cofre.txt
```

Os caminhos foram abreviados nesta transcrição. A captura conserva o resultado da comparação.

![Hashes iguais](capturas/07-integridade-sha256.png)

**Conclusão:** os hashes idênticos evidenciam que os bytes do arquivo recuperado correspondem aos do original. A cifragem AES-GCM é a proteção implementada e declarada pelo aplicativo; a comparação SHA-256 demonstra a recuperação íntegra, não é por si só uma prova de cifragem em repouso. A rejeição de conteúdo alterado e a unicidade de DEKs e nonces têm evidências defensivas anteriores.

## 7. Persistência após reinício

Segundo Anthony, o comando executado foi:

```bash
docker compose restart app
```

![Saída do Compose durante o reinício](capturas/08-reinicio-flask.png)

Após atualizar o navegador, o cofre continuou autenticado e o arquivo permanecia listado. O operador confirmou que a persistência funcionou.

![Arquivo disponível após reinício](capturas/09-persistencia-cofre.png)

A imagem confirma a presença do registro após reinício. Não foi fornecida uma nova comparação de hashes após esse reinício nesta rodada; a comparação anterior está na seção 6. O teste automatizado anterior de persistência e recuperação após reinício possui registro próprio.

## 8. Logout

O operador informou: “sim deu certo a persistencia E o logout tambem”. O resultado é registrado como confirmação do operador. Não foi enviada captura específica da página após sair ou do reteste da rota protegida nesta rodada.

## 9. Central de Testes e resultados históricos

![Central em modo de consulta](capturas/03-central-de-testes.png)

A captura distingue a execução de **15/15 controles defensivos**, concluída em 10/12/2026 às 12:57:52 UTC−4 no commit `c00e083`, do commit atual `1ba6d15`, sem nova bateria registrada no painel. Na captura, os experimentos integrais estão em 0/7 e os registros individuais em 0/14.

Registro histórico disponível no repositório: [bateria defensiva de 10/12](../../falhas/automacao/20261210T125752335040-5f897e6d.json).

## 10. Consolidação

| Controle | Evidência atual | Resultado |
| :--- | :--- | :--- |
| HTTPS e HSTS | Resposta HTTP 200 e cabeçalho de 180 dias | Observado |
| mTLS válido | HTTP 200 e tela administrativa | Observado |
| Revogado | HTTP 400, erro 23 | Observado |
| Cadastro | Conta sintética, relato | Relatado |
| Login | Cofre autenticado | Observado |
| Sessão | Indicador de sessão autenticada | Observado |
| Upload | Mensagem e arquivo listado | Observado |
| Download | Arquivo recuperado, hash comparado | Observado |
| Integridade SHA-256 | Dois hashes iguais | Observado |
| Persistência | Saída do Compose, tela e relato | Observado / relatado |
| Logout | Confirmação do operador | Relatado |

**Pendências:** confiança no Brave, comprovação acadêmica integral das sete falhas (Falha 01 parcial, 02–07 pendentes), registros individuais dos dois integrantes e decisão acadêmica sobre código assistido por IA. O prazo das CRLs requer renovação periódica. Não declarar a entrega como 100% aprovada com base apenas nesta rodada.
