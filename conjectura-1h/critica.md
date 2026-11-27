# Crítica — papel separado, 27/11/2026, 10:39–10:43

Alvo: `prova.md` (A400974: a(n) = A001511(n) · A384230(n)). Respondo às cinco perguntas com evidência; veredito no fim.

## (a) A conjectura está mesmo aberta?
**Sim, no sentido estrito; mas é "aberta por pouco".** Evidência:
- OEIS A400974 (acessado 27/11/2026, página modificada em 27/11/2026): a fórmula segue marcada "Conjecture". https://oeis.org/A400974
- A280940 (conjectura de Pol, 13/01/2026) e A384225 (Conjectura 1, 13/10/2026): "T(n,k) = número de ímpares na k-ésima sublista 2-densa" ainda sem prova registrada. https://oeis.org/A280940 , https://oeis.org/A384225
- GitHub the-omega-institute/trureturing, issue #31198 (aberta 16/11/2026, comentário de 17/11/2026): "unresolved", sem prova aceita nem contraexemplo; identifica como lacuna exatamente "a prova de que a contagem geométrica de componentes por camada é igual à contagem de divisores ímpares no bloco correspondente". https://github.com/the-omega-institute/trureturing/issues/31198
- Issue #29370 (H. Rungta, 23/10/2026) prova o lado aritmético (A384222 = A001511 × A384225, A400194, A400195) e **exclui explicitamente** as identidades geométricas A384225 = A280940 e A384230 do escopo. https://github.com/the-omega-institute/trureturing/issues/29370
- Buscas na web ("A400974", "A384230", "symmetric representation of sigma" subparts proof arXiv 2026): nenhum preprint ou prova. OEIS Open (arXiv 2608.11941) trata de conjecturas da OEIS em geral, não desta.
- **Porém:** Höft (a237270_4.pdf, 21/03/2026) já prova "partes = sublistas 2-densas" (Th. 4) e "a sublista da parte central é autoconjugada" (Th. 2); Höft (a384149.pdf) já tem o Lema 2 + Corolário que identifica cada 1 da linha de A237048 com um divisor ímpar (ímpar ≤ r sobe; ímpar > r desce na posição 2n/d). E Höft (A279387, 2016) já prova "total de subpartes = divisores ímpares" **pelo mesmo mecanismo de subidas** que a prova usa. O que estava faltando era só localizar essa contagem numa parte. Isso pesa na pergunta (d).

## (b) O enunciado provado é o enunciado da fonte, com as mesmas hipóteses?
**Quase; há uma dependência de convenção que precisa ser declarada.**
- Lado dos divisores: a prova usa exatamente a definição da OEIS de sublista 2-densa (runs maximais com razão ≤ 2) e da sublista central (0 se nº de sublistas é par). ✔ Confere com b-file oficial de A400974 até n = 10000 (`log_compara_bfiles.txt`).
- Lado geométrico: a definição de Pol ("regiões que surgem ao dissecar em camadas de largura 1") é verbal. A prova (Lema A, marcado [modelo]) traduz para "componentes de {w ≥ j} no perfil de larguras". **Teste independente (`critico_geometrico.py`, construção literal célula a célula via caminhos de Dyck A237593/A235791, n ≤ 400):** área = sigma(n) para todo n; larguras ao longo das diagonais x−y=c reproduzem exatamente as linhas 1..12 de A249351 publicadas; perfil simétrico. Contando regiões de cada camada com **4-conexidade**, bate com o Proponente e com "ímpares por sublista" em todo n ≤ 400. Contando com **8-conexidade** (regiões que se tocam só por um canto contam como uma), falha em n = 36, 210, 300: em n = 36 as células (25,26) e (26,25) da camada 2 se tocam só no canto, a largura central é 1, e a contagem geométrica dá 2 subpartes em vez de 3 (`log_n36_centro.txt`, `log_critico_geometrico.txt`).
- Qual é a convenção oficial? O programa Mathematica de A279387 (Höft, 24/02/2021) calcula subpartes **pelo perfil de larguras** (`SplitBy[widthL, #==0&]` e depois descasca camadas; `a341969` = meio-perfil espelhado com centro único). Logo a convenção da OEIS é a do perfil = 4-conexidade, e os dados de Pol (A384230(36) = 3) seguem essa convenção; a convenção 8-conexa contradiria até o teorema já aceito "subpartes = divisores ímpares" (A001227(36) = 3).
- **Conclusão (b):** o enunciado provado é o da fonte **na definição operacional da OEIS**. Ressalva obrigatória: numa leitura geométrica "ingênua" (canto = ligado), A384230 teria outros valores e a conjectura seria falsa em n = 36. A prova é honesta ao marcar isso como [modelo]; eu rebaixo para "ressalva de definição", não para queda.

## (c) Cada passo está certo? Passo mais frágil
Revisei cada lema:
- Lema B (quem sobe/desce; caso intermediário impossível porque 2n = d² com d ímpar é absurdo): ✔ correto e elementar.
- Lema C (w(k) = divisores em (k/2, k]): ✔ a involução d ↦ q/d e o "um só j com 2^j d ∈ (k/2,k]" estão certos; verificação numérica n ≤ 20000.
- Lema D: usa n/r ≤ r para n ≥ 6: r > √(2n) − 1 ⇒ r² > 2n − 2√(2n) + 1 ≥ n ⇔ n − 2√(2n) + 1 ≥ 0 ⇔ √n ≥ 1+√2 ⇔ n ≥ 5.83. ✔ (n ≤ 5 cobertos pelo numérico.)
- Lema E (⇐): afirma n/x ≥ √n ≥ (r+1)/2 para n ≥ 3: (r+1)/2 < (√(2n)+1)/2 ≤ √n ⇔ √n(2−√2) ≥ 1 ⇔ n ≥ 2.92. ✔. E n/x ≤ 2x ≤ r quando x < (r+1)/2: 2x < r+1 ⇒ 2x ≤ r ✔ (inteiros).
- **Passo mais frágil: seção 6, item (iii) e a afirmação "a parte central ocupa exatamente [a, r]".** Tentei derrubar: a = min S_c precisa ser ≤ r (ok: a ≤ x ≤ √n ≤ r, n ≥ 6) e a parte não pode ter um buraco em (a, r) — segue do Lema D (a parte é ⋃[x, 2x−1] para x ∈ S_c ∩ [1,r], ligada porque S_c é 2-densa) ✔. O caso que me preocupou: r > n/a (ex.: n = 143 = 11·13, S_c = [11,13], n/a = 13, r = 16). Aí "divisores ímpares em [a, r]" inclui potenciais d ∈ (n/a, r]; a prova exclui isso por (ii)+(iii): não há divisor em (13, 26) e 16 < 26 ✔. Confirmado numericamente (n=143 incluído nos testes). **Não consegui derrubar.**
- Lema A (subpartes = subidas): correto **dado** o modelo de perfil; é o mesmo argumento de Höft 2016. A fragilidade real é a de (b), não lógica.
- Omissão: a prova afirma na seção 7 que o mesmo argumento dá A280940 = A384225 para partes não centrais, "não detalhado por tempo". Isso **não** faz parte do alvo; registro como não provado aqui (numericamente verificado n ≤ 20000 pelo Proponente e n ≤ 400 por mim de forma independente).

## (d) É trivial, corolário imediato, ou "o caso n-ésimo"?
**Não é "caso n-ésimo"** (é um enunciado uniforme em n). **Não é trivial** (há um ponto não óbvio: por que nenhum divisor ímpar cai em (r, 2n/r), e por que o teto n/a vs 2n/a não cria contagem extra). **Mas está perto de corolário:** com Höft Th. 2 + Th. 4 (partes ↔ sublistas, central ↔ autoconjugada), o Corolário do Lema 2 de Höft (1's ↔ divisores ímpares) e a prova de Höft 2016 (subpartes = subidas), o que resta é a contagem da seção 6, umas 15 linhas. Um especialista no tema (Höft, Pol, Rungta) escreveria isso em uma tarde. O próprio preregistration de 17/11/2026 descreve a lacuna exatamente assim. Classifico: **incremento pequeno mas real; valor matemático baixo; não é descoberta.**

## (e) Teste numérico independente
`critico_geometrico.py` (meu, sem usar A237048 nem o código do Proponente para o lado geométrico; o lado dos divisores também reescrito): n ≤ 400, 0,9 s. Resultados: área = sigma(n) ✔ (400/400); A249351 linhas 1–12 ✔; conjectura verdadeira para todo n ≤ 400 com a convenção do perfil/4-conexa; **falsa em n = 36, 210, 300 com 8-conexidade**. Log: `log_critico_geometrico.txt`.

## Veredito: **VALIDADA, com ressalvas**
1. Vale na definição operacional da OEIS de "subparte" (a do programa oficial de A279387, convenção do perfil de larguras / regiões separadas quando se tocam só por um canto). Com a convenção oposta a conjectura é falsa em n = 36. Qualquer publicação precisaria declarar a convenção.
2. O conteúdo novo é pequeno: ~15 linhas sobre resultados de Höft (2016, 2025, 2026) e Rungta (2026); é "corolário próximo", não descoberta.
3. Só a parte central foi provada (o alvo). A versão geral (A280940 = A384225) ficou como [observação] numérica.
4. Nada foi revisado por matemático humano. Zero contraexemplos nos testes numéricos (n ≤ 20000 Proponente; n ≤ 400 independente; b-files oficiais).
