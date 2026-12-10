# Hierarquia PKI da Ficha 03

**Execução 04:** raiz e intermediária emitidas e conferidas. Folhas e CRLs aguardam execução. As setas de assinatura ligam cada emissor ao certificado que ele assina.

```mermaid
flowchart TD
    subgraph R["Etapa 2 · guarda da raiz, offline simulada"]
        KR["Chave raiz cifrada"] -->|autoassina| RC["Banco Sertão Root CA · âncora"]
    end
    subgraph I["Etapa 2 · estado próprio da intermediária"]
        KI["Chave intermediária"] -->|assina a CSR| CSR["CSR da intermediária"]
        IC["Banco Sertão Intermediate CA · pathlen 0"]
    end
    RC -->|assina com a chave raiz| IC
    CSR -->|chave pública e identidade| IC
    IC -->|emite na etapa 3| S["Certificado do servidor · chave no servidor"]
    IC -->|emite na etapa 3| A["Certificados administrativos · chaves nos clientes"]
    IC -->|emite na etapa 3| D["Cliente descartável · revogação na etapa 4"]
    KR -.->|assina| RL["CRL da raiz · revogação da intermediária"]
    KI -.->|assina| IL["CRL da intermediária · revogação de folhas"]
    RL --> HTTP["Publicação futura de CRLs · porta 8080"]
    IL --> HTTP
```

## Roteiro da dupla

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
