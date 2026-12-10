# Demonstração presencial · Banco Sertão — Secure Vault

**IFMT · Anthony e Letícia · Ficha 03.** Abrir o navegador do laboratório e a central lado a lado. Ter à mão um pequeno arquivo de texto sintético e a identidade pessoal de cada titular. Usar a conexão de 8443 para a aplicação. Antes de uma execução que contará para o caderno, o operador anota sua hipótese, data e hora.

1. **Apresentar a arquitetura.** No diagrama do README, seguir um upload do navegador até o SQLite. Localizar a fronteira TLS no Nginx e mostrar por que a rota administrativa depende da identidade do cliente. Apontar no diagrama da PKI qual autoridade assina as folhas.
2. **Cadastrar e entrar.** Na página inicial, cadastrar uma conta fictícia e fazer login. Explicar o salt e o custo do Argon2id. Abrir a opção **05** da central para mostrar de onde vêm as medianas de 279,505 ms e 286,839 ms. A taxa do experimento de hashes inseguros continua em aberto.
3. **Enviar e recuperar um arquivo.** No cofre, enviar o texto sintético, baixar e comparar o conteúdo. Explicar o que persiste no SQLite e quais chaves protegem o arquivo e a DEK. Abrir a opção **06** para mostrar a evidência anterior de isolamento e rejeição de adulteração.
4. **Mostrar a sessão.** No inspetor, ocultar a coluna de valores antes de projetar. Apontar Secure, HttpOnly, SameSite e expiração. Sair e tentar voltar ao cofre em uma nova requisição. Na opção **07**, mostrar o registro da suíte que recusou sessão adulterada e expirada.
5. **Abrir a área administrativa.** Em conexão nova sem identidade cliente, observar a resposta de /admin. Reabrir com a identidade válida do próprio titular e mostrar o resultado. A senha da chave é digitada em privado. Na opção **03**, distinguir a recusa offline do descartável da medição de tempo online ainda pendente.
6. **Percorrer as sete experiências.** Abrir a central com `python3 scripts/central-testes.py`. Nas opções **01–07**, pressionar Enter para voltar após ler a tela. Em **01**, mostrar a observação da folha vencida em 9443 e explicar por que ainda falta identificar a folha recebida pelo Safari no reteste. Em **02**, localizar pathLen e os usos da intermediária. Em **03**, explicar a CRL e o intervalo de atualização. Em **04**, apontar as suítes aceitas e a recusa de TLS 1.2. Em **05–07**, relacionar os controles vistos no cofre às comparações supervisionadas que faltam.
7. **Encerrar com as evidências.** Usar **09** para exibir os 15 controles registrados. Abrir a tabela do relatório final, identificar a experiência parcial, os seis ensaios pendentes e a decisão acadêmica sobre o código assistido. Cada integrante identifica as entradas que efetivamente executou e responde pela própria demonstração.

Durante a arguição, cada titular opera sua identidade e explica o resultado observado. Registrar o que ocorreu na sessão presencial em seu próprio caderno. [Relatório por requisito](../RELATORIO_FINAL.md)

## Demonstrações supervisionadas que faltam

Anthony e Letícia registram separadamente a hipótese antes de cada rodada, horário, comandos, observações sanitizadas, correção, reteste e conclusão. O quadro resume a posição dos cadernos na preparação da candidata.

| Experimento | O que falta comprovar no laboratório |
|---|---|
| 01 · Validade e SAN | Vincular as rejeições já observadas aos clientes e horários. Comparar o SAN divergente e registrar a folha efetivamente exibida pelo Safari em conexão nova após cada correção. |
| 02 · Restrições da CA | Documentar as decisões dos clientes diante da cadeia do ensaio e repetir com a intermediária restrita. |
| 03 · Revogação | Medir o intervalo entre a revogação e a recusa online em /admin. Confirmar a continuidade de acesso de outra identidade autorizada. |
| 04 · TLS legado | Comparar os relatórios do scanner do ambiente isolado e registrar a recusa dos protocolos antigos após a correção. |
| 05 · Hashes | Registrar as taxas comparativas dos três esquemas com dados sintéticos e o reteste com o perfil Argon2id. |
| 06 · Nonce | Explicar a relação observada entre as duas mensagens na demonstração e conferir o resultado após restaurar a política de nonces. |
| 07 · Sessão | Documentar a observação supervisionada com os valores ocultos e o reteste dos atributos e da integridade da sessão corrigida. |

A folha identificada na porta 9443 às 11h33 pertence à conexão da central. A comprovação do que o Safari recebeu depende da observação no próprio navegador. [Evidência original](../../evidencias/falhas/observacoes/20261210T113306016308.md)
