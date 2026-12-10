# Arquitetura do laboratório

A revisão da Execução 01 confirmou que a proposta comporta as oito etapas da construção. As versões das bases foram executadas em ARM64. O comportamento da aplicação e os controles abaixo serão verificados nas respectivas etapas.

| Componente | Decisão |
| --- | --- |
| Entrada | Docker Compose publica Nginx em `127.0.0.1:8443` para HTTPS. A porta `127.0.0.1:8080` serve a CRL pública por HTTP. Planejar o ponto de distribuição antes de assinar os certificados da etapa 3. |
| Transporte e administração | Usar o domínio, os SANs, TLS 1.3, os dois grupos e as duas suítes do README. Habilitar HSTS. Nginx solicita certificado opcional no handshake do host e só encaminha `/admin` e suas subrotas após validação bem-sucedida da cadeia e revogação. A política deve abranger o caminho exato e seus descendentes. |
| Fronteira de confiança | O backend Flask só recebe tráfego pela rede interna do Compose. Nginx substitui qualquer cabeçalho de identidade recebido do cliente. Chaves do servidor em montagem somente leitura. A raiz fica offline fora do servidor. Instalar a raiz no navegador do laboratório na etapa 5. |
| PKI | Reutilizar a base Python para a CLI OpenSSL 3.5 da distribuição. Gerar a chave mTLS na máquina do cliente. Manter o estado privado separado das configurações públicas. |
| Aplicação | Flask, templates HTML, CSS responsivo e JS mínimo. Telas em português para cadastro, login, dashboard, cofre, upload, download e administração. SQLite armazena usuários e metadados com vínculo de propriedade. |
| Senhas e sessões | Calibrar Argon2id no contêiner da aplicação com salt individual e parâmetros da Ficha 03. Token de usuário com expiração e HMAC-SHA-256, chave em variável de ambiente, verificação por compare_digest. Cookie Secure, HttpOnly, SameSite e com expiração. |
| Arquivos | A biblioteca cryptography aplica AES-256-GCM com uma DEK aleatória por arquivo. Guardar nonce, cifrado e tag. Proteger a DEK com KEK independente fora do repositório e nonce exclusivo sob essa KEK. Conferir titularidade e autenticar todo o conteúdo antes de entregar o primeiro byte. |

Para testes no host, usar a resolução pontual do cliente para o IP de loopback. O navegador precisará resolver o domínio do laboratório na etapa 5. As portas do backend e o SQLite ficam privados.
