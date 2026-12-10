# Hierarquia PKI da Ficha 03

```mermaid
flowchart TD
    R["CA raiz · P-384 · 20 anos"] -->|assina| I["CA intermediária · P-384 · 10 anos · pathlen 0"]
    I --> S["Servidor · 0x1000 · serverAuth"]
    I --> A["Anthony · 0x1001 · clientAuth"]
    I --> L["Letícia · 0x1002 · clientAuth"]
    I --> D["Descartável · 0x1003 · revogado"]
    R -->|assina| RL["raiz.crl · 0x1000"]
    I -->|assina| IL["intermediaria.crl · 0x1001 · inclui 0x1003"]
    RL --> H["CDPs HTTP · app.banco-sertao.lab:8080/crl/"]
    IL --> H
    RL --> B["Bundle de CRLs em PEM"]
    IL --> B
    B --> N["Nginx · 8443 · autenticação de /admin"]
    S -->|folha e intermediária| N
```

O CDP da intermediária aponta para `raiz.crl`. As quatro folhas apontam para `intermediaria.crl`. A raiz é a âncora. As chaves das autoridades e dos clientes ficam fora do contêiner. A única chave privada montada no Nginx corresponde ao serial 0x1000. Consulte os [certificados e listas públicos da emissão](../../ca/publica/etapas-03-04/) e o [roteiro de operação](../../execucao-servidor-https.txt).

## Roteiro histórico da Etapa 2

1. Concluir e registrar as duas verificações pessoais da Etapa 1. Antes da primeira operação da Etapa 2, cada integrante registra sua própria hipótese, hora e autoria. Para uma reprodução independente, usar uma cópia nova do laboratório. Preservar a hierarquia escolhida para o servidor.
2. Projetar dois arquivos públicos de configuração em `ca/configuracoes/`, um por emissor. Usar os diretórios locais `ca/raiz/` e `ca/intermediaria/`, cada qual com `private/ca.key.pem`, `certs/ca.crt`, `csr/`, `newcerts/`, `crl/`, `index.txt`, `serial` e `crlnumber`. O índice registra emissões e revogações. Os dois contadores hexadecimais controlam, respectivamente, a próxima emissão e a próxima CRL de cada autoridade.
3. Antes de criar estado, conferir os caminhos com `git check-ignore -v --no-index`. Inicializar cada autoridade em diretório novo, com criação exclusiva, `umask 077`, diretórios privados em modo 700 e chaves em 600. Se o destino já existir ou uma emissão falhar, examinar o índice, o serial e os arquivos emitidos antes de retomar. Preservar o estado como conjunto e usar um operador escritor por vez.
4. No terminal interativo da equipe, usar a imagem ARM64 fixada no diagnóstico, sem rede e com montagem apenas dos diretórios necessários à operação. Na raiz, gerar chave EC em `secp384r1` com `openssl genpkey` e cifra de proteção AES-256-CBC. Digitar a senha exclusiva do laboratório no prompt oculto. Autoassinar com SHA-384 e CN `Banco Sertão Root CA`. Definir Basic Constraints crítica com CA:TRUE, Key Usage crítico com keyCertSign e cRLSign, e Subject Key Identifier (SKI).
5. Gerar a chave própria da intermediária e sua CSR com CN `Banco Sertão Intermediate CA`. Conferir a assinatura da CSR com `openssl req -verify -noout`. A raiz assina a CSR com `openssl ca`, SHA-384 e perfil de emissor explícito: Basic Constraints crítica com CA:TRUE e pathlen:0, Key Usage crítico com keyCertSign e cRLSign, SKI próprio e Authority Key Identifier (AKI) correspondente ao SKI da raiz. O emissor controla as extensões. Os SANs do domínio pertencem ao futuro certificado de servidor.
6. Usar datas UTC explícitas que cubram 20 e 10 anos civis, respectivamente. Comparar os campos notBefore e notAfter efetivamente emitidos com as datas previstas, considerando anos bissextos e o vencimento da emissora.
7. Planejar `http://app.banco-sertao.lab:8080/crl/raiz.crl` no certificado intermediário e `http://app.banco-sertao.lab:8080/crl/intermediaria.crl` nas futuras folhas. A raiz só precisa ficar acessível ao operador durante as operações de raiz. O futuro Nginx receberá cópias públicas da cadeia e CRLs e a chave própria do servidor. Conferir os mounts efetivos na etapa 5, inclusive a ausência de qualquer diretório pai que exponha as CAs.

## Como conferir o resultado

A partir da raiz do projeto, dentro do ambiente OpenSSL 3.x da equipe, inspecionar os dois certificados públicos e verificar a cadeia com uma única âncora:

```sh
openssl x509 -in ca/raiz/certs/ca.crt -noout -text
openssl x509 -in ca/intermediaria/certs/ca.crt -noout -text
openssl verify -x509_strict -check_ss_sig -show_chain -trusted ca/raiz/certs/ca.crt ca/intermediaria/certs/ca.crt
```

Conferir curva, assinatura, período, emissor, sujeito, criticidade, usos, SKI e AKI. Na intermediária conferir também o limite de caminho e a URL da CRL. Para comparar chave e certificado, extrair **apenas a chave pública** de cada origem (`openssl pkey -pubout` e `openssl x509 -pubkey -noout`), converter ambas para SubjectPublicKeyInfo em DER e comparar as impressões SHA-256 após verificar o sucesso de cada extração. Registrar apenas as impressões e o resultado. A conferência da cadeia isoladamente não comprova a correspondência com a chave privada guardada.

No caderno, cada integrante deve registrar comandos, resultados reais, evidências sanitizadas e conclusão. Antes do commit, conferir nomes e conteúdo do índice do Git. A aprovação requer inspeções, correspondência das chaves, validação estrita e verificação da guarda da raiz.
