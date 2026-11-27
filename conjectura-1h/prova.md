# Prova (Proponente) — A400974: a(n) = A001511(n) · A384230(n)

Escrita 27/11/2026, 10:36–10:39. Etiquetas: **[teorema]** = provado aqui ou na fonte citada; **[modelo]** = hipótese de tradução entre a definição geométrica e a definição computável; **[observação]** = dado numérico.

## 0. Notação
- n = 2^e · q, q ímpar. A001511(n) = e + 1.
- r = r(n) = ⌊(√(8n+1) − 1)/2⌋ = maior k com k(k+1)/2 ≤ n (A003056). Vale r(r+1) ≤ 2n < (r+1)(r+2).
- Divisores de n em ordem crescente; **sublistas 2-densas** = runs maximais em que cada termo é ≤ 2× o anterior (A237271, A384222).
- Linha n de A237048: T(n,k) = 1 ⇔ k | n − k(k+1)/2, para 1 ≤ k ≤ r (fórmula verbatim da OEIS). Equivalente: (k ímpar e k | n) **ou** (k par e 2n/k inteiro ímpar).
- Larguras (A249223): w(k) = Σ_{j≤k} (−1)^{j+1} T(n,j). O perfil de larguras de SRS(n) ao longo da diagonal (A249351, 2n−1 posições) é w(1),…,w(r), cada w(k) repetido A237591(n,k) vezes, seguido do espelho; o centro é uma única célula. Parte = run maximal de larguras > 0 (A249351: "the number of blocks of positive terms in row n is A237271(n)").
- **Subpartes** (A279387, definição de Pol): "regiões que surgem ao dissecar SRS(n) em camadas sucessivas de largura 1".

## 1. Lema A (contagem de subpartes pelo perfil) — [modelo] + [teorema]
**[modelo]** Dissecar uma parte P em camadas de largura 1 e contar regiões equivale a: para cada nível j ≥ 1, contar as componentes conexas de {posições de P com w ≥ j} e somar sobre j. É o que o programa Mathematica oficial de A279387 faz (separa o perfil de larguras em runs de zeros e "descasca" camada por camada). Portanto esta é a definição **computável** oficial de subparte; a equivalência com o desenho geométrico é assumida da OEIS, não provada aqui (o Crítico testa isso de forma independente em `critica.md`).

**[teorema]** Como w muda de ±1 exatamente nas posições k com T(n,k)=1 (e o perfil é simétrico), cada componente de {w ≥ j} dentro de P começa numa **subida** de j−1 para j (a primeira posição de P é uma subida de 0 para 1; repetições de w dentro de um segmento não criam componentes). Logo

  subpartes(P) = número de subidas do perfil completo (meio esquerdo + meio direito) dentro de P.

Subidas no meio esquerdo = posições k ∈ P com T(n,k)=1 e k ímpar. Subidas no meio direito = espelhos das **descidas** do meio esquerdo que ficam dentro de P (k par, T(n,k)=1, com w(k) > 0).

## 2. Lema B (quem sobe e quem desce) — [teorema]
Seja d um divisor ímpar de n. Então 2n/d é um inteiro par, e exatamente um dos números d, 2n/d é ≤ r:
- d ≤ r ⇔ d(d+1) ≤ 2n ⇔ d < 2n/d;
- 2n/d ≤ r ⇔ (2n/d)(2n/d + 1) ≤ 2n ⇔ 2n/d + 1 ≤ d ⇔ d(d−1) ≥ 2n.
O caso intermediário d(d−1) < 2n < d(d+1) é impossível: 2n/d seria um inteiro estritamente entre d−1 e d+1, logo igual a d, e 2n = d² com d ímpar, absurdo.
Reciprocamente todo k ≤ r com T(n,k)=1 é de uma dessas formas (k ímpar ⇒ k = d | n; k par ⇒ d = 2n/k ímpar divide n).
**Conclusão:** as subidas do meio esquerdo estão em bijeção com os divisores ímpares d com d < 2n/d (na posição d), e as descidas com os divisores ímpares d com d > 2n/d (na posição 2n/d). É o Corolário (a) do Lema 2 de Höft em a384149.pdf ("cada divisor ímpar j > r está associado unicamente ao número par 2^{m+1} i ≤ r com q = i·j").

## 3. Lema C (largura = divisores num intervalo) — [teorema]
Pelo Lema B, w(k) = #{d ímpar | n : d ≤ k} − #{d ímpar | n : 2n/d ≤ k} = #{d ímpar | n : d ≤ k} − #{d ímpar | n : d ≥ 2n/k}.
Pela involução d ↦ q/d nos divisores ímpares, #{d ≥ 2n/k} = #{d ≤ qk/(2n)} = #{d ≤ k/2^{e+1}}. Logo w(k) = #{d ímpar | n : k/2^{e+1} < d ≤ k}.
Cada divisor ímpar d nesse intervalo corresponde a exatamente um j ∈ [0,e] com 2^j d ∈ (k/2, k] (intervalo semiaberto de razão 2), e vice-versa. Portanto

  **w(n,k) = número de divisores x de n (quaisquer) com k/2 < x ≤ k, para 1 ≤ k ≤ r.**

(Verificado para todo n ≤ 20000 e todo k ≤ r: `log_verifica_modelo.txt`, checagem 4.)

## 4. Lema D (partes ↔ sublistas 2-densas) — [teorema], essencialmente Höft Th. 4
Pelo Lema C, {k ≤ r : w(k) > 0} = ⋃_{x | n} {x, x+1, …, 2x−1} ∩ [1, r]. Dois divisores consecutivos x < y produzem blocos de inteiros ligados ⇔ y ≤ 2x, que é exatamente a condição de estarem na mesma sublista 2-densa. Logo cada parte do meio esquerdo é ⋃_{x ∈ S, x ≤ r} [x, 2x−1] ∩ [1,r] para uma única sublista S, e **começa na posição a = min S**. Para n ≥ 6 vale n/r ≤ r (pois r² > 2n − 2√(2n) + 1 ≥ n), então todo divisor é ≤ r ou ≥ n/r; pela palindromia das sublistas (x ↦ n/x, provada por H. Rungta em A384222) toda sublista aparece no meio esquerdo ou é a conjugada de uma que aparece. (n ≤ 5: verificação direta.) Isto é o Teorema 4 de Höft (a237270_4.pdf, 21/03/2026); está aqui só para a prova ficar autocontida.

## 5. Lema E (a parte que toca o centro ↔ sublista autoconjugada) — [teorema], cf. Höft Th. 2
Uma parte do meio esquerdo alcança a posição r ⇔ sua sublista S tem um divisor y com y ≤ r ≤ 2y−1, i.e. y ∈ [(r+1)/2, r].
- (⇒) n/y ∈ [n/r, 2n/(r+1)] ⊂ [(r+1)/2, r+1] (use r(r+1) ≤ 2n < (r+1)(r+2)). Como y e n/y estão ambos em [(r+1)/2, r+1], quaisquer dois divisores entre eles têm razão ≤ 2, logo n/y ∈ S e S é autoconjugada.
- (⇐) S autoconjugada contém o par consecutivo x ≤ √n ≤ n/x com n/x ≤ 2x (os dois divisores em volta de √n). Se x ≥ (r+1)/2: x ≤ √n ≤ r (n ≥ 6) serve. Se x < (r+1)/2: n/x ≤ 2x ≤ r e n/x ≥ √n ≥ (r+1)/2 (n ≥ 3) serve.
Logo: nº de partes é ímpar ⇔ nº de sublistas é ímpar, e a **parte central** corresponde à **sublista central** S_c (a autoconjugada). Höft (Th. 2 e Corolário, a237270_4.pdf) prova o mesmo por outro caminho.

## 6. Teorema (o passo que faltava): subpartes(parte central) = nº de divisores ímpares de S_c — [teorema]
Seja a = min S_c; então S_c = {divisores em [a, n/a]} (autoconjugada, max S_c = n/a). A parte central ocupa, no meio esquerdo, exatamente as posições [a, r] (Lemas D e E; a ≤ x ≤ √n ≤ r). Pelo Lema A,

  subpartes(P_c) = #subidas em [a, r] + #descidas em (a, r].

Toda descida em (a, r] conta porque todas essas posições têm w > 0 (estão na parte). Não há descida na posição a (w(a−1)=0 < w(a)). Pelo Lema B:

  subpartes(P_c) = #{d ímpar | n : a ≤ d ≤ r} + #{d ímpar | n : 2n/r ≤ d < 2n/a}.

Resta mostrar que a união disjunta desses dois conjuntos é {d ímpar : a ≤ d ≤ n/a}. Três fatos:
- (i) Nenhum divisor ímpar fica em (r, 2n/r): se d > r então d(d+1) > 2n, logo (Lema B) d(d−1) ≥ 2n, i.e. d ≥ 2n/r.
- (ii) Nenhum divisor fica em (n/a, 2n/a): o divisor seguinte a max S_c = n/a é > 2(n/a) pela maximalidade da sublista.
- (iii) r < 2n/a, pois a ≤ √n ⇒ 2n/a ≥ 2√n > √(2n) > r. E a ≤ r (seção 5).
Agora: se d ímpar ∈ S_c e d ≤ r, está no primeiro conjunto; se d > r, por (i) d ≥ 2n/r e d ≤ n/a < 2n/a, está no segundo. Reciprocamente: d no primeiro conjunto tem a ≤ d ≤ r; se fosse d > n/a então d ∈ (n/a, r] ⊂ (n/a, 2n/a) por (iii), contra (ii); logo d ∈ S_c. d no segundo conjunto tem d ≥ 2n/r > r ≥ a e d < 2n/a, logo d ≤ n/a por (ii); logo d ∈ S_c. ∎

## 7. Conclusão — [teorema] condicional ao [modelo] do Lema A
- Se o nº de sublistas é par, não há parte central (Lema E): A384230(n) = 0 e A400974(n) = 0 por definição.
- Se é ímpar: A384230(n) = #ímpares(S_c) (seção 6) e |S_c| = (e+1) · #ímpares(S_c) (Rungta em A384222: d, 2d, …, 2^e·d nunca se separam, e todo divisor é 2^j·d). Logo **A400974(n) = A001511(n) · A384230(n).**

O mesmo argumento aplicado a uma parte completa qualquer do meio esquerdo (Höft, "complete extent" [i1, i2)) dá A280940 = A384225 (conjectura de Pol, jan/out 2026): as subidas são os ímpares de S que são ≤ r e as descidas internas são os ímpares de S que são > r; a parte espelhada recebe a sublista conjugada. Não detalhei este caso geral por tempo; só o central é o alvo.

## 8. Verificação numérica [observação]
`verifica_modelo.py` (n ≤ 20000): 0 falhas em 6 checagens (partes = sublistas; subpartes por parte = ímpares por sublista; total = A001227; fórmula de largura; a conjectura; dados da OEIS). `compara_bfiles.py`: bate com os b-files oficiais de A400974 (n ≤ 10000), A384230 (n ≤ 87) e A280940 (n ≤ 33). Logs na pasta.
