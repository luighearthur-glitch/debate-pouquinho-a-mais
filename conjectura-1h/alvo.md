# Alvo — conjectura escolhida (Proponente)

**Hora do registro:** 2026-11-27 10:33 (relógio do PC; início do experimento 10:27:18, ver `inicio.txt`).

## Enunciado exato (fonte)
OEIS **A400974** (Omar E. Pol, 11 out 2026): "Number of terms in the central 2-dense sublist of divisors of n, or 0 if such a sublist does not exist."
Linha de fórmula, verbatim: **"Conjecture: a(n) = A001511(n) * A384230(n)."**
- A001511(n) = função régua = v_2(n) + 1.
- A384230(n) = "Number of subparts in the central part of the symmetric representation of sigma(n)" (Pol, 29 jun 2025), 0 se não há parte central.
- "2-dense sublists": sublistas maximais da lista crescente de divisores de n em que cada termo é no máximo o dobro do anterior (definição em A237271 / A384222).
- "Subparts": regiões que surgem ao dissecar a representação simétrica de sigma(n) em camadas sucessivas de largura 1 (A279387).

Fonte: https://oeis.org/A400974 (consultado 27/11/2026; página modificada em 27/11/2026).

## Por que acredito que está aberta
1. A página da OEIS (status "approved", keyword "new") mantém a linha como "Conjecture" em 27/11/2026.
2. O enunciado equivalente, mais fino, A280940 = A384225 ("número de subpartes na k-ésima parte = número de ímpares na k-ésima sublista 2-densa"), é conjectura de Pol datada de 13/01/2026 (em A280940) e 13/10/2026 (em A384225), sem prova registrada.
3. Existe uma "pré-inscrição" pública exatamente desta conjectura (GitHub the-omega-institute/trureturing, issue #31198, aberta 16/11/2026) cujo comentário de 17/11/2026 a declara "unresolved": sem prova aceita, sem contraexemplo. O autor diz que a ponte que falta é "a prova de que a contagem geométrica de componentes por camada é igual à contagem de divisores ímpares no bloco correspondente".
4. Peças já conhecidas (não são o que falta): (i) comprimento da sublista = A001511(n) × ímpares nela (provado por Hriday Rungta em A384222); (ii) nº de partes = nº de sublistas 2-densas (Höft, "Theorems Relating to Conjectures by Omar E. Pol", 21/03/2026, pdf em A237270 — não consegui ler o pdf ainda); (iii) total de subpartes = nº de divisores ímpares (Höft, em A279387).

## Como está "aberta" de verdade
O que está aberto é a parte (ii)+(iii) localizada: **subpartes da parte central = divisores ímpares da sublista central**. Risco óbvio de ser "corolário imediato" de resultados de Höft que não consegui ler — o Crítico deve checar isso (pergunta d).

## Nota de honestidade
Antes de registrar este arquivo eu já tinha, enquanto lia as fontes, esboçado mentalmente a estratégia (largura em cada posição = nº de divisores no intervalo (k/2, k]). Nenhum cálculo foi feito antes deste registro.
