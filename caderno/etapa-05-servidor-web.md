# Caderno de Laboratório — Etapa 05: Servidor Web (HTTPS TLS 1.3 + HSTS + mTLS)

> **Objetivo oficial (PDF, Pág. 2):** Servir o site por HTTPS em Docker (chaves em volume somente leitura), aceitando somente TLS 1.3, curvas `secp256r1` e `secp384r1`, suítes `TLS_AES_128_GCM_SHA256` e `TLS_AES_256_GCM_SHA384`, com HSTS, mTLS + CRL em `/admin` e raiz instalada no navegador do lab.  
> **Verificação esperada:** `s_client` mostra TLS 1.3; `-tls1_2` é recusado; `testssl.sh` sem desvios da Ficha 03.  
> **Regra:** Nunca registre chaves privadas ou senhas reais; mascare-as sempre.

---

## 1. Identificação

- **Etapa:** 05 — Servidor web
- **Data e hora:** `____/____/2026 às ____:____`
- **Responsável pela execução:** `[ ] Anthony   [ ] Letícia`

---

## 2. Hipótese Anterior à Execução

*(Escrever antes de executar os comandos.)*

---

## 3. Comandos Utilizados

```bash
# Registrar os comandos exatos executados (Docker Compose, openssl s_client, testssl.sh, curl)
```

---

## 4. Resultados Observados

*(Descrever comportamento do servidor, negociação TLS 1.3, recusa de TLS 1.2, HSTS e mTLS em `/admin`.)*

---

## 5. Evidências

*(Incluir saídas de `openssl s_client`, recusa `-tls1_2`, relatório `testssl.sh` em `evidencias/testes/` e teste do navegador.)*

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

## Revisão operacional da Execução 07 · 10/12/2026

O agente fez estas verificações de preparação no Mac do laboratório. Anthony e Letícia devem preencher as entradas pessoais com as próprias execuções do [roteiro](../execucao-servidor-https.txt).

| Verificação | Resultado técnico observado |
| --- | --- |
| Configuração, inicialização e montagens | Compose e `nginx -t` passaram. Oito montagens somente leitura. A única chave privada no contêiner é a do servidor. Portas 8443 e 8080 em 127.0.0.1. |
| Identidade HTTPS | O cliente verificou o hostname e recebeu exatamente a folha do servidor e a intermediária. |
| TLS 1.3 | Cada cruzamento das duas suítes AES-GCM com P-256 e P-384 negociou. TLS 1.0, 1.1 e 1.2 receberam alerta remoto 70. A oferta isolada de ChaCha20 ou X25519 recebeu alerta remoto 40. |
| Rotas e finalidade | Página pública 200. Sem certificado, `/admin` e `/admin/verificacao` responderam 403 mesmo com cabeçalho de identidade fornecido pelo cliente. A identidade serverAuth em `/admin` recebeu HTTP 400, erro de verificação 26 no Nginx. |
| CRLs | Ambos os CDPs HTTP responderam 200 com bytes iguais aos DER originais. A preparação validou a assinatura das listas e a correspondência com o bundle ativo. |
| Auditoria local | testssl.sh 3.2.5, OpenSSL 4.1.0. Apenas TLS 1.3 e as duas suítes da Ficha 03. Cadeia e hostname aceitos, HSTS de 15.552.000 segundos. O scanner terminou com código 2, sinalizou a baixa entropia do serial 0x1000 e informou falha em seus testes de retomada de sessão. O relatório técnico bruto da revisão está em `tmp/etapa05/testssl.El9vGfeZ/relatorio.log` neste Mac. |

Na primeira revisão a rota inicial devolveu HTTP 500. O Nginx tentou acrescentar o índice ao nome do HTML. Após ajustar a resolução do arquivo e recriar o serviço, a mesma requisição devolveu HTTP 200. O primeiro teste do scanner sinalizou HSTS de um dia. O reteste verificou o novo prazo de 180 dias, apenas no hostname do laboratório.

**Pendências de encerramento.** Registrar a resposta real de `/admin` com Anthony, Letícia e o descartável, incluindo o motivo 23 no servidor para o revogado. Registrar a seleção da identidade e o acesso sem alerta no navegador. Cada integrante deve revisar o relatório do scanner, anotar suas verificações e fornecer as referências das evidências sanitizadas. A recusa pelo OpenSSL na Etapa 4 permanece registrada separadamente da decisão de acesso do Nginx.

## Execução 08 · atualização pela equipe, 10/12/2026

Anthony e Letícia informaram HTTP 200 com as respectivas identidades. O cliente revogado recebeu HTTP 400 e o Nginx registrou o motivo 23. A equipe confirmou o domínio no arquivo hosts, a raiz instalada no macOS e a exibição efetiva da página administrativa pelo Safari. A importação do PKCS#12 original apresentou dificuldade. Um pacote de compatibilidade permitiu importar a identidade no macOS. Preservar ambos em armazenamento privado. A equipe não especificou a causa da incompatibilidade nem as opções usadas na exportação.

Esses resultados são relatos da equipe. As verificações automáticas de transporte, cabeçalhos, cadeia e CRL constam na tabela da Execução 07. Para completar o registro pessoal, cada integrante deve vincular apenas o que falta da sua execução (data, verificação feita, resultado e referência sanitizada). Identificar quem observou a tela no Safari. A confirmação coletiva dispensa repetir uma importação bem-sucedida.

**Leitura do testssl.sh.** O relatório final da Execução 07 identifica o serial da folha como 1000 em hexadecimal, com dois bytes, e sinaliza baixa entropia. O comprimento limita a entropia possível; o scanner não mede diretamente a aleatoriedade do emissor. Trata-se de uma advertência sobre emissão. A Ficha 03 especifica curvas, suítes e protocolo e não estabelece um mínimo de entropia para seriais. A configuração desativa cache e tickets de sessão TLS por decisão local. O scanner informou falha nos testes por ticket e por ID, compatível com a configuração, mas inconclusiva como teste independente. Retomada TLS e autenticação por cookie da aplicação são mecanismos distintos. O relatório contém ressalvas e terminou com código 2.

### Revisão automática de 10/12/2026

Transporte, HSTS, publicação das listas e recusa por finalidade incorreta conferidos após a integração. [Auditoria consolidada](../docs/AUDITORIA.md)

## Rodada manual de 11/12/2026

Após a renovação, Anthony registrou HSTS de 180 dias e HTTP 200 na página pública. Em /admin, obteve 403 sem certificado, 200 com sua identidade e 400 com o descartável revogado (erro 23). A captura mostra a área administrativa no Safari. [Registro manual de Anthony, 11/12/2026](../evidencias/testes/2026-12-11/README.md)
