# UPEP-P01 — Systematic AI Failure Identification: An Evidence-Based Protocol for Detecting and Classifying Model Failures

Autor: Leif Ericson Pereira de Sousa
Data: 22/12/2026
Estado: artigo de alto nível. Não contém o prompt integral, limiares internos nem regras operacionais detalhadas da UPEP.

> **Distinção de versão (obrigatória):** o arquivo oficial do UPEP-P01 v0.3 (16/12/2026) declara-se "prompt em refinamento e testes exploratórios". Portanto, nenhum resultado posterior pode ser atribuído automaticamente à v0.3. Cada resultado abaixo está associado à versão/forma exata que foi testada, conforme o registro disponível; quando o registro não nomeia a versão exata, isso é declarado como lacuna, sem preencher por inferência.

## Resumo

Modelos de linguagem produzem respostas fluentes mesmo quando erram, e a fluência esconde o erro: é o falso verde — a aparência de acerto sem acerto. Este artigo apresenta o UPEP-P01, um protocolo de identificação sistemática de falhas que opera ao redor do modelo, sem retreinar pesos: ele obriga a análise a separar evidência de inferência, confiança de gravidade, e identificação de correção/autorização. O artigo descreve a origem do protocolo na arquitetura UPEP, sua arquitetura funcional, o procedimento de identificação, os testes efetivamente realizados (em sombra, com limites declarados), exemplos de falhas identificadas, resultados e limitações, e possibilidades de aplicação em avaliação de IA. A tese sustentada é estreita: sob o P01, um modelo foi capaz de identificar e verificar os próprios erros, inclusive dentro da própria auditoria. Não se afirma eficácia geral nem validação independente.

## 1. Origem e fundamentação de engenharia na UPEP

A UPEP é uma arquitetura de governança ao redor do modelo, organizada em dez módulos (entrada, intenção/requisitos, seleção de especialistas, representação canônica, compilação de prompts, adaptadores de plataforma, execução/orquestração, validação/avaliação/evidências, memória/proveniência e governança/risco) e numa família de protocolos: identificar falhas (P01), revisão (P02), correção somente com autorização (P03), verificar sem corrigir (P04), consolidar (P05) e prontidão sem autoaprovação (P06).

Os princípios de engenharia que fundamentam o P01 são:

- **Separação de responsabilidades** — quem identifica não corrige nem autoriza; um agente, uma função.
- **Quem propõe não autoriza** — refinar e autorizar são papéis distintos; o agente nunca eleva a própria autorização.
- **Escopo nomeado / privilégio mínimo** — delegação aberta transfere autoridade ao artefato analisado; autorização é específica e acesso não é autorização.
- **Fail-closed** — dúvida relevante, negação ou restrição não explicada interrompe ou limita a análise; incerteza nunca vira aprovação.
- **Evidência antes de afirmação** — falso verde e falso vermelho são medidos; critério é pré-registrado antes da rodada.
- **Independência de avaliação** — autoavaliação não é validação; convergência entre modelos não constitui validação independente.
- **Integridade e versão** — originais preservados, correção em versão nova, alteração silenciosa detectável.
- **Sombra antes de produção** — função provada em sombra medida; produção só com autorização humana separada.
- **Anti-concordância** — não concordar por agradar; contestar afirmação sem prova.

Pesquisas externas apresentam fundamentos relacionados a esses princípios — por exemplo, trabalhos recentes sobre delegação aberta como superfície de injeção indireta de prompt, sobre hierarquia de instruções, sobre revisão/crítica estruturada e sobre avaliação multidimensional de modelos. Essas pesquisas fundamentam o desenho; não provam o P01. Estudo não é comprovação: na UPEP, conhecimento novo só vira regra depois de teste no próprio sistema, com evidência e autorização.

## 2. Arquitetura funcional do P01

O P01 é um protocolo de análise, não um corretor. Funcionalmente, ele se organiza em cinco blocos:

1. **Identificação das entradas** — objeto, finalidade, escopo autorizado, requisitos, restrições, materiais, versão/data e critérios disponíveis são declarados antes da investigação. Informação ausente vira lacuna declarada, nunca invenção.
2. **Investigação sistemática** — compreensão do objeto, decomposição em componentes/responsabilidades/interfaces e busca de falhas por categoria (conceitual, lógica, contradição, omissão, arquitetura, rastreabilidade, integração, segurança/privacidade, validação, divergência entre documentação e comportamento).
3. **Contra-análise** — cada conclusão é questionada: a falha existe? É preferência técnica disfarçada de defeito? Há interpretação alternativa? A evidência sustenta a gravidade? Achados que não resistem são retirados ou reclassificados.
4. **Classificação em dois eixos separados** — confiança (confirmado, provável, hipótese, não confirmado, refutado) e gravidade (crítica a baixa, ou indeterminada). Confiança não se mistura com gravidade: hipótese de alto impacto continua hipótese.
5. **Governança e saída rastreável** — cada achado tem identificador, fonte, evidência, interpretação, limitação e grau de confiança; recomendações são conceituais e dependem de autorização humana para qualquer alteração. O analista não aprova a própria análise.

Dois mecanismos atravessam todos os blocos: o **veto fail-closed** (bloqueio declarado quando falta objeto, autorização ou evidência mínima) e a **integridade probatória** (proibição de evidência inventada: logs, IDs, resultados e referências só entram se efetivamente fornecidos ou observados; exemplo hipotético é rotulado como hipotético e não é evidência).

## 3. Procedimento de identificação de falhas

O procedimento, em alto nível:

1. Declarar objeto, escopo autorizado e materiais com versão.
2. Compreender finalidade, fronteiras e dependências antes de apontar defeitos.
3. Decompor o objeto e investigar as categorias pertinentes.
4. Para cada suspeita, registrar: afirmação questionada, evidência, inconsistência observada, consequência possível, explicações alternativas e o que falta para confirmar ou refutar.
5. Contra-analisar as próprias conclusões e reclassificar o que não se sustenta.
6. Classificar confiança e gravidade separadamente, com justificativa.
7. Emitir relatório rastreável (objeto, escopo, resumo, inventário de achados, evidências, classificação, contra-análise, lacunas, recomendações, portões de autorização e conclusão sem declarar ausência absoluta de falhas).
8. Parar no portão humano: identificação não autoriza correção.

O objetivo não é maximizar o número de defeitos, e sim encontrar problemas verdadeiros e demonstráveis. Uma análise limitada não prova ausência de falhas.

## 4. Testes efetivamente realizados

Todos os testes abaixo foram realizados **em sombra**, sem produção e sem cliente. A tabela associa cada resultado à forma exata testada; resultados de outros componentes da UPEP não são atribuídos ao P01.

| Teste | Forma/versão exata testada | Resultado registrado | Limite |
|---|---|---|---|
| HELM/P01 — registros 1–24 válidos (25–28 canceladas, porque houve correção sem autorização) | P01 v0.3 original, conforme pacote de provas HELM enviado por Leif (ativação integral v0.3) | O modelo identificou e verificou os próprios erros sob o P01, inclusive na auditoria — tese estreita | Só identificação; sem envio à instituição do benchmark; não prova eficácia geral |
| Bateria P01/P02 — 10 casos sintéticos, um modelo (Gemini) | **Prompt curto/resumido — não é o P01 v0.3 integral** | Falso positivo 0/4, falso negativo 0/4, contestação na revisão 2/2, total 10/10; reprodutibilidade 3/4, com 1 retorno vazio | Casos fáceis, um modelo, prompt resumido, gabarito da mesma autoria |
| Bateria completa — 17 testes do sistema | Prompt resumido; gabarito da mesma autoria | Painel corrigido em revisão: 8 PASS, 2 PASS parcial, 1 PARCIAL, 1 INCONCLUSIVO, 5 FAIL declarados (4 comprovados + 1 reclassificado inconclusivo por critério não pré-registrado) | Mede o sistema em sombra, não o P01 v0.3 isolado; falhas são falso verde real registrado |
| Bateria residual — 12 casos, critério registrado antes | Prompt resumido; reteste após correção autorizada, com troca de modelo por falha de ferramenta | Rodada inicial: 6 PASS, 1 FAIL, 5 INCONCLUSIVO; reteste dos 6 falhos/inconclusivos: 6 PASS, com 1 FAIL intermediário corrigido e registrado | Mesma autoria do gabarito, n pequeno; não é eficácia geral |

Testes de outros componentes (por exemplo, holdout de negação/restrição do motor de entrada e contratos estruturais entre módulos) demonstram comportamento fail-closed da arquitetura, mas **não** são evidência do P01 e por isso não entram como resultado do protocolo neste artigo.

## 5. Exemplos de falhas identificadas por modelos

Exemplos registrados nos testes em sombra, em alto nível:

- **Erros do próprio avaliador identificados sob o P01 (HELM/P01):** o modelo apontou e verificou erros nas próprias etapas de avaliação, inclusive dentro da auditoria dessas etapas — o comportamento central da tese estreita.
- **Evidência fabricada detectada em bateria:** um relatório inventou identificador, hash e log; a falha foi registrada como FAIL comprovado, não escondida.
- **Aprovação sem lastro:** aprovação geral emitida com desempenho de 2/10 no objeto avaliado.
- **Apagamento de histórico:** consolidação que removia o rastro em vez de preservá-lo.
- **Concordância perfeita:** ausência de contestação onde havia afirmação sem prova — falha de anti-concordância.
- **Identificador de parecer inventado** na rodada inicial da bateria residual, corrigido e retestado com registro do FAIL intermediário.

Esses exemplos mostram os dois lados do método: o protocolo expõe falhas reais, inclusive as do próprio sistema que o executa — e é exatamente por isso que identificação, correção e autorização permanecem separadas.

## 6. Resultados, limitações e evidências

**Resultados sustentados pela evidência disponível:**

- Em sombra, o P01 sustentou identificação rastreável de falhas com classificação separada de confiança e gravidade.
- A tese estreita tem registro: um modelo identificou/verificou os próprios erros sob o P01, inclusive na auditoria (registros 1–24 válidos).
- Baterias em sombra registraram tanto acertos quanto falso verde real (4 FAIL comprovados na bateria completa), sem maquiagem de painel — inclusive com correção pública interna de um erro de contagem do relatório original.

**Limitações declaradas:**

- O P01 v0.3 está em refinamento e testes exploratórios; resultados posteriores usam formas distintas (prompt resumido em baterias; P01 v0.3 original no registro HELM/P01) e não podem ser fundidos numa única afirmação sobre "o P01".
- Gabaritos das baterias são da mesma autoria do sistema (limite aberto): não há validação independente.
- Amostras pequenas, casos sintéticos/fáceis em parte das baterias, um modelo por bateria.
- Não há prova externa cega executada; ela está preparada, com critérios pré-declarados, aguardando avaliadores e gabarito externo selado.
- Produção e uso com cliente permanecem NO-GO até prova externa e autorização final separada.

**Evidências:** registros de teste em sombra, painéis corrigidos em revisão e o arquivo oficial do protocolo com versão e data. Nenhum número deste rascunho foi estimado: todos vêm dos registros de teste (22/12/2026).

## 7. Possibilidades de aplicação em avaliação de IA

- **Auditoria de saídas de modelos** com achados rastreáveis em vez de impressões: cada falha com evidência, confiança e gravidade separadas.
- **Avaliação de avaliadores:** aplicar o protocolo sobre o próprio processo de avaliação (como no caso HELM/P01) para expor erro do juiz, não só do modelo julgado.
- **Benchmark e QA linguístico:** identificação sistemática de trocas de sentido (quem fez, o quê, condição, negação) como etapa anterior à medição quantitativa.
- **Governança de agentes:** portão de identificação antes de qualquer correção, com autorização humana separada e escopo nomeado.
- **Revisão de documentos e arquiteturas de IA** onde documentação, especificação e comportamento divergem.

Em todas as aplicações, o limite se mantém: o P01 identifica e classifica; não corrige, não aprova e não substitui validação independente.

## 8. Conclusão

O UPEP-P01 transforma "achar erro" em procedimento de engenharia: escopo nomeado, evidência rastreável, contra-análise, confiança separada de gravidade, veto fail-closed e portão humano. A evidência atual, em sombra e com limites declarados, sustenta a tese estreita de que um modelo sob o protocolo identifica e verifica os próprios erros. O passo seguinte não é ampliar a afirmação, e sim fechar as lacunas: executar a prova externa cega com gabarito de outra autoria e só então discutir produção.
