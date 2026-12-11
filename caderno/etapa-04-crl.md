# Caderno de Laboratório — Etapa 04: Lista de Certificados Revogados (CRL)

> **Objetivo oficial (PDF, Pág. 1):** Poder invalidar um certificado antes do vencimento (gerar CRL com a intermediária, publicar por HTTP, incluir URL em `CRL Distribution Points`, testar com certificado descartável revogado e justificar o intervalo de atualização).  
> **Verificação esperada:** `openssl crl -text` lista o certificado revogado.  
> **Regra:** Nunca registre chaves privadas ou senhas reais; mascare-as sempre.

---

## 1. Identificação

- **Etapa:** 04 — CRL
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

*(Incluir também a justificativa técnica do intervalo de atualização escolhido para a CRL.)*

---

## 5. Evidências

*(Incluir saída de `openssl crl -text` listando o certificado descartável revogado e verificação da publicação HTTP.)*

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

As CRLs têm validade de 24 horas. A raiz publicou a lista 0x1000. A intermediária revogou o serial 0x1003 em 10/12/2026 às 04:37:25 UTC e assinou a lista 0x1001 às 04:37:40 UTC. Os **15 segundos** medem da revogação à geração da lista. A medição até a primeira recusa de uma conexão nova no Nginx pertence à Falha 03.

Com as duas listas e a cadeia, o OpenSSL rejeitou o descartável com erro 23 e aceitou Anthony e Letícia. A equipe relatou HTTP 200 e comparação de integridade nos dois CDPs. As cópias DER em [ca/publica/etapas-03-04](../ca/publica/etapas-03-04/) documentam aquela publicação. O servidor usa o estado operacional em `ca/lab04/listas/`.

Cada integrante precisa registrar os próprios horários, comandos e conclusão e anexar as saídas revisadas de assinatura, contadores, datas, serial, erro 23, clientes válidos e comparação dos downloads. Identificar as hipóteses registradas antes da prática e eventuais lacunas. Preservar o índice e as listas emitidas ao reproduzir as verificações de leitura.

## Roteiro prático · executar após fechar a Etapa 3

Registrar a hipótese individual antes de começar. Usar no Mac da CA a função `pki`, `BASE` e `W` do [roteiro de certificados](etapa-03-certificados.md). Um operador por vez. Os certificados emitidos permanecem em `$W/emissao`. Cada CRL terá validade de 24 horas para limitar o período de uso de uma lista desatualizada durante o laboratório. Renovar antes de nextUpdate enquanto o serviço estiver ativo e imediatamente após cada revogação. Publicar a nova lista e, na Etapa 5, recarregar o consumidor. A disponibilidade HTTP por si só não atualiza uma lista já carregada.

### 1. Mac da CA · gerar as duas listas no Docker

Criar uma pasta nova com `mkdir -m 700 "$W/listas"`. Executar o bloco em sequência. Cada chamada monta apenas a autoridade que assina a lista. A senha solicitada é a da **chave da CA indicada**. Esperar emissor correto, assinatura ECDSA/SHA-384, contador de CRL e intervalo de 24 horas. Em qualquer erro, parar e examinar os contadores atuais antes de retomar.

```zsh
gerar_crl() {
  pki '
    test ! -e "$NOME.pem"
    openssl ca -config "/lab/ca/configuracoes/$CA.cnf" -gencrl -crlhours 24 -md sha384 -out "$NOME.pem"
    openssl crl -in "$NOME.pem" -CAfile "/pub/$CA.crt" -verify -noout
    openssl crl -in "$NOME.pem" -noout -issuer -lastupdate -nextupdate -crlnumber -text
  ' -e CA="$1" -e NOME="$2" -v "$W/listas:/listas" -w /listas \
    -v "$BASE/ca/configuracoes:/lab/ca/configuracoes:ro" \
    -v "$BASE/ca/$1:/lab/ca/$1" -v "$BASE/ca/publica:/pub:ro"
}
gerar_crl raiz raiz && gerar_crl intermediaria intermediaria-inicial
```

### 2. Mac da CA · validar antes da revogação no Docker

```zsh
consultar() {
  pki "$1" -v "$W/listas:/listas" -w /listas -v "$W/emissao:/folhas:ro" -v "$BASE/ca/publica:/pub:ro"
}
consultar '
cat raiz.pem intermediaria-inicial.pem > /tmp/crls.pem
openssl verify -x509_strict -purpose sslclient -crl_check_all -CRLfile /tmp/crls.pem \
  -trusted /pub/raiz.crt -untrusted /pub/intermediaria.crt /folhas/{descartavel,anthony,leticia}.crt
openssl x509 -in /folhas/descartavel.crt -noout -subject -issuer -serial -fingerprint -sha256
'
```

Exigir três resultados OK. Conferir no caderno o serial e a impressão do descartável anotados na emissão. Interromper se a identidade divergir.

### 3. Mac da CA · revogar exclusivamente o descartável no Docker

Este bloco pede a impressão SHA-256 pública do descartável anotada na Etapa 3 (hexadecimal com dois-pontos) antes de revogar. O OpenSSL usa a senha da **intermediária** se a operação exigir abertura da chave. A nova lista requer essa senha. O estado anterior fica disponível para comparar os números das CRLs.

```zsh
pki '
cert=/folhas/descartavel.crt
test "$(openssl x509 -in "$cert" -noout -subject -nameopt RFC2253)" = "subject=CN=Cliente Descartavel"
fp=$(openssl x509 -in "$cert" -noout -fingerprint -sha256)
read -r -p "Impressão SHA-256 do descartável registrada na emissão: " esperado
test "$esperado" = "${fp#*=}"
serie=$(openssl x509 -in "$cert" -noout -serial)
registrado="/lab/ca/intermediaria/newcerts/${serie#*=}.pem"
test "$fp" = "$(openssl x509 -in "$registrado" -noout -fingerprint -sha256)"
openssl ca -config /lab/ca/configuracoes/intermediaria.cnf -revoke "$cert" -crl_reason cessationOfOperation
' -v "$W/emissao:/folhas:ro" -v "$BASE/ca/configuracoes:/lab/ca/configuracoes:ro" \
  -v "$BASE/ca/intermediaria:/lab/ca/intermediaria" && gerar_crl intermediaria intermediaria-atual
```

Se a revogação tiver passado e a geração falhar, retomar somente pela geração da CRL atual depois de conferir o índice e o destino.

### 4. Mac da CA · verificar a nova lista e preparar a publicação no Docker

```zsh
consultar '
inicial=$(openssl crl -in intermediaria-inicial.pem -noout -crlnumber)
atual=$(openssl crl -in intermediaria-atual.pem -noout -crlnumber)
(( ${atual#*=} > ${inicial#*=} ))
serie=$(openssl x509 -in /folhas/descartavel.crt -noout -serial)
openssl crl -in intermediaria-atual.pem -text -noout | grep -Ei "Serial Number: ${serie#*=}$"
cat raiz.pem intermediaria-atual.pem > nginx-crls.pem
verificar=(openssl verify -x509_strict -purpose sslclient -crl_check_all -CRLfile nginx-crls.pem -trusted /pub/raiz.crt -untrusted /pub/intermediaria.crt)
if saida=$("${verificar[@]}" /folhas/descartavel.crt 2>&1); then exit 1; fi
echo "$saida"
grep -q "error 23 at 0 depth lookup: certificate revoked" <<< "$saida"
"${verificar[@]}" /folhas/{anthony,leticia}.crt
mkdir -m 700 http
mkdir http/crl
openssl crl -in raiz.pem -outform DER -out http/crl/raiz.crl
openssl crl -in intermediaria-atual.pem -outform DER -out http/crl/intermediaria.crl
'
```

O arquivo PEM conjunto é destinado ao futuro Nginx. O diretório HTTP novo recebe exclusivamente as duas listas públicas DER. Se algum teste divergir, interromper antes de publicar.

### 5. macOS · publicação temporária e prova de acesso

Em um terminal no Mac da CA, com as variáveis do roteiro, montar apenas o diretório público em modo leitura e vincular a porta ao loopback. A imagem executa o servidor HTTP dentro do Docker.

```zsh
docker --context desktop-linux run --rm --pull never --platform linux/arm64 \
  --user "$(id -u):$(id -g)" -p 127.0.0.1:8080:8080 -v "$W/listas/http:/publico:ro" \
  "$IMG" python -m http.server 8080 --directory /publico
```

Em outro terminal macOS, na raiz do projeto, executar o bloco. O curl resolve o domínio só para cada requisição. A comparação confirma que cada URL entrega exatamente a lista gerada. Guardar as linhas HTTP e os hashes sanitizados. Encerrar o servidor temporário com Ctrl+C ao terminar a demonstração.

```zsh
(
  set -eu
  umask 077
  W="$PWD/ca/lab04"
  prova=$(mktemp -d "$W/http-check.XXXXXXXX")
  for nome in raiz intermediaria; do
    curl --fail --silent --show-error --noproxy '*' --resolve app.banco-sertao.lab:8080:127.0.0.1 \
      -w 'HTTP %{http_code} %{url_effective}\n' "http://app.banco-sertao.lab:8080/crl/$nome.crl" -o "$prova/$nome.crl"
    cmp "$prova/$nome.crl" "$W/listas/http/crl/$nome.crl"
    shasum -a 256 "$prova/$nome.crl"
  done
)
```

Esperar HTTP 200 nas duas URLs e comparação idêntica. Cada integrante registra horários, números das listas, serial revogado, erro 23 e aceitação nominal de Anthony e Letícia. Atualizar README, STATUS, matriz, diagrama e declaração de IA com o que foi efetivamente observado. O teste de /admin pertence à Etapa 5.

## Rodada manual de 11/12/2026

As transcrições de Anthony registram o erro 12 de CRL expirada, a renovação das duas listas, assinaturas válidas e HTTP 200 nos dois pontos de distribuição. [Registro manual de Anthony, 11/12/2026](../evidencias/testes/2026-12-11/README.md)
