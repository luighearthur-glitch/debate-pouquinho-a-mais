# Relatório geral — "o pouquinho a mais que impede fechar"
Debate Proponente × Crítico, 27/11/2026, ~03:47 → ~06:00. Todas as contas rodaram no PC do usuário.
Etiquetas: **[teorema]** provado (dados os axiomas) · **[modelo]** melhor explicação atual, provisória · **[analogia]** mesma forma, sem ligação provada · **[refutado]** · **[aberto]**.

---

## 1. Em dez linhas
1. O "pouquinho a mais" tem forma rigorosa: **ou uma sequência fecha (se repete), ou paga para sempre pelo menos +1 de novidade por escala** (Morse–Hedlund 1938) [teorema].
2. No contínuo: **cada razão incomensurável acrescenta exatamente +1 dimensão** ao que a trajetória preenche (Kronecker–Weyl) [teorema].
3. Na música: o 12 sai das frações de log₂(3/2); a coma (23,46 cents) é o excesso; o piano de 12 teclas é **fechar duas dimensões** da afinação justa (3 → 2 → 1) [teorema].
4. O excesso **depende do ambiente**, não só da regra: em sistema finito tudo volta; em espaço "completo" o limite absorve; em infinito incompleto sobra excesso [teorema, relativo aos axiomas].
5. Num sistema quântico finito com energias incomensuráveis, a volta é só **aproximada, nunca exata** — o excesso sobrevive [teorema + verificado no PC].
6. **Resultado provavelmente novo:** a complexidade do bilhar no cubo com direção de posto 2 é **p(n) = K·(n+1)**, K = soma das coordenadas de Plücker. Prova escrita (por IA, não revisada) e verificação exata.
7. Essa fórmula **contradiz um artigo de fev/2026** (arXiv 2602.06408): eles dizem 4n−1, quatro métodos independentes dão 4n+4. Rascunho de e-mail pronto, **não enviado**.
8. Dados reais: **Kepler confirma a "folga logo acima" de 3:2 e 2:1**; coração doente tem **menos variabilidade**; o travamento coração:respiração **não** se confirmou (artefato).
9. Caiu: "fechado = morte" como lei, 7/12 fora da música, 13 como lei física, φ no corpo, e várias versões da "equação de tudo".
10. A "teoria de tudo" não saiu; saiu um **mapa honesto** de onde a intuição é teorema, onde é modelo, onde é analogia e onde é falsa.

---

## 2. Verificações de conjecturas do OEIS (início da noite)
| Sequência | Antes | Agora (PC do usuário) |
|---|---|---|
| A262941 (Sun): todo n = x⁴ + 2ᵏy² + z(z+1)/2 | até 2·10⁶ | **sem contraexemplo até 10¹⁰** |
| A262941: a(n)=1 só para os 12 números listados | até 2·10⁶ | **lista confirmada até 10¹⁰** |
| A389523 (Sun, nov/2025): Conj. 1 e os 19 trios da Conj. 2 | 10⁶ / 10⁵ | **sem falha até 10⁸** |
Candidata a conjectura nova: w²+x²+3y²+5z² (variáveis "práticas") falha só em 366, 8286, 11886, 32766 (todos ≡ 6 mod 8) até 10⁵ — não estendida.

---

## 3. O que é seguro afirmar [teorema]
- **Morse–Hedlund:** periódico ⇔ p(n) ≤ n para algum n; o mínimo não periódico é p(n)=n+1 (rotações irracionais). O "+1" é exato.
- **Kronecker–Weyl:** dimensão do fecho da órbita = número de frequências racionalmente independentes. Complexidade cresce com grau = dimensão−1 (n+1, n²+n+1, …) — verificado.
- **Hurwitz/Markov:** o número de ouro é o mais difícil de aproximar por frações (1/√5); acima de 1/3 só há irracionais quadráticos.
- **Música:** convergentes 5, 7(semi), 12, 41, 53; três distâncias proíbem escalas de quintas com 4, 6, 8–11, 13–16 notas; Tonnetz de Euler = posto 3; 12-EDO tempera as comas pitagórica, sintônica, diesis e schisma.
- **Lawvere/Gödel/Turing:** sistema capaz de falar de si não lista todas as suas verdades; sistemas completos e decidíveis existem, mas não se autodescrevem.
- **Lambek:** para a regra "nada ou sucessor", o construído é ℕ e o total é ℕ∪{∞}, com ∞ = ∞+1 — o excesso é exatamente um ponto (só nesse ambiente; em CPO some, em finito não existe).
- **Bocchieri–Loinger:** sistema quântico finito volta arbitrariamente perto; exatamente só com espectro comensurável.
- **Ordem aperiódica:** regra que se repete em escala (Fibonacci, Pisot) gera valores que nunca se repetem; φ = 1+1/φ "fecha na regra" e "abre nos valores".

## 4. Bilhar no cubo (resultado provavelmente novo) — ver `registro_bilhar.md`, `nota_bilhar.md`
- **Enunciado:** direção de posto 2 no cubo d-dimensional, início genérico ⇒ p(n) = K(n+1), K = ‖Plücker(V∩ℤ^d)‖₁ (em 3D, K = soma dos |coeficientes| da relação inteira).
- **Evidência:** ~88 casos por dois contadores independentes + método exato (programação linear, sem amostragem) + checagem independente do mediador.
- **Prova:** passos 1–3 completos; separação/injetividade escrita por IA, **não revisada** — ponto frágil: Lema 3(b).
- **Literatura:** Bédaride 2007 prova "≤ C·n" e "depende só da relação", sem dar C. A constante parece nova.
- **Discrepância:** arXiv 2602.06408 (Barro–Bédaride–Cassaigne) afirma 4n−1 para θ₀=(1/2,1/φ,1/φ²); obtemos 4n+4 sob a convenção do próprio artigo; nenhuma de 7 convenções alternativas dá 4n−1. Pode ser erro deles ou definição implícita que não lemos — **revisão humana antes de qualquer envio**.
- Posto 3: só o termo líder vale; a anomalia (1,√2,√3,√5) era subamostragem (resolvida pelo método exato).
- **Estado: registrado e pausado** (decisão do usuário).

## 5. Dados reais (previsões registradas antes de ver os dados)
| Frente | Confirmado | Refutado / limitado |
|---|---|---|
| **Coração** (PhysioNet 310 MB) | Saudável > insuficiência cardíaca em complexidade (p=3·10⁻⁵), maior em escala grossa | 88% da diferença é *quantidade* de variabilidade; jovem × idoso **não** (p=0,90); travamento coração:respiração era artefato 1:8 |
| **Kepler** (NASA 0,6 MB) | Excesso logo acima de 3:2 e 2:1 (×4, p=1,6·10⁻⁶), pico em +0,71%, vazio abaixo de 2:1 | Maré não explica a folga (p=0,34); 3:2 tem excesso também abaixo |
| **Circadiano** (MMASH) | Ritmo de 24 h, FC alta de dia, cortisol ao acordar (p=4·10⁻⁵) | 24 h não separa relógio interno de ambiente; regularidade × sono refutado |

## 6. Biologia e simulações [modelo, verificado no PC]
- Código genético: 69% das mutações na 3ª letra são silenciosas (4% na 1ª, 0% na 2ª); melhor que ~99,99% de códigos aleatórios numa escala, ~99,6% em outra — **a "otimalidade" depende da régua**.
- Célula mínima (tipo Varela): com fluxo se repara; sem fluxo morre; fluxo mal regulado também mata. Quine não é vivo (não se repara).
- Avalanches críticas −3/2, padrões de Turing só com difusão desigual, Feigenbaum 4,66920 — verificados.
- Murray vale só onde seus pressupostos valem; Kleiber não é lei única; DNA funciona por fase *quase* fechada; φ no corpo é mito.

## 7. Analogias férteis (não provadas)
- "Fechado na organização, aberto na termodinâmica" como definição de vida (Rosen, Montévil–Mossio).
- Dois polos de mansidão lógica (fechado e genérico) com selvageria no meio — nome técnico próximo: predimensão de Hrushovski–Zilber.
- Tradições lidas pela tricotomia do ambiente: eterno retorno (finito), Parmênides/Zenão (completo), tzimtzum/excesso (infinito incompleto). Jubileu = reset, Indra = fechamento perfeito.
- Leitura corrigida do livro: Momentos 1–7 e 12–13 têm forma matemática exata (von Neumann, Laman, 6+1, 12 com folga, 13 de Frank, coma no 13º passo); 8–11 são narrativa.

## 8. O que caiu [refutado / numerologia]
"Fechado = morte, aberto = vida" como lei · índice A(α) como medida natural · "o excesso migra de nível" em geral · último toro sempre dourado · "toda regra que fecha contém excesso" · E = dim−1 como medida de abertura no caos · "abertura efetiva" como unificação · "a janela de visibilidade ≈ altura" em 3D · 7/12 fora da música · 13 como lei física · φ no corpo · 147 = 14×10,5 · coincidência 0,196/0,0196.

## 9. Onde o próprio processo errou (inclusive o mediador)
- O briefing inicial favoreceu o Crítico (corrigido na rodada 3).
- Morse–Hedlund e Kronecker foram "redescobertos" 5 vezes com nomes novos; a ponte lógica↔aritmética foi buscada 4 vezes, sempre negativa.
- Um teste travou o PC (encerrado pelo mediador, refeito leve).
- Várias previsões caíram com dados — sinal de que o método funcionou.

## 10. Próximos passos sugeridos
1. Revisão humana de `nota_bilhar.md` (Lema 3(b)) e decisão sobre o e-mail aos autores.
2. Intervalos justos log₂(p/q): controle sintético com a mesma estrutura sobre ℚ (chance de publicação estimada 15–25%).
3. Teste de Greene sem pressupor ouro (script pronto: `bp2_greene_preparado.py`).
4. Refazer a VFC com limiares por quantil / entropia multiescala.

## 11. Mapa dos arquivos (nesta pasta)
- Fase 1: `briefing.md`, `A_r1..r9.md`, `B_r1..r9.md` · Fase 2: `briefing_fase2.md`, `A_r10..r14.md`, `B_r10..r13.md`
- Bilhar: `A_p1..p2.md`, `B_p1..p3.md`, `registro_bilhar.md`, `nota_bilhar.md`
- Dados: `fisio_*`, `kepler_*`, `circadiano_*`, `fila_dados_reais.md` · Veios: `V1*`, `V2_*`, `V3_*`
- Balanços: `A_final.md`, `B_final.md`, `testes_status.md` (todos os testes com status)
- Scripts `*.py` e logs `*.log`. Contas do OEIS: pasta acima (`sun_*.py`, `run_*.log`).

---

# ADENDO — Fases 3 e 4 (27/11/2026, ~05:43 → ~10:00)
Regras novas: torneio de perguntas, frase "se X, então Y; teste Z; cai se W", troca de papéis, livro-razão `achados.md`, previsões registradas antes de toda contagem.

## Ordenado por valor
1. **Teorema U** (`teorema_U.md` v1.1): fluxo linear irracional em T² cortado por geodésicas fechadas com rótulos por aresta, sob (H_ext) ⇒ **p(n) = D·Σ_P (n + μ_P − 1)** para n ≥ n₀, quase todo x₀. Provado para cubo de posto 2, polígonos pavantes (recupera Hubert 1995) e prismas retos de base irracional (redução à base via GKT 1995 Thm 3.2, **conferido só por citação**). Revisado só por IA; 4 correções da revisão aplicadas. Publicado pela sessão explicadora no repositório do usuário.
2. **Prismas** (novo provável): 7/7 (F3) + 4/4 (F5) + 6/6 sorteados por semente (F6) + 4/4 com contador único (fase 4). Bilhar real com faces: inclinação sempre D·V; constante D·Σ(μ−1).
3. **Janela de visibilidade n₀**: algoritmo exato sem gerar a palavra (F5_regra; 10/10 casos novos, controle ingênuo errou 48); cota geral n₀ ≤ 2·N_F (34/34); fórmula empírica de 2 parâmetros só na família B1 (erros 5/0/1/2/1/1); caso extremo A1 ([1;20,1̄]) com n₀ = 113 confirmado por órbita de 6M. *Para a tese: quanto mais a direção "quase vira fração", mais longe é preciso olhar para ver o fechamento.*
4. **Greene/MacKay** (critério de resíduos, validado em 0,97165 vs 0,971635): no mapa de 2 harmônicos, "último círculo = ouro" **cai** em ε = 0,3; "último círculo = nobre" **sobrevive** em 58 ω sorteados; com mesmo prefixo a cauda 1̄ vence por 25× as barras. Conferido por código independente. Confirma/estende literatura (Fox–Meiss), não refuta.
5. **Platôs transitórios**: um regime pode parecer estável por 9 comprimentos e mudar depois (B1: 12n+10 até n=16, 12n+16 a partir de 17) — lição de método e instância da tese.

## O que caiu nas fases 3–4
μ_ef local; sincronização de z; regra de n₀ do F4 (bug, depois corrigido e revalidado em casos novos); proporção n₀ ≈ N_F/4,3; fórmula n₀ geral; método de médias de Birkhoff para Greene (confunde ilhas com círculos); "último toro dourado universal".

## Pendências honestas
Leitura humana de GKT 1995 original; revisão humana do Teorema U; prismas não retos/poliedros gerais; posto 3; prova de n₀; Greene em ε = 0,5 e mais prefixos.
