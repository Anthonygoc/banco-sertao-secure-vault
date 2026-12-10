# Caderno de Laboratório — Etapa 03: Certificados (Servidor e Cliente mTLS)

> **Objetivo oficial (PDF, Pág. 1):** Dar identidade ao servidor (`ECDSA P-384`, 1 ano, `serverAuth`, SANs `app.banco-sertao.lab` e `*.app.banco-sertao.lab`) e ao administrador (`ECDSA P-384`, 90 dias, `clientAuth`, chave gerada na máquina do usuário, exportado em PKCS#12 com senha), além de montar a cadeia (servidor + intermediária).  
> **Verificação esperada:** `openssl verify` aceita a cadeia; os SANs conferem com a Ficha 03.  
> **Regra:** Nunca registre chaves privadas, arquivos `.p12` ou senhas reais; mascare-os sempre.

---

## 1. Identificação

- **Etapa:** 03 — Certificados
- **Data e hora:** `____/____/2026 às ____:____`
- **Responsável pela execução:** `[ ] Anthony   [ ] Letícia`

---

## 2. Hipótese Anterior à Execução

*(Escrever antes de executar os comandos.)*

---

## 3. Comandos Utilizados

```bash
# Registrar os comandos exatos executados
```

---

## 4. Resultados Observados

*(Descrever geração das chaves/CSRs, assinatura pela intermediária, montagem da cadeia e exportação PKCS#12.)*

---

## 5. Evidências

*(Incluir saídas de `openssl verify`, `openssl x509 -text` com SANs/validades/algoritmo e referência a arquivos em `evidencias/`, sem expor chaves ou senhas.)*

---

## 6. Conclusão

- **A hipótese se confirmou?** `( ) Sim   ( ) Não   ( ) Parcialmente`
- **Justificativa:** *(Explicar por quê.)*

---

## 7. Correção (quando aplicável)

*(Descrever desvios encontrados e correções aplicadas.)*

---

## 8. Reteste (quando aplicável)

*(Registrar comandos e resultados após correção.)*

### Consolidação técnica da Execução 07

A intermediária emitiu quatro folhas ECDSA P-384. A inspeção dos certificados públicos identificou os seguintes perfis e seriais hexadecimais.

| Titular | Serial | EKU | Validade |
| --- | --- | --- | --- |
| app.banco-sertao.lab | 1000 | serverAuth | 1 ano |
| Anthony | 1001 | clientAuth | 90 dias |
| Letícia | 1002 | clientAuth | 90 dias |
| Descartável | 1003 | clientAuth | 90 dias |

O servidor contém os SANs `app.banco-sertao.lab` e `*.app.banco-sertao.lab`. O fullchain contém a folha seguida da intermediária. A equipe informou que verificou os pares de chaves e inspecionou os pacotes PKCS#12. As folhas públicas para revisão estão em [ca/publica/etapas-03-04](../ca/publica/etapas-03-04/).

Anthony e Letícia ainda precisam identificar suas execuções, anexar as saídas revisadas de cadeia, SANs, EKU, comparação de chaves públicas e inspeção de PKCS#12 e registrar suas conclusões. Preservar a autoria original das hipóteses. Se faltou registro prévio, indicar a lacuna. O roteiro histórico abaixo envolve emissão e deve ficar fora da retomada da Etapa 5.

## Roteiro prático · executar após fechar a Etapa 2

Cada integrante registra sua hipótese antes dos comandos. Usar um único operador da intermediária por vez. Os blocos são procedimentos para execução manual. Em qualquer falha, parar e inspecionar os arquivos, o índice, o serial e o destino em `newcerts/` antes de retomar a partir da operação pendente. Nunca reiniciar o banco ou repetir uma assinatura já registrada.

### 1. macOS · preparar o terminal

Na raiz do projeto, usar a função abaixo em cada Mac participante. Ela executa o bloco recebido em **Bash dentro do Docker**, com terminal para senhas, sem rede e com permissões privadas. A pasta local de trabalho fica sob a regra Git `/ca/*`. Cada titular guarda a própria chave em seu Mac. Entre máquinas, transferir pessoalmente apenas a CSR e, na volta, certificados públicos. Na mesma máquina, as pastas por identidade separam os arquivos.

```zsh
IMG=python@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7
BASE="$PWD"
W="$BASE/ca/lab04"
umask 077
mkdir -p "$W"
pki() {
  local bloco="$1"
  shift
  docker --context desktop-linux run --rm -it --pull never --network none --platform linux/arm64 \
    --user "$(id -u):$(id -g)" "$@" "$IMG" bash -euo pipefail -c "umask 077
set -C
$bloco"
}
```

### 2. macOS do titular · gerar a chave e a CSR no Docker

Executar uma vez por identidade, escolhendo `ID=servidor`, `ID=anthony`, `ID=leticia` ou `ID=descartavel`. Usar o Mac do serviço para o servidor. Repetir o bloco com o ID apropriado no Mac de cada cliente. O primeiro `mkdir` exige destino novo. Para os clientes, escolher uma senha da chave no primeiro prompt e redigitá-la quando a CSR for criada. A chave do servidor fica em diretório privado, modo 600, para carregamento posterior pelo serviço.

```zsh
ID=servidor
mkdir -m 700 "$W/$ID" && pki '
case "$ID" in
  servidor) cn=app.banco-sertao.lab ;;
  anthony) cn="Anthony Admin" ;;
  leticia) cn="Leticia Admin" ;;
  descartavel) cn="Cliente Descartavel" ;;
  *) exit 1 ;;
esac
cifra=(-aes-256-cbc)
san=()
if [[ $ID == servidor ]]; then
  cifra=()
  san=(-addext "subjectAltName=DNS:app.banco-sertao.lab,DNS:*.app.banco-sertao.lab")
fi
openssl genpkey -algorithm EC -pkeyopt ec_paramgen_curve:secp384r1 "${cifra[@]}" -out chave.key
openssl req -new -sha384 -key chave.key -subj "/CN=$cn" "${san[@]}" -out "$ID.csr"
openssl req -in "$ID.csr" -verify -noout -text
' -e ID="$ID" -v "$W/$ID:/titular" -w /titular
```

Conferir a assinatura da CSR, CN, curva e, para o servidor, ambos os SANs. No Mac da CA, criar uma pasta nova com `mkdir -m 700 "$W/emissao"` e reunir nela somente as quatro CSRs. Para uma CSR gerada nesse mesmo Mac, usar `cp -n "$W/$ID/$ID.csr" "$W/emissao/"`. Em Macs distintos comparar também a impressão SHA-256 da CSR enviada e da recebida (`shasum -a 256 arquivo.csr`).

### 3. Mac da CA · conferir e assinar no Docker

No terminal com a função `pki`, executar o bloco abaixo uma vez por CSR, alterando `ID`. O emissor fixa as extensões. O OpenSSL pede a senha da **CA intermediária** e a confirmação interativa da emissão e do registro. Conferir identidade, datas e perfil antes de confirmar. O comando modifica o índice e o próximo serial pelos mecanismos normais da CA.

```zsh
ID=servidor
pki '
case "$ID" in
  servidor) cn=app.banco-sertao.lab; uso=serverAuth ;;
  anthony) cn="Anthony Admin"; uso=clientAuth ;;
  leticia) cn="Leticia Admin"; uso=clientAuth ;;
  descartavel) cn="Cliente Descartavel"; uso=clientAuth ;;
  *) exit 1 ;;
esac
test ! -e "$ID.crt"
openssl req -in "$ID.csr" -verify -noout
test "$(openssl req -in "$ID.csr" -noout -subject -nameopt RFC2253)" = "subject=CN=$cn"
openssl req -in "$ID.csr" -pubkey -noout | openssl pkey -pubin -text -noout | grep -Fx "ASN1 OID: secp384r1"
openssl verify -x509_strict -check_ss_sig -trusted /pub/raiz.crt /lab/ca/intermediaria/certs/ca.crt
cmp /pub/intermediaria.crt /lab/ca/intermediaria/certs/ca.crt || {
  test "$(openssl x509 -in /pub/intermediaria.crt -noout -fingerprint -sha256)" = "$(openssl x509 -in /lab/ca/intermediaria/certs/ca.crt -noout -fingerprint -sha256)"
}
cat > /tmp/folha.cnf <<EXT
[folha]
basicConstraints=critical,CA:FALSE
keyUsage=critical,digitalSignature
extendedKeyUsage=$uso
subjectKeyIdentifier=hash
authorityKeyIdentifier=keyid:always
crlDistributionPoints=URI:http://app.banco-sertao.lab:8080/crl/intermediaria.crl
EXT
inicio=$(date -u +%Y%m%d%H%M%SZ)
prazo="+90 days"
if [[ $ID == servidor ]]; then
  echo "subjectAltName=DNS:app.banco-sertao.lab,DNS:*.app.banco-sertao.lab" >> /tmp/folha.cnf
  prazo="+1 year"
fi
fim=$(date -u -d "${inicio:0:8} ${inicio:8:2}:${inicio:10:2}:${inicio:12:2} UTC $prazo" +%Y%m%d%H%M%SZ)
openssl ca -config /lab/ca/configuracoes/intermediaria.cnf -md sha384 -notext \
  -startdate "$inicio" -enddate "$fim" -extfile /tmp/folha.cnf -extensions folha -in "$ID.csr" -out "$ID.crt"
openssl x509 -in "$ID.crt" -noout -text
' -e ID="$ID" -v "$W/emissao:/emissao" -w /emissao \
  -v "$BASE/ca/configuracoes:/lab/ca/configuracoes:ro" \
  -v "$BASE/ca/intermediaria:/lab/ca/intermediaria" -v "$BASE/ca/publica:/pub:ro"
```

Conferir nas quatro folhas o CN, emissor, assinatura SHA-384, curva, SKI, AKI, CDP, usos, datas UTC e seriais distintos. Devolver a cada titular seu certificado e as duas CAs públicas conferidas. Colocar o certificado em `$W/$ID/$ID.crt` no Mac correspondente (`cp -n` se local). As duas CAs públicas devem estar em `$BASE/ca/publica/` em cada Mac.

### 4. Mac do titular · validar e empacotar no Docker

Com o mesmo ID da chave local, comparar as duas chaves públicas em DER. Clientes digitam a senha da própria chave e escolhem uma senha de exportação exclusiva para o PKCS#12. A inspeção final pede a senha de exportação. O servidor usa sua chave sem prompt. O teste negativo só passa quando o OpenSSL identifica a causa esperada.

```zsh
pki '
verificar=(openssl verify -x509_strict -trusted /pub/raiz.crt -untrusted /pub/intermediaria.crt)
rejeitar() {
  local codigo="$1"; shift
  if saida=$("$@" 2>&1); then exit 1; fi
  echo "$saida"
  grep -q "error $codigo at 0 depth" <<< "$saida"
}
openssl pkey -in chave.key -pubout -outform DER -out /tmp/chave.der
openssl x509 -in "$ID.crt" -pubkey -noout | openssl pkey -pubin -outform DER -out /tmp/cert.der
cmp /tmp/chave.der /tmp/cert.der
sha256sum /tmp/{chave,cert}.der
if [[ $ID == servidor ]]; then
  for nome in app.banco-sertao.lab api.app.banco-sertao.lab; do
    "${verificar[@]}" -purpose sslserver -verify_hostname "$nome" servidor.crt
  done
  rejeitar 62 "${verificar[@]}" -purpose sslserver -verify_hostname a.b.app.banco-sertao.lab servidor.crt
  rejeitar 26 "${verificar[@]}" -purpose sslclient servidor.crt
  cat servidor.crt /pub/intermediaria.crt > fullchain.pem
  openssl crl2pkcs7 -nocrl -certfile fullchain.pem | openssl pkcs7 -print_certs -noout
else
  "${verificar[@]}" -purpose sslclient "$ID.crt"
  test ! -e "$ID.p12"
  openssl pkcs12 -export -inkey chave.key -in "$ID.crt" -certfile /pub/intermediaria.crt -name "$ID" -out "$ID.p12"
  openssl pkcs12 -in "$ID.p12" -info -noout
fi
' -e ID="$ID" -v "$W/$ID:/titular" -w /titular -v "$BASE/ca/publica:/pub:ro"
```

O fullchain deve listar somente servidor e intermediária, nessa ordem. O pacote individual leva a identidade e a intermediária. Para Safari/Chrome no Mac de laboratório, na próxima etapa importar o PKCS#12 do titular pelo Acesso às Chaves no chaveiro de início de sessão e informar a senha de exportação. Conferir a identidade em “Meus Certificados”. Configurar confiança da raiz pública separadamente, após comparar a impressão SHA-256. Para Firefox com armazenamento próprio, importar a identidade em “Seus certificados” e a raiz em “Autoridades”. Guardar as chaves e os pacotes com os titulares.

Cada integrante registra os comandos que executou e apenas saídas públicas. Atualizar README, STATUS e a linha 3 da matriz com os resultados pessoais antes da Etapa 4.
