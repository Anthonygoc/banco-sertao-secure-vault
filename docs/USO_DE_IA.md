# Registro de Uso de Inteligência Artificial (USO_DE_IA.md)

**Projeto:** Banco Sertão — Secure Vault  
**Equipe:** Anthony e Letícia · **Ficha:** 03

---

## Diretriz Oficial do Enunciado (Página 2)

> *"IA: permitida para dúvidas conceituais, se declarada no relatório com os principais prompts e uma análise crítica de onde errou. A IA não gera as evidências, que dependem de comandos rodados nas máquinas da equipe."*

### Regras de Registro Adotadas pela Equipe

1. **Transparência integral:** Registrar as interações relevantes com ferramentas de IA (como Antigravity e Codex), incluindo objetivo/prompt resumido, o que foi utilizado e revisão crítica.
2. **Proibição de evidências sintéticas:** Nenhuma saída de terminal, captura de pacote, benchmark do Argon2id ou relatório do `testssl.sh` pode ser gerado ou inventado por IA. Todas as evidências devem vir exclusivamente da execução real no ambiente da equipe.
3. **Responsabilidade e execução individual:** Anthony e Letícia devem revisar, compreender e executar pessoalmente cada etapa e cada falha para estarem aptos à arguição presencial ao vivo. Não atribuir aos integrantes ações executadas automaticamente por IA sem validação prática da dupla.
4. **Uso além de dúvidas conceituais:** Qualquer uso mais amplo de IA no fluxo de desenvolvimento deve ser previamente alinhado com o professor responsável pela disciplina.

---

## Registro Cronológico de Interações

| Data / Hora | Ferramenta | Responsável | Finalidade / Resumo do Prompt | Contribuição Recebida | Análise Crítica (Limitações, Erros ou Ajustes Necessários) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 09/12/2026 | Antigravity | Anthony | Preparação inicial do diretório exclusivo em `~/Documents/banco-sertao-secure-vault` e subpasta `referencias/` | Criação da pasta raiz e `referencias/` com verificação de permissões | A troca automática do workspace ativo na interface do Antigravity exigiu ação manual do usuário por limitação de ferramenta do agente. |
| 09/12/2026 | Antigravity | Anthony | Leitura integral do PDF oficial, diagnóstico somente leitura do macOS, criação da estrutura de diretórios, `.gitignore`, `AGENTS.md`, `README.md`, documentos em `docs/` e templates de `caderno/` | Organização estrutural completa e levantamento real de hardware, ferramentas e portas sem iniciar desenvolvimento | Verificar posteriormente o alinhamento deste apoio preparatório com o professor e revisar manualmente todos os documentos antes de iniciar a Etapa 1. |
| *A preencher* | *—* | *—* | *—* | *—* | *—* |

**09/12/2026 — Codex, Execução 01.** Pedido da equipe: conferir o PDF, preparar Docker e ferramentas, revisar o Git, documentar a arquitetura e distribuir as oito horas. O agente executou a preparação local e revisou o planejamento. Identificou a interpretação de “20 combinações” e corrigiu para pelo menos 20 execuções de combinações, conforme a página 2. A dupla deve verificar os resultados pessoalmente e declarar este apoio preparatório no relatório. A autorização para implementação assistida além de dúvidas conceituais depende do professor.

**09/12/2026 — Codex, Execução 02.** A equipe pediu construção e validação das autoridades conforme a modalidade autorizada. O apoio compreendeu conferência do ambiente, explicação dos perfis, roteiro de inspeção e diagrama da hierarquia proposta. Limite da revisão: um caminho ignorado pelo Git não comprova permissões de arquivo nem isolamento dos futuros volumes. Essas propriedades dependem da execução da dupla e da inspeção das montagens reais.

**Execução 04 — Codex.** A equipe pediu revisão da hierarquia emitida e procedimentos para folhas e revogação. O agente conferiu o enunciado, certificados públicos, cadeia, índice e permissões e preparou orientação para execução pessoal. A inspeção pública permite conferir a assinatura da cadeia. A proteção por senha e a correspondência com as chaves guardadas dependem das verificações relatadas pela dupla. Cada integrante deve registrar suas próprias evidências e avaliação crítica.

**10/12/2026 — Codex, Execução 07.** A equipe pediu consolidação dos certificados e CRLs, orientação para Nginx, mTLS e testes da Ficha 03. O agente revisou artefatos públicos, preparou Compose, configuração, HTML e roteiro, iniciou o serviço e fez verificações técnicas locais. O primeiro mapeamento da página inicial passou no teste de sintaxe mas devolveu HTTP 500. A revisão corrigiu a rota e o reteste obteve HTTP 200. O scanner apontou o prazo inicial de HSTS; após ajuste, a auditoria foi repetida. Declarar no relatório o alcance deste apoio e distinguir as verificações do agente das evidências individuais. A avaliação crítica de cada integrante continua pendente.

**10/12/2026 — Execução 08, Codex.** A equipe pediu atualização do relato de Safari/mTLS, interpretação do scanner e apoio à Etapa 6. O agente cotejou a página 2 do PDF, o relatório anterior e a configuração do Nginx, organizou a documentação e o roteiro de trabalho individual. A falha do teste de retomada, isoladamente, não comprova a causa. O relato sobre PKCS#12 confirma a solução prática, mas não identifica os algoritmos usados. A equipe deve registrar no relatório o uso efetivo e sua própria análise crítica.

**Etapa 6, bloco 1 — implementação assistida e revisão.** O Codex abriu os
arquivos vazios no WebStorm e orientou as dependências, as instruções do
Dockerfile, o ponto de entrada Gunicorn e a rota Flask. A equipe relatou ter
preenchido os arquivos e construído a imagem. O agente revisou o conteúdo
salvo, testou o HTTP interno e fixou em requirements.txt as versões obtidas
da imagem. A lista original permitia resoluções diferentes em builds futuros.
A verificação automática cobre somente a rota inicial. Cabe a cada integrante
registrar sua execução e avaliação crítica para o relatório.

**Programação em dupla, serviços da Etapa 6.** O Codex abriu banco.py e
senhas.py vazios no WebStorm e sugeriu assinaturas e responsabilidades para
as funções de persistência e de Argon2id. A escrita dos corpos das funções
cabe à dupla. Esta entrada registra a orientação, sem atribuir execução de
testes ou resultados aos integrantes.

**Revisão de banco.py e senhas.py.** A equipe informou o salvamento da
estrutura inicial. O Codex leu os módulos e executou verificações automáticas
em contêiner temporário, com os fontes montados para leitura. A revisão
identificou que a coluna criado_em exige um valor no INSERT. A orientação
seguinte abrange inserção parametrizada, consulta e verificação de senha.

**Revisão das quatro funções de usuários e senhas.** A equipe informou que
escreveu as funções. O Codex revisou o SQL e a verificação Argon2id, escreveu
e executou uma verificação descartável com dados sintéticos. Abriu no WebStorm
os arquivos de edição das rotas e da interface e orientou sua integração.

**Revisão consolidada solicitada pela dupla.** O Codex releu o enunciado,
retestou os serviços de usuários com SQLite temporário e dados sintéticos,
consultou rotas locais, comparou CRLs públicas e executou a regressão TLS.
A revisão encontrou o nome senha.js abrangido pelo padrão de exclusão de
segredos e renomeou o arquivo vazio para visibilidade.js. O apoio às etapas
seguintes consistiu em orientação conceitual. A verificação de serviços
isolados não comprova autenticação no navegador nem calibração.

### Implementação de referência gerada pelo ChatGPT

Os arquivos da aplicação, templates, sessão, cofre, benchmark e testes foram fornecidos como código de referência pelo ChatGPT e instalados pelo roteiro local. Não constituem autoria individual da dupla. O enunciado documentado permite IA para dúvidas conceituais; a incorporação desse código à entrega exige autorização adicional do professor. Registrar separadamente revisão crítica, execução real e evidências individuais. Nenhuma hipótese ou resultado humano foi gerado pelo instalador.

### Auditoria de 10/12/2026

Pedido resumido da equipe: revisar a implementação instalada, conferir benchmark e segredos, testar persistência e transporte, preparar checkpoint e roteiro. O Codex executou a auditoria técnica no Mac da equipe e redigiu a consolidação. O teste de “reinício” do instalador criava outra instância Flask no mesmo processo. A auditoria acrescentou o teste por HTTPS com reinício real. O roteiro antigo da etapa 5 dependia do HTML estático e do Compose anterior à integração. Foram atualizadas a verificação da página e a seleção dos serviços, com validação silenciosa da configuração para proteger os segredos. A decisão do professor sobre a incorporação do código de referência segue pendente.

### Preparação da Falha 01

A equipe solicitou a preparação isolada da comparação entre certificado vencido e SAN divergente a partir do checkpoint 20dea3f. O Codex preparou o script OpenSSL e o roteiro do caderno. A proposta inicial de acessar um nome diferente foi ajustada ao enunciado: emitir duas folhas de teste e manter fixo o nome solicitado. Hipóteses pessoais, evidências, conclusões e retestes dependem da execução pelos integrantes.

### Central de testes de segurança

Anthony e Letícia solicitaram um menu local para organizar as sete experiências, executar verificações defensivas e consolidar evidências sanitizadas. O Codex preparou a central em Python como ferramenta auxiliar local e executou a conferência automática identificada em `evidencias/falhas/automacao/`. A revisão distinguiu a folha do serviço principal em 8443 daquela do ensaio em 9443. A identificação atual de uma folha não estabelece qual certificado o Safari recebeu anteriormente. Os testes Flask usam dados sintéticos descartáveis. Hipóteses, conclusões pessoais e aceitação acadêmica do código continuam a cargo da dupla e do professor.

### Documentação de entrega · 10/12/2026

A equipe pediu a revisão das sete telas da central, do README, da matriz final do PDF e do roteiro presencial. O Codex preparou esses textos a partir do enunciado e dos registros existentes. A revisão corrigiu a descrição antiga da interface como estática e separou a recusa offline por CRL da medição de tempo online ainda pendente. A bateria defensiva de 15 critérios é a execução já registrada. A autoria das hipóteses e conclusões individuais e a decisão acadêmica sobre o código assistido permanecem em aberto.

### Preparação da candidata local

Pedido da equipe em 10/12/2026: selecionar documentação, central e evidências para integração ao checkpoint seguro. O Codex preparou a seleção e ajustou a consulta histórica da central para preservar o commit de origem das medições. A autorização da equipe para preparar um commit local é distinta da decisão do professor sobre incorporar o código assistido à entrega. A publicação no GitHub depende ainda da autorização final da equipe.

### Ciclo defensivo de conclusão das experiências

A equipe pediu conferência dos artefatos disponíveis, comparativo de custos de hash e atualização das evidências. O Codex executou os controles locais em 10/12/2026. O curl nativo falhou antes do handshake com as opções TLS pedidas. O controle foi repetido com o curl da imagem local em loopback isolado. Os arquivos do ciclo identificam os testes automatizados e preservam as pendências individuais e a decisão acadêmica sobre o código assistido.

## Refinamento da Central de Testes para apresentação no IFMT

Anthony solicitou ao Codex o refinamento do terminal, da navegação e dos indicadores, preservando as evidências e os controles defensivos. O código de apresentação em `scripts/central-testes.py` recebeu assistência de IA. A revisão distinguiu a última execução parcial da bateria completa e vinculou as medições ao commit registrado no JSON. Os testes de navegação do Codex são verificações de interface e não contam como execução acadêmica individual.

## Publicação para estudo da dupla

A pedido da equipe, o Codex revisou a publicação privada da main, vinculou ao README a bateria defensiva já registrada e esclareceu o provisionamento de chaves em outro computador. Os resultados pertencem à execução identificada no JSON. A publicação para estudo não constitui aprovação acadêmica do código assistido por IA.

## Rodada manual de 11/12/2026

Anthony solicitou integrar o README ilustrado, revisar a privacidade e publicar a documentação. O Codex organizou o material fornecido, recortou dados locais nas imagens de terminal e distinguiu as capturas dos relatos. A avaliação acadêmica do código assistido permanece pendente. [Registro manual de Anthony, 11/12/2026](../evidencias/testes/2026-12-11/README.md)
