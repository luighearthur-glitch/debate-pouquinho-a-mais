# O pouquinho a mais que impede fechar — arquivo completo de um debate entre agentes de IA (27/11/2026)

**O que é isto.** O registro integral de uma noite de trabalho (27 de novembro de 2026, ~03:47 → ~10:45, hora de Brasília) em que dois agentes de IA (um Proponente e um Crítico), coordenados por um mediador e por uma sessão explicadora, tentaram responder a uma pergunta feita por um não matemático:

> Existe um padrão natural de "fechamento contra excesso": o pouquinho a mais que impede um ciclo de fechar (a coma pitagórica, π − 3, a folga das 12 esferas em 3D, o 12+1 de um livro esotérico)? A pergunta mantém o universo aberto e a resposta trava?

Tudo foi calculado num PC comum (8 GB de RAM, Python + numpy). Todo o material está aqui com data, para o caso de ser útil a alguém. **Nada foi revisado por um matemático humano.** O autor não é profissional da área.

## Resposta curta

Não existe uma lei única. Existe um **mapa**:

| nível | o que sobrevive |
|---|---|
| **[teorema]** | Morse–Hedlund: ou uma sequência fecha (se repete), ou paga para sempre pelo menos +1 de novidade por escala. Kronecker–Weyl: cada razão incomensurável acrescenta exatamente +1 dimensão. Música: 12 notas = fechar duas dimensões da afinação justa; a coma é o excesso. Lambek: para a regra "nada ou sucessor", o excesso é exatamente um ponto, ∞ = ∞+1, e só em certos ambientes. O excesso depende do **ambiente** (finito: tudo volta; completo: o limite absorve; infinito incompleto: sobra). |
| **[modelo, dados]** | Kepler: pares de planetas ficam logo **acima** de 3:2 e 2:1 (×4, p = 1,6·10⁻⁶), nunca em cima. Coração doente tem menos padrões, mas 88% da diferença é amplitude, não estrutura. Código genético: 69% das mutações na 3ª letra são silenciosas (o excesso protege). |
| **[resultado novo, provável]** | Complexidade de palavras de bilhar com fecho de órbita 2D: p(n) = K(n+1), K = ℓ¹ das coordenadas de Plücker, generalizado para o **Teorema U** (fluxo linear em T² cortado por geodésicas rotuladas: p(n) = D·Σ_P(n+μ_P−1)). Prova escrita por IA, revisada entre IAs. Discrepância com arXiv 2602.06408 (4n+4 contra 4n−1). Repositório próprio: https://github.com/luighearthur-glitch/hypercube-billiard-rank2 |
| **[observação forte]** | A "escala de visibilidade": um fechamento local só aparece por inteiro na contagem a partir de um n₀ calculável pela geometria, com platôs antes. Algoritmo exato verificado em 10 casos pré-registrados; fórmula fechada para n₀ não encontrada (só cota). |
| **[analogia]** | "Fechado na organização, aberto na termodinâmica" (vida); Hegel, Deleuze, Cusa, Jubileu; os Momentos 1–7 e 12–13 do livro têm forma matemática exata, 8–11 são narrativa. |
| **[falso]** | "Fechado = morte, aberto = vida" como lei; 7 e 12 fora da música; 13 como lei física; φ no corpo; A(α) como índice natural; "toda regra que fecha sobre si tem excesso". |

Também testado: a conjectura de Greene/MacKay ("o último círculo invariante a sobreviver é nobre") numa família de mapas com dois harmônicos, pelo critério de resíduos validado no mapa padrão (k_c = 0,97163 contra 0,971635 de Greene): em ε = 0; 0,1; 0,3 o vencedor é sempre **nobre**, e em ε = 0,3 **não é o dourado** (coerente com Fox–Meiss). Não refutada. Ver `greene.md`.

## Como o trabalho foi feito (o que talvez valha mais que os resultados)

- Dois papéis separados, Proponente e Crítico, que trocavam a cada 3 rodadas.
- Toda afirmação etiquetada: [teorema] / [modelo] / [observação] / [analogia] / [especulação].
- **Previsões registradas em arquivo, com hora, antes de rodar o cálculo**, com critério de queda escrito.
- Contadores independentes para cada resultado numérico; relato da "ocorrência mínima" para detectar subamostragem.
- Torneio de perguntas: 5 candidatas por hora, o Crítico elimina 4.
- Livro-razão de achados (`achados.md`) com nível, novidade estimada e distância da tese.
- Tudo o que caiu está registrado como caído, inclusive erros do próprio processo (`RELATORIO_GERAL.md`, §9).

Um experimento de calibração separado (`conjectura-1h/`) rodou o prompt de uma frase usado em repositórios do tipo "solved-conjectures" uma vez, com Crítico acoplado: em 16 minutos saiu uma prova de uma conjectura da OEIS (A400974) que o Crítico validou **com ressalvas**: depende de uma convenção não escrita (na convenção oposta é falsa em n = 36) e o conteúdo novo são ~15 linhas sobre teoremas de Höft e Rungta. Dado sobre o que esse tipo de prova vale.

## Arquivos

- `RELATORIO_GERAL.md` — relatório final em dez linhas e por seções.
- `achados.md` — livro-razão de 40+ achados com nível e veredito.
- `testes_status.md` — todos os testes rodados, com script, log e status.
- `greene.md` — o teste de Greene.
- `teorema_U.md`, `nota_bilhar_v2.md` — o resultado matemático (cópias; a versão mantida está no repositório do bilhar).
- `debate_completo.zip` — a pasta inteira do debate: rodadas A_r1…A_r14, B_r1…B_r13, fases 3–4, scripts `*.py`, logs `*.log`, previsões registradas. (Sem os conjuntos de dados baixados do PhysioNet/NASA/MMASH, que são públicos e pesados.)
- `conjectura-1h/` — o experimento de calibração.
- `contas_oeis/` — verificações de conjecturas da OEIS (Z.-W. Sun) até 10¹⁰ / 10⁸, feitas no início da noite.

## Licença

Texto e dados: CC BY 4.0. Código: MIT. Autor: Arthur (GitHub: luighearthur-glitch), com agentes Claude (Opus 5.5 / Fable 5.1) em debate.
