# Roteiro da Parte 2

Partir do commit local da versão integrada. Usar uma cópia por falha, com projeto Compose, volume, portas de loopback e PKI de laboratório independentes. Uma branch sozinha ainda pode apontar para o volume e as chaves do ambiente principal. Antes de cada execução, cada integrante registra sua própria hipótese no caderno correspondente. Registrar horário, cliente e versão, resultado observado, correção e resultado do mesmo teste após a correção.

| Ordem | Observação pedida pelo enunciado | Comprovação da correção |
| --- | --- | --- |
| 01 · Validade e identidade | Comparar separadamente o caso vencido e o de SAN divergente em curl, navegador e OpenSSL, com verificação de confiança e hostname ativa. Guardar as mensagens literais de cada cliente. | Repetir com folha vigente e SAN da Ficha 03. |
| 02 · Restrições da intermediária | Comparar as decisões de clientes distintos sobre a cadeia de teste do PDF. Anotar versões, extensões e âncora de confiança. Se os clientes concordarem, registrar essa concordância. | Repetir com a intermediária restrita da ficha e conferir pathLen e keyUsage. |
| 03 · Revogação | Na PKI independente, usar **novo cliente descartável**, com serial próprio e clientAuth. Confirmar /admin 200 antes. Marcar a hora da revogação, publicar a nova CRL e recarregar o servidor da cópia. Abrir conexão nova e medir o tempo até a primeira recusa confirmada por erro 23. | Outra identidade válida continua recebendo 200. O novo descartável continua recusado. Preservar toda a lista anterior, inclusive 0x1003 onde já revogado. |
| 04 · Protocolos e cifras | Registrar com testssl.sh as ofertas do cenário do PDF e as da base segura. Guardar versões e distinguir recusa pelo servidor de limitação do cliente. | Confirmar recusa abaixo de TLS 1.3 e aceitação apenas das suítes e grupos da ficha. |
| 05 · Hashes | Registrar tentativas por segundo para os três esquemas do PDF, na mesma base sintética, com o mesmo conjunto de entradas e hardware. Anotar total e duração por esquema. | Conferir PHC, salt distinto para a mesma senha e parâmetros Argon2id da calibração. |
| 06 · Nonce em AEAD | Registrar o resultado da comparação de XOR pedida pelo PDF com os vetores didáticos da equipe. Identificar o algoritmo e distinguir o corpo cifrado da tag. | Repetir a observação com a política segura de DEK e nonces e verificar a rejeição de adulteração. |
| 07 · Cookie e integridade do token | No cenário didático do PDF, registrar a observação do Wireshark com valores ocultos e a decisão sobre o token de teste. Manter capturas brutas fora do Git. | Confirmar HTTPS, atributos do cookie no navegador e rejeição da alteração com HMAC ativo. |

Fechar cada caderno antes de passar ao próximo. Registrar somente resultados obtidos pela pessoa identificada na entrada.
