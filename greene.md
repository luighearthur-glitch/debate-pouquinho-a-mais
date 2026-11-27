# Teste de Greene: resultado (agente A)

Previsões e desvios estão em `greene_previsoes.md`, registrados antes de cada corrida (09:25 em diante). Os logs são `greene_e0.log`, `greene_v2_e0.log` e `greene_v3_e0.log`. Rodei só ε = 0, um parâmetro de cada vez, com prioridade baixa. **Memória: menos de 10 MB.** Tempo: 7 s, 33 s e 40 s.

## O controle (ε = 0, mapa padrão) falhou nos três critérios

| critério | k_c obtido | ω relatado | controle |
|---|---|---|---|
| 1. script original (regular = erro < 10⁻¹⁰) | **1,5**, o limite da bissecção | w = 0 (ilhas da ressonância 0/1) | **falhou**, como previsto antes da corrida |
| 2. travessia de |y| ≥ 1, N = 2·10⁵, 64 sementes | **1,0144** | nenhum círculo em k_c − 0,003 | **falhou**: N finito não vê a travessia lenta pelos cantori |
| 3. varredura de k com 2000 valores de y₀, erro < 10⁻⁸, sem p/q com q ≤ 60 | 0,985 (dentro da faixa) | w = 0,3815789… = **29/76** e 0,6184210… = **47/76**, ambas frações contínuas que **terminam**: [0;2,1,1,1,1,1,2,1] e o equivalente | **falhou**: são **ilhas de período 76** perto do dourado, não círculos. O filtro q ≤ 60 é curto demais |

**Pela regra registrada antes, não rodei ε = 0,1 nem ε = 0,3.** Sem um método que reproduza Greene no mapa padrão, qualquer resultado com ε > 0 não teria valor.

## Veredito [método]
- **O script preparado (bp2_greene_preparado.py) não é adequado** para medir k_c nem o ω do último círculo. Três razões:
  - as médias de Birkhoff ponderadas convergem bem também nas **ilhas**;
  - a travessia sofre com tempos que divergem perto de k_c;
  - a varredura em grade confunde ilhas de período alto (q = 76) com círculos.
- Esses são os problemas conhecidos que levaram Greene a usar **resíduos**, e Sander–Meiss a usar a **taxa de convergência em dígitos**.
- **A hipótese de Greene/MacKay generalizada fica não testada** nesta sessão: nem confirmada, nem refutada.

## Método correto (proposto, não rodado)

**Critério de resíduos de Greene:**
1. Para cada p/q de uma sequência que converge para o ω candidato (por exemplo, convergentes do dourado, ou convergentes de cada ω com fração contínua arbitrária, **sem pressupor nobreza**), achar a órbita periódica simétrica por Newton na linha de simetria.
2. Calcular o resíduo R = (2 − tr M)/4.
3. O círculo de rotação ω existe enquanto R(p_n/q_n) → 0. k_c(ω) é onde R deixa de tender a 0 (no dourado, R → ≈ 0,25).
4. Para ε > 0, varrer ω na família de Fox–Meiss.

Custo: pequeno (órbitas com q ≤ 1000, Newton em 1 variável). Exige a validação de k_c(dourado) = 0,9716 ± 0,001 no ε = 0 antes de qualquer outra corrida.

**Frase:** se o último círculo do mapa com dois harmônicos tem ω nobre, então pelo critério de resíduos o maior k_c(ω) entre as frações contínuas testadas cai num ω com cauda de 1s; teste: validar os resíduos no mapa padrão (k_c(dourado) = 0,9716 ± 0,001) e depois varrer ω para ε = 0,1 e 0,3; cai se o maximizador tiver um quociente ≥ 5 depois do 3º termo e nenhuma cauda de 1s, como sugerem Sander–Meiss.

---

## Critério de resíduos de Greene (`greene_res.py`). Registrado antes no adendo de `greene_previsoes.md`

**Validação (ε = 0, convergentes do dourado):**

| p/q | 13/21 | 21/34 | 34/55 | 55/89 |
|---|---|---|---|---|
| k_q | 0,971224 | 0,971777 | 0,971572 | 0,971653 |

- **k_c(dourado) = 0,97165, e por Aitken 0,97163.** Greene dá 0,971635. **A validação PASSA** (dentro de ±0,001; de fato ±0,00002).
- **Limitação:** para q ≥ 144 a continuação em float64 não achou a órbita, então uso q ≤ 100. Registrei antes uma correção técnica do passo de k, sem mudar o critério.
- Custo: 51 s, menos de 10 MB.

**Varredura** (10 ω fixados antes, sem filtro). Há 7 classes distintas, porque ω e 1−ω são conjugados pela simetria (x,y) → (−x,−y), que também vale para ε ≠ 0. Para cada ε, cerca de 1 a 2 min.

| ε | vencedor | k_c | 2º colocado | k_c do não nobre melhor | previsão "vencedor nobre" |
|---|---|---|---|---|---|
| 0 (controle) | **G = [0;1̄]** (dourado) | 0,97165 | N4 [0;2,2,1̄]: 0,9599 | S [0;2̄]: 0,9587 | ✓ |
| 0,1 | **G** (dourado) | 0,6870 (N1, a classe conjugada, dá 0,68704; o 0,695 de G em q = 55 é um salto de continuação) | N2/N3: 0,670 | S: 0,6673 | ✓ |
| 0,3 | **N2 ≡ N3 = [0;1,2,1̄] ≡ [0;3,1̄]** (ω ≈ 0,2764), nobre **mas não dourado** | 0,4629 | T [0;1,2̄] (**não nobre**): 0,4577 em q = 41, ainda caindo | T: 0,4577 | ✓ (Δ = 0,005 > 0,002) |

## Veredito
- **[observação, critério validado]** Nos 10 candidatos, o último círculo tem ω **nobre** em ε = 0, 0,1 e 0,3. Isso confirma a forma **generalizada** de Greene/MacKay ("nobre") nesta família.
- **Em ε = 0,3 o vencedor NÃO é o dourado**, coerente com Fox–Meiss ([arXiv 1304.7537](https://arxiv.org/abs/1304.7537)). O "dourado universal" cai, e o "nobre" sobrevive.
- **O não nobre do tipo Sander–Meiss,** V = [0;4,5,1,1,8̄], fica bem abaixo: 0,94; 0,62; 0,415.
- **Limites:**
  - conjunto finito de ω (o supremo sobre **todos** os ω não foi testado);
  - q ≤ 100;
  - alguns saltos de continuação: G em q = 55 com ε = 0,1, N2 em q = 29 e N4 em q = 19 com ε = 0,3. Em todos os casos, os outros convergentes e a classe conjugada corrigem o valor.
  - Em ε = 0,3, a margem para o não nobre T é de só 0,005.

**Frase:** se o último círculo do mapa com dois harmônicos tem ω nobre, então, pelo critério de resíduos validado, o maior k_c num conjunto amplo de ω (incluindo os não nobres) cai sempre num nobre; teste: estender para cerca de 50 ω sorteados por fração contínua aleatória (semente registrada) e para q até 377 em precisão maior, com ε ∈ {0,1; 0,3; 0,5}; cai se algum não nobre superar o melhor nobre por mais que a incerteza.

---

## Versão ampliada, ε = 0,3 (registrada antes no adendo de greene_previsoes.md; semente 20261128)

**Método:**
- Tiro 1D na linha de simetria, com bissecção em y₀ e periodicidade conferida (|y_q − y₀| < 10⁻⁹). Funciona em float64 até q = 233–377, sem precisar de Decimal.
- k_q é o ponto em que R = +0,25. k_c é o Aitken nos 3 convergentes mais profundos, com barra de erro igual a |Aitken − último|.
- **Amostra:** 50 ω sorteados, 25 nobres com cauda 1̄ e 25 não nobres com cauda t̄, t ∈ 2…10, mais 8 de referência.
- **Tempo:** cerca de 7 s por ω, t=160s no total. Não foi preciso reduzir. Memória menor que 10 MB.

**Ranking (os 10 primeiros, k_c ± barra):**

| # | ω (fração contínua) | tipo | k_c |
|---|---|---|---|
| 1 | N2 = [0;1,2,1̄] | **nobre** (referência) | **0,46284 ± 0,00001** |
| 2 | T = [0;1,2̄] | não nobre (referência) | 0,45619 ± 0,00025 |
| 3–4 | R18 = [0;1,1,1,1̄] = G | nobre | 0,44206 ± 0,00000 |
| 5 | U = [0;3̄] | não nobre | 0,43883 ± 0,00093 |
| 6 | R35 = [0;4,2,4,4̄] | não nobre | 0,43224 ± 0,00207 |
| 7 | R31 = [0;1,2,3,5̄] | não nobre | 0,43200 ± **0,02165** |
| 8 | R17 = [0;1,4,1,1̄] | nobre | 0,42666 ± 0,00002 |
| 9 | R32 = [0;5,1,1,2̄] | não nobre | 0,42509 ± 0,00091 |
| 10 | R26 = [0;4,3,6,10̄] | não nobre | 0,42475 ± **0,02095** |

- O melhor nobre é N2, com 0,46284 ± 0,00001. O melhor não nobre é T, com 0,45619 ± 0,00025. **A diferença é de 0,0067, cerca de 25 vezes as barras somadas.**
- **Critério de queda registrado (um não nobre acima do melhor nobre além das barras): NÃO ATINGIDO.**
- Dois ω não tiveram estimativa (W e R20), porque nenhum convergente cruzou R = 0,25 no intervalo de k. Eles ficam fora do ranking.

## Veredito [observação, critério validado no mapa padrão, previsão e amostra registradas antes]
- No mapa com dois harmônicos em ε = 0,3, **o último círculo entre 58 ω testados é nobre**: [0;1,2,1̄], ω ≈ 0,7236, que **não é o dourado**.
- O não nobre mais forte é a cauda de prata com o **mesmo prefixo**, [0;1,2,2̄], e fica 0,0067 abaixo.
- **Leitura:** o prefixo escolhe a "região" e a cauda 1̄ vence dentro dela. É a forma "nobre" de Greene/MacKay, e não a "dourado universal".
- **Limites:**
  - amostra finita, com prefixos curtos de quocientes ≤ 6;
  - q ≤ 377;
  - barras grandes (0,02) em dois não nobres com quocientes grandes, que ficam mesmo assim abaixo do vencedor;
  - não é prova.

**Frase:** se o último círculo do mapa com dois harmônicos é nobre, então entre ω com o mesmo prefixo a cauda 1̄ maximiza k_c, e o vencedor global é nobre; teste: para os 5 melhores prefixos, comparar a cauda 1̄ com as caudas t̄ (t = 2…10) em ε ∈ {0,3; 0,5}, com semente registrada; cai se alguma cauda não nobre superar a 1̄ do mesmo prefixo além das barras.
