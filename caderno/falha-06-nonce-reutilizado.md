# Caderno de Laboratório — Falha 06: Nonce Reutilizado no AEAD

> **Regra do enunciado (PDF, Pág. 2):** Executar isoladamente após versão estável salva no Git, seguindo: **hipótese escrita antes → execução → evidência → correção → reteste**.  
> **Como injetar:** Fixar o nonce no código e cifrar dois textos conhecidos.  
> **Evidência esperada:** `XOR(cifrados) = XOR(textos claros)`.  
> **Diretório isolado previsto:** `falhas/06-nonce-reutilizado/` (ou branch isolada).

---

## 1. Identificação

- **Falha:** 06 — Nonce reutilizado no AEAD
- **Data e hora:** `____/____/2026 às ____:____`
- **Responsável pela execução:** `[ ] Anthony   [ ] Letícia`

---

## 2. Hipótese Anterior à Execução

*(Escrever antes de executar os comandos.)*

---

## 3. Comandos Utilizados

```bash
# Registrar os comandos exatos do experimento com nonce fixo e cálculo do XOR
```

---

## 4. Resultados Observados

*(Mostrar os dois textos claros sintéticos, os textos cifrados resultantes e a igualdade `C1 XOR C2 == P1 XOR P2`.)*

---

## 5. Evidências

*(Incluir saídas reais do experimento em `evidencias/logs/` ou `evidencias/testes/`.)*

---

## 6. Conclusão

- **A hipótese se confirmou?** `( ) Sim   ( ) Não   ( ) Parcialmente`
- **Justificativa:** *(Explicar por que a reutilização de nonce quebra a confidencialidade no AES-GCM / modo contador.)*

---

## 7. Correção

*(Descrever a garantia de geração de nonce aleatório/único de 96 bits a cada operação AEAD e chave DEK única por arquivo.)*

---

## 8. Reteste

*(Registrar comandos e resultados demonstrando cifrados independentes com nonces distintos após a correção.)*
