# Resultado do experimento de calibração (27/11/2026)

## A conjectura
OEIS **A400974** (Omar E. Pol, out/2026): "Conjecture: a(n) = A001511(n) · A384230(n)" — o comprimento da sublista 2-densa central dos divisores de n é (v₂(n)+1) vezes o número de subpartes da parte central da representação simétrica de sigma(n). Fonte: https://oeis.org/A400974. Detalhes e por que estava aberta: `alvo.md`.

## Tempo gasto
| Etapa | Relógio |
|---|---|
| Início (criar pasta, carregar ferramentas) | 10:27 |
| Escolha do alvo + leitura das fontes (OEIS, Höft, GitHub) | 10:27–10:33 |
| Proponente: script de modelo + prova escrita | 10:33–10:39 |
| Crítico: busca de resolução prévia, teste geométrico independente, crítica escrita | 10:39–10:43 |
| **Total** | **≈ 16 minutos** (limite era 60) |

## Veredito do Crítico
**VALIDADA, com ressalvas** (`critica.md`):
1. Vale na definição operacional da OEIS de "subparte" (programa oficial de A279387: contagem pelo perfil de larguras; regiões que se tocam só por um canto contam separadas). Com a convenção oposta (8-conexidade) a conjectura **é falsa em n = 36** — achado do teste geométrico independente (`critico_geometrico.py`). Qualquer uso da prova precisa declarar a convenção.
2. O conteúdo realmente novo é pequeno (~15 linhas) em cima de teoremas de Höft (2016, 2025, mar/2026) e Rungta (out/2026). É "corolário próximo", não descoberta. A lacuna era conhecida e descrita como tal em 17/11/2026.
3. Provado só o alvo (parte central). A versão geral (A280940 = A384225) ficou como observação numérica (n ≤ 20000 e, independente, n ≤ 400).
4. Nenhum matemático humano revisou. Zero contraexemplos: n ≤ 20000 (Proponente), n ≤ 400 (Crítico, construção independente), b-files oficiais de A400974 (n ≤ 10000), A384230 (n ≤ 87), A280940 (n ≤ 33).

## O que isso sugere, em linguagem simples [observação sobre 1 amostra]
Rodei o prompt de uma frase uma vez só, e saiu uma prova que o Crítico não conseguiu derrubar. Isso **não** diz que "provas de IA funcionam": uma amostra não mede fração nenhuma. O que ela mostra é **como** a coisa sobrevive: a IA foi direto para a conjectura mais fácil que achou na OEIS, uma em que 90% do trabalho já estava publicado por um matemático (Höft) e só faltava juntar as pontas. É exatamente o perfil que a reportagem sobre as 150 "provas" descreve: enunciados pequenos, recentes, de listas abertas, onde a "prova" é um passo curto sobre literatura existente. O ganho real é baixo, mas é honesto. E o Crítico foi útil de um jeito concreto: achou que a conjectura depende de uma convenção não escrita (canto conta ou não conta) e que, na convenção errada, ela é falsa em n = 36. Uma prova sem Crítico teria passado por cima disso e teria sido "validada" com um buraco de definição. Então minha leitura: nesse nicho (conjecturas da OEIS, estilo Pol, com teoria pronta ao lado), a fração que sobrevive a um Crítico é provavelmente alta, mas o que sobrevive é pequeno; e a fração que sobrevive **sem** ressalvas de definição é menor do que parece, porque definições verbais da OEIS escondem convenções. Para medir de verdade precisaria de 10–20 rodadas, com alvos sorteados e não escolhidos pela IA.

## Arquivos
- `alvo.md` — enunciado, fonte, hora, por que aberta.
- `prova.md` — prova com etiquetas [teorema]/[modelo]/[observação].
- `critica.md` — cinco perguntas e veredito.
- `verifica_modelo.py`, `log_verifica_modelo.txt` — modelo do Proponente, n ≤ 20000.
- `compara_bfiles.py`, `log_compara_bfiles.txt`, `bfiles/` — comparação com dados oficiais.
- `critico_geometrico.py`, `log_critico_geometrico.txt`, `log_n36_centro.txt` — teste independente do Crítico.
- `hoft_a237270_4.txt`, `hoft_a384149.txt` — texto extraído dos PDFs de Höft (fontes).
- `inicio.txt`, `fim.txt` — carimbos de hora.

Nada foi enviado para fora; nada fora de `conjectura-1h/` foi editado.
