## 👉 [ABRIR O SITE DO CASE E CONVERSAR COM A LIA](https://isageromel.github.io/case-excelencia-operacional-ia/)

**Link:** https://isageromel.github.io/case-excelencia-operacional-ia/ · **Kanban:** https://github.com/users/isageromel/projects/1

> Abra pelo link acima. Se o código for colado em outro app ou aberto como arquivo, a página aparece, mas a Lia não responde: por segurança, ela só funciona no endereço publicado.

---

# Do dado à Lia

**Case técnico · Especialista em Excelência Operacional e IA**
Enunciado oficial: <https://especialistacase.netlify.app/>

> **Base 100% sintética**, fornecida pelo case. Os números não representam a operação real do Agibank, e as conclusões valem para este exercício.

| Acesso rápido | |
|---|---|
| 🌐 **Site com o case completo** | <https://isageromel.github.io/case-excelencia-operacional-ia/> |
| 💬 **Lia, a assistente em funcionamento** | No site: botão **"Converse com a Lia"** (Etapa 4) |
| 📋 **Kanban da implantação** | <https://github.com/users/isageromel/projects/1> (visões **Por status** e **Por fase**) · conteúdo-fonte em [`kanban/`](kanban/) |

---

## Resumo executivo

**Problema.** Em 8 unidades de negócio (BUs), o atendimento perde eficiência (casos que não se resolvem no primeiro contato) e qualidade de experiência (clientes insatisfeitos).

**Diagnóstico.** A base recebida tem 549 linhas e 818.430 atendimentos. Depois do tratamento, foram analisadas **543 linhas com 505.673 atendimentos**. Duas análises independentes foram cruzadas:

- uma olha cada BU separadamente;
- a outra olha o banco inteiro.

Elas concordam em **11 temas**, que concentram **30,9% dos casos não resolvidos** (42.400 de 137.290).

**Padrões.** Os 11 temas se agrupam em duas necessidades do cliente:

- **acesso a documentos e informações** (6 temas, 19,6% dos não resolvidos);
- **acompanhamento de solicitações** (5 temas, 11,3%).

**Solução.** A proposta combina três camadas: **melhoria de processo**, **automação convencional** e **IA**. Para a camada de IA foi construída a **Lia (Linha de Informação e Atendimento)**:

- é uma assistente real, em funcionamento, com o modelo Claude Opus 5.5 da Anthropic;
- atende 12 assuntos (os 11 temas e Conta Bloqueada) com dados fictícios de clientes;
- segue o princípio **"a IA pede, a regra decide"**: toda ação que o modelo sugere é conferida por código antes de aparecer na tela.

**Implantação.** O plano de referência é de 90 dias em ondas: preparação, Onda 1 (Padrão A), Onda 2 (Padrão B) e rollout progressivo. Cada onda só avança se o piloto for melhor que o grupo de controle.

**Ganho.** A base permite estimar o **universo de oportunidade** (42.400 não resolvidos nos 11 temas) e uma **referência interna**: 8.951 casos a menos se cada BU alcançasse a melhor resolução observada no mesmo tema. **Não é meta.** O ganho realizado só pode ser medido no piloto.

---

## Sumário

1. [O desafio e como este repositório responde a ele](#1-o-desafio-e-como-este-repositório-responde-a-ele)
2. [A base de dados e o tratamento](#2-a-base-de-dados-e-o-tratamento)
3. [Métricas e fórmulas](#3-métricas-e-fórmulas)
4. [Priorização em dois níveis](#4-priorização-em-dois-níveis)
5. [Teste de sensibilidade](#5-teste-de-sensibilidade)
6. [Recomendação](#6-recomendação)
7. [Jornadas: AS IS × TO BE](#7-jornadas-as-is--to-be)
8. [A Lia: desenho e funcionamento](#8-a-lia-desenho-e-funcionamento)
9. [Arquitetura e segurança](#9-arquitetura-e-segurança)
10. [Testes](#10-testes)
11. [Estimativa de ganho](#11-estimativa-de-ganho)
12. [Plano de 90 dias e governança](#12-plano-de-90-dias-e-governança)
13. [Reprodutibilidade: como refazer os números](#13-reprodutibilidade-como-refazer-os-números)
14. [Fatos, premissas, hipóteses e recomendações](#14-fatos-premissas-hipóteses-e-recomendações)
15. [Implementado × proposto](#15-implementado--proposto)
16. [Limitações conhecidas](#16-limitações-conhecidas)
17. [Uso de IA na construção do case](#17-uso-de-ia-na-construção-do-case)
18. [Estrutura do repositório](#18-estrutura-do-repositório)
19. [Glossário](#19-glossário)

---

## 1. O desafio e como este repositório responde a ele

| Etapa do enunciado | Onde está |
|---|---|
| 1 · Diagnóstico | Site, Etapa 1 · seções [2](#2-a-base-de-dados-e-o-tratamento) a [6](#6-recomendação) |
| 2 · AS IS × TO BE | Site, Etapa 2 · seção [7](#7-jornadas-as-is--to-be) |
| 3 · Desenho do assistente com LLM | Site, Etapa 3 · seção [8](#8-a-lia-desenho-e-funcionamento) |
| 4 · Integração com a API da Anthropic | Site, Etapa 4 · [`supabase/functions/lia/index.ts`](supabase/functions/lia/index.ts) · seções [9](#9-arquitetura-e-segurança) e [10](#10-testes) |
| 5 · Artefato e hospedagem open source | Este repositório + [site no GitHub Pages](https://isageromel.github.io/case-excelencia-operacional-ia/) · seções [12](#12-plano-de-90-dias-e-governança) e [18](#18-estrutura-do-repositório) |
| Bônus · Kanban | [GitHub Projects](https://github.com/users/isageromel/projects/1) · [`kanban/`](kanban/) |

O site foi construído com **divulgação progressiva** e tem quatro níveis de leitura:

1. visão geral das 5 etapas;
2. cada etapa aberta;
3. cartões de detalhe;
4. aprofundamentos técnicos ("Ver…").

Quem quer a mensagem principal lê em poucos minutos. Quem quer conferir o raciocínio encontra cada número e cada escolha.

---

## 2. A base de dados e o tratamento

A planilha original do enunciado está em [`dados_originais/`](dados_originais/). Ela foi conferida por SHA-256 e tem uma aba por BU. Cada linha traz um motivo de contato, o número de atendimentos, a taxa de resolução no primeiro contato e o CSAT.

| Passo | Resultado | Por quê |
|---|---|---|
| Base recebida | 549 linhas · 818.430 atendimentos | — |
| Linhas repetidas | 3 pares do mesmo motivo na mesma BU, **somados** com taxas por **média ponderada** pelos atendimentos | Evitar contar o mesmo motivo duas vezes |
| Solicitação de Empréstimo | **Separada** (3 BUs, 312.757 atendimentos, 38% da base recebida) | Padrão atípico: 100% de resolução e CSAT de 0% a 4%. Distorceria qualquer ranking |
| **Base analisada** | **543 linhas · 505.673 atendimentos** | — |
| Cartões Múltiplos | Sem CSAT na base: entra **só pelos não resolvidos** | Não inventar dado ausente |

Para Solicitação de Empréstimo, **três hipóteses ficam a validar**:

1. a pesquisa de satisfação não é enviada nesse fluxo;
2. "sem resposta" é gravado como 0;
3. o registro é de contratação, não de atendimento.

Ela vira uma frente de investigação própria (seção 6).

> **Atenção à unidade:** contamos **atendimentos, não pessoas**. Um mesmo cliente pode aparecer em vários atendimentos.

---

## 3. Métricas e fórmulas

A base não traz retrabalho nem insatisfação diretamente. Por isso, as duas métricas abaixo são **aproximações** calculadas a partir das taxas.

| Métrica | Fórmula | O que representa |
|---|---|---|
| **Não resolvidos** | atendimentos × (1 − resolução no 1º contato) | Aproximação do **retrabalho**: casos que provavelmente geram novo contato |
| **Insatisfação estimada** | atendimentos × (1 − CSAT) | Atendimentos com cliente não satisfeito (só onde há CSAT) |
| **Impacto** de um motivo | 50% × (sua parte dos não resolvidos) + 50% × (sua parte da insatisfação estimada) | Combina eficiência e experiência |

**Exemplo completo: Cópia de Contrato** (banco inteiro, somando as BUs onde aparece)

- Atendimentos: **34.548** · resolução 73,3% · CSAT 77,3%.
- Não resolvidos ≈ 34.548 × (1 − 0,733) ≈ **9.231**, que são 6,7% dos 137.290 do banco.
- Insatisfação estimada ≈ 34.548 × (1 − 0,773) ≈ **7.834**, que são 9,6% dos 81.565 do banco.
- Impacto = 50% × 6,7 + 50% × 9,6 ≈ **8,2**. É o maior impacto entre os 264 temas.

*(Os valores usam as taxas sem arredondamento. Por isso, refazer a conta com as taxas exibidas pode diferir na última casa.)*

**Premissas assumidas:**

- **Pesos iguais** (50/50) para eficiência e experiência, porque o enunciado não orienta a priorizar uma delas. A seção 5 testa outros pesos.
- **CSAT lido como % de clientes satisfeitos.**

**Total de não resolvidos = 137.290.** É a soma exata das 543 linhas, arredondada uma vez. Somar os valores já arredondados linha a linha daria 137.298. A diferença é só de arredondamento.

---

## 4. Priorização em dois níveis

A priorização é **inspirada no princípio de Pareto**: poucos itens concentram a maior parte do efeito. Ela foi aplicada em dois níveis independentes, e os resultados foram cruzados.

```mermaid
flowchart TD
    B[Base analisada<br/>543 linhas · 505.673 atendimentos] --> A1
    B --> A2
    A1[Análise 1 · por BU<br/>8 análises individuais] --> R1[44 motivos de foco<br/>54,6% dos não resolvidos]
    A2[Análise 2 · banco inteiro<br/>264 temas → 53 de maior impacto] --> R2[36 compartilhados · 58,4%<br/>17 exclusivos · 27,8%]
    R1 --> C{Cruzamento<br/>tema compartilhado E<br/>foco em 2+ BUs}
    R2 --> C
    C --> F[11 temas estratégicos<br/>30,9% dos não resolvidos<br/>160.906 atendimentos]
```

| Análise | Regra | Resultado |
|---|---|---|
| **1 · Por BU** | Em cada BU: ordenar os motivos por impacto → separar os 20% de maior impacto (arredondado para cima) → seguir até passar de **50% dos não resolvidos e 50% da insatisfação** da BU (Cartões Múltiplos: só não resolvidos) | **44 motivos de foco** = 54,6% dos não resolvidos |
| **2 · Banco inteiro** | Somar o mesmo motivo entre BUs (264 temas) → os **53 de maior impacto** (20%) → separar os que aparecem em **2 ou mais BUs** | **36 compartilhados** (58,4%) + **17 exclusivos** (27,8%; 7 já são foco na própria BU e 10 ficam em observação) |
| **Cruzamento** | Tema entre os 36 compartilhados **e** foco em 2 ou mais BUs. Não é uma interseção simples entre 44 e 36 | **11 temas** |

### Como se chega aos 44 motivos (Análise 1, passo a passo)

Em cada uma das 8 BUs, separadamente:

1. **Calcular o impacto** de cada motivo da BU (seção 3).
2. **Ordenar** do maior para o menor impacto.
3. **Separar os 20% de maior impacto**, com arredondamento para cima. Exemplo: APP Cartões tem 112 motivos, e 20% de 112 = 22,4, que vira 23.
4. **Dentro desses 20%, descer a lista** somando os não resolvidos e a insatisfação, e parar quando as duas somas passarem de **50% do total da BU**. Os motivos selecionados até esse ponto são os **motivos de foco** da BU. Em Cartões Múltiplos, que não tem CSAT, a regra usa só os não resolvidos.

| BU | Motivos | 20% de maior impacto | **Motivos de foco** | Parte dos não resolvidos da BU | Parte da insatisfação da BU |
|---|---:|---:|---:|---:|---:|
| APP Cartões | 112 | 23 | **8** | 51,4% | 54,4% |
| Consignado | 125 | 25 | **9** | 50,3% | 53,5% |
| Conta Digital | 98 | 20 | **5** | 54,6% | 54,4% |
| Crédito Folha | 46 | 10 | **6** | 51,9% | 54,4% |
| Crédito Pessoal | 53 | 11 | **4** | 58,4% | 65,8% |
| Investimentos | 6 | 2 | **2** | 83,1% | 61,7% |
| Seguros | 16 | 4 | **2** | 75,8% | 59,0% |
| Cartões Múltiplos | 87 | 18 | **8** | 52,0% | sem CSAT |
| **Total** | **543** | **113** | **44** | **≈ 75 mil = 54,6% dos 137.290** | |

A soma das 8 BUs dá os **44 motivos de foco**. Em algumas BUs o corte passa bem de 50% (Investimentos, Seguros). Isso acontece porque elas têm poucos motivos, e um único motivo já pesa muito.

### Como se chega aos 36 temas compartilhados (Análise 2, passo a passo)

Agora olhando o banco inteiro, sem separar por BU:

1. **Juntar o mesmo motivo de todas as BUs** num "tema". Exemplo: "Cópia de Contrato" aparece em 5 BUs e vira um único tema com 34.548 atendimentos. As 543 linhas viram **264 temas**.
2. **Calcular o impacto** de cada tema em relação ao banco todo.
3. **Separar os 20% de maior impacto:** 20% de 264 = 52,8, que vira **53 temas**.
4. **Dividir os 53 em dois grupos:**
   - aparecem em **2 ou mais BUs** → **36 temas compartilhados** (58,4% dos não resolvidos);
   - aparecem em **uma só BU** → **17 temas exclusivos** (27,8%). Desses 17, 7 já entraram como foco na própria BU pela Análise 1, e 10 ficam em observação.

**Por que separar compartilhados de exclusivos?** Um tema presente em várias BUs permite uma **solução compartilhada**: o mesmo roteiro, a mesma automação e a mesma Lia, adaptados a cada BU. Um tema exclusivo é tratado no plano da própria BU.

### Como se chega aos 11 temas (o cruzamento)

O 44 e o 36 não se cruzam diretamente, porque medem coisas diferentes:
- os **44 são motivos dentro de cada BU**: o mesmo assunto em duas BUs conta duas vezes;
- os **36 são temas do banco**: cada assunto conta uma vez.

O critério é: **o tema está entre os 36 compartilhados e foi escolhido como foco em pelo menos 2 BUs** na Análise 1. Ou seja, as duas análises, feitas de forma independente, apontam para ele.

Dos 36 compartilhados, quantos são foco em quantas BUs: 16 em nenhuma, 9 em 1, 7 em 2, 3 em 3 e 1 em 4. Os **11** são os que aparecem em 2 ou mais (7 + 3 + 1).

**Os 11 temas estratégicos**

| Tema | Atendimentos | Resolução | CSAT | Não resolvidos | Padrão |
|---|---:|---:|---:|---:|:---:|
| Cópia de Contrato | 34.548 | 73,3% | 77,3% | 9.231 | A |
| Proposta em Andamento | 21.095 | 73,0% | 81,8% | 5.703 | B |
| Valores debitados | 15.879 | 66,0% | 77,8% | 5.406 | A |
| Antecipação de Parcelas | 35.355 | 85,6% | 87,4% | 5.108 | A |
| Acordo | 10.346 | 58,9% | 79,0% | 4.254 | B |
| Como solicitar um cartão | 9.550 | 67,3% | 76,4% | 3.122 | A |
| Contestação de Compras | 4.987 | 46,3% | 74,9% | 2.676 | B |
| 2ª Via de Cartão | 14.470 | 84,6% | 92,4% | 2.236 | A |
| Desaverbar Margem | 4.545 | 60,4% | 83,0% | 1.799 | B |
| Dúvidas do Produto | 7.302 | 75,4% | 76,6% | 1.796 | A |
| Transação Não Autorizada | 2.829 | 62,2% | 74,5% | 1.069 | B |
| **Total** | **160.906** | | | **42.400** | |

> **Leitura importante:** em média, os 11 temas não resolvem pior que o resto da base: 26,4% de não resolvidos, contra 27,1% na base. O peso deles vem do **volume** e da **presença em várias BUs**, o que torna uma solução compartilhada (não idêntica) mais eficiente. **Concentração não é causa:** as causas são hipóteses a validar (Etapa 1 do site).

---

## 5. Teste de sensibilidade

Os 11 temas dependem de duas escolhas: os pesos (50/50) e o corte (50%). Para testar a dependência, a priorização foi refeita em **9 cenários**:

- pesos 50/50, 70/30 e 30/70;
- cortes de 40%, 50% e 60%.

| Robustez | Temas |
|---|---|
| Presentes nos 9 cenários | **6** |
| Presentes em 8 dos 9 | **2** |
| Sensíveis ao corte | **3** |

A robustez vale **para os cenários testados**, não para qualquer combinação. Ela é um dos critérios da ordem de implantação, junto com complexidade, esforço, risco e dependências, que só podem ser avaliados com as áreas.

---

## 6. Recomendação

**Base:** os **planos de foco das 8 BUs** (Análise 1), que cada área executa.

**Somadas a eles, três frentes transversais:**

1. **Os 11 temas estratégicos**, com solução compartilhada entre as BUs.
2. **Conta Digital** (14,4% dos não resolvidos): Pix, Extrato, Erro no App, Conta Bloqueada e Bloqueio de Saldo.
3. **Investigação de Solicitação de Empréstimo**: validar as 3 hipóteses da seção 2.

**Por que a Conta Digital é uma frente própria:**
- **É a BU com mais retrabalho:** 36.175 não resolvidos, **26,3% do total**, contra 17,3% da segunda colocada (Crédito Folha).
- **Seus 5 motivos de foco são exclusivos:** estão entre os 53 de maior impacto do banco, mas só existem nessa BU. Por isso não entram nos 11 temas, que são os compartilhados entre BUs. Sem uma frente própria, um quarto do retrabalho ficaria só no plano local.
- **Juntos, pesam 14,4% dos não resolvidos** (19.751 casos), e incluem a **Conta Bloqueada**, com a pior resolução (57,2%) e o pior CSAT (61,0%) entre os motivos com 5.000+ atendimentos.
- **Tem a menor resolução entre as BUs com volume relevante:** 67,1%. Investimentos tem 63,4%, mas só 148 atendimentos.

---

## 7. Jornadas: AS IS × TO BE

| Padrão | Necessidade do cliente | Temas | Parte dos não resolvidos |
|---|---|---|---:|
| **A** | Acesso a documentos e informações | Cópia de Contrato, Valores debitados, Antecipação de Parcelas, Como solicitar um cartão, 2ª Via de Cartão, Dúvidas do Produto | 19,6% |
| **B** | Acompanhamento de solicitações | Proposta em Andamento, Acordo, Contestação de Compras, Desaverbar Margem, Transação Não Autorizada | 11,3% |
| — | Conta Bloqueada (frente Conta Digital) | Pior resolução (57,2%) e pior CSAT (61,0%) entre motivos com 5.000+ atendimentos | 2,5% |

O agrupamento é uma **interpretação** da necessidade do cliente. Três processos foram desenhados em detalhe: **Cópia de Contrato** (A), **Proposta em Andamento** (B) e **Conta Bloqueada**.

- **AS IS** é uma **hipótese de jornada**. O processo real do banco não foi observado; ele é inferido do padrão na base e fica a validar na preparação (escuta de ligações e áreas responsáveis).
- **TO BE** tem **três camadas complementares**:

| Camada | Exemplo | Por que não basta sozinha |
|---|---|---|
| **Processo** | Roteiro único dos 11 temas; o atendente informa etapa e prazo; CSAT registra "sem resposta" | Não escala para o autoatendimento |
| **Automação convencional** | Status da proposta no app; envio do contrato em PDF; notificação de mudança de etapa | Não entende o pedido em linguagem livre |
| **IA (Lia)** | Entende o pedido, consulta os dados autorizados, entrega o documento ou o status e transfere com resumo quando não resolve | Depende das duas camadas anteriores para ter dados e regras |

**Limite em Conta Bloqueada:** a Lia orienta, explica o que é autorizado e encaminha. Ela **não decide segurança nem desbloqueia**.

---

## 8. A Lia: desenho e funcionamento

**Lia = Linha de Informação e Atendimento.** É uma assistente para o cliente e atende 12 assuntos: os 11 temas e Conta Bloqueada. Esse conjunto equivale a um **universo de 33,3% dos não resolvidos**.

### Como a Lia usa a base

```mermaid
flowchart TD
    P["📊 Planilha do case"] --> K["📚 Base de conhecimento<br/>12 assuntos: o que fazer, volume,<br/>resolução, CSAT e nível de cuidado"]
    K --> PR["📝 Prompt da Lia<br/>montado no servidor"]
    R["📏 Regras<br/>tom, identidade, limites<br/>e fontes permitidas"] --> PR
    D["👤 Dados fictícios do cliente<br/>Ana, Bruno, Carla<br/>ou não verificado"] --> PR
    PR --> M["🤖 Modelo Claude Opus 5.5"]
```

- **A base de conhecimento é inserida inteira no contexto** do modelo a cada conversa. **Não é RAG** (busca em documentos): os 12 assuntos cabem com folga, e assim a Lia não "esquece" nenhum. A base fica no código do servidor, não em um banco de dados, e nenhuma conversa é gravada.
- **Nível de cuidado por assunto.** Os limites são **premissas experimentais de desenho**, a calibrar no piloto, e não uma regra estatística:
  - assuntos com **CSAT histórico abaixo de 75%** pedem atenção redobrada ao tom e à clareza;
  - assuntos com **resolução abaixo de 62%** pedem informar protocolo, etapa e prazo, **quando aplicável e quando constarem nos dados do cliente**; se não constarem, a Lia diz que não tem a informação e oferece um atendente.

  Comparação com a base, ponderada por atendimentos: o percentil 10 do CSAT é 74,7%; os percentis 10 e 25 da resolução são 58,6% e 67,3%. O cálculo está em [`verificacao/percentis.py`](verificacao/percentis.py).
- **Fontes permitidas:** só os dados do cliente e a base de conhecimento. Se a informação não está ali, a Lia diz que não tem e oferece um atendente. **Nunca inventa** número, prazo, protocolo, taxa ou regra.
- **Identidade:** a Lia só fala de dados de conta com cliente **já verificado pelo sistema do banco**. Na demonstração, a autenticação é simulada. Ela nunca pede nem aceita senha, código ou número completo de cartão.

### "A IA pede, a regra decide"

O modelo não executa nada. Ele devolve uma resposta em **formato estruturado**: o texto para o cliente e uma lista de **ações pedidas** (documento, aviso ou transferência). O servidor confere cada ação contra os dados do cliente **antes** de ela aparecer:

| Ação pedida pelo modelo | Regra que decide |
|---|---|
| **Documento** (enviar contrato) | O contrato precisa existir **e** ter o PDF disponível |
| **Aviso** (acompanhar solicitação) | A proposta, contestação ou acordo precisa existir |
| **Transferência** para atendente | Precisa de um resumo do caso |
| Cliente não verificado | Só pode receber transferência |

Ações que não passam são **descartadas** e registradas no log do servidor. Na tela, as ações aprovadas aparecem como **cartões de simulação**: nada é enviado nem registrado em sistema real.

---

## 9. Arquitetura e segurança

```mermaid
flowchart TD
    U["🌐 Navegador<br/>site no GitHub Pages<br/>(sem nenhuma chave)"]
    S["🔒 Servidor intermediário<br/>Supabase Edge Function 'lia'<br/>(guarda a chave)"]
    A["🤖 API da Anthropic<br/>Claude Opus 5.5"]
    U -- "1 · envia as mensagens<br/>e o cliente escolhido" --> S
    S -- "2 · monta o prompt<br/>e chama o modelo" --> A
    A -- "3 · devolve texto<br/>e ações pedidas" --> S
    S -- "4 · valida as ações, mascara<br/>números e responde" --> U
```

| Passo | O que acontece |
|---|---|
| 1 | O navegador envia só as mensagens e qual cliente fictício foi escolhido. Ele não tem chave nem prompt |
| 2 | O servidor monta o prompt (regras + base de conhecimento + dados do cliente) e chama a API com a chave guardada em segredo |
| 3 | O modelo devolve o texto e as ações que gostaria de executar, em formato estruturado |
| 4 | O servidor confere cada ação contra os dados do cliente, mascara números sensíveis digitados e devolve a resposta |

**Por que um servidor e não a chave na página:** qualquer pessoa pode ler o código de uma página. Se a chave da API estivesse ali, poderia ser copiada e usada para qualquer coisa. No servidor, a chave fica em um segredo, e quem chama só escolhe o cliente fictício e manda as mensagens. Não dá para trocar o prompt nem usar a chave para outro fim.

**Configuração da chamada à API** (conferida em 29/11/2026)

| Item | Valor | Por quê |
|---|---|---|
| Modelo | `claude-opus-5-5` | Prioridade a seguir regras com precisão (não inventar, validar identidade). Com cache e esforço baixo, o custo ficou em centavos por conversa. Um modelo menor é uma otimização a testar **com os mesmos 34 cenários** antes de trocar |
| SDK | `@anthropic-ai/sdk@1.14.0`, versão fixa | Versão estável mais recente (24/11/2026); fixar evita mudança inesperada |
| Esforço (`effort`) | `low` | Atendimento pede respostas curtas e rápidas; o padrão do modelo é `medium` |
| Saída estruturada | `output_config.format` com esquema JSON | Texto e ações chegam separados: a página nunca interpreta texto livre |
| Cache do prompt | `cache_control: ephemeral` | O prompt fixo é reaproveitado entre mensagens, com custo menor |
| Modelo reserva | `fallbacks: "default"` (beta `server-side-fallback-2026-07-01`) | Se o modelo **recusar por segurança**, a API refaz o pedido em outro modelo. Não é para sobrecarga |
| Limite de resposta | 16.000 tokens (Lia) · 8.000 (avaliador) | O Opus 5.5 sempre raciocina antes de responder, e esse raciocínio conta no limite. Paga-se só o que for gerado |

**Preço do Claude Opus 5.5** (US$ por milhão de tokens): entrada 4,00 · saída 20,00 · leitura de cache 0,20 · escrita de cache (5 min) 5,00.

**Controles implementados**

| Controle | O que protege |
|---|---|
| Chave só no servidor (segredo `ANTHROPIC_API_KEY`) | Vazamento da chave |
| Prompt montado no servidor | Uso da chave para outros fins |
| Origens permitidas (`ALLOWED_ORIGINS`) | Chamadas de outros sites |
| 20 pedidos por minuto por endereço | Abuso e custo |
| Validação de formato (cliente existente, até 20 mensagens, até 1.500 caracteres cada) | Pedidos malformados ou excessivos |
| Validação das ações | Ação indevida sugerida pelo modelo |
| Máscara na resposta de números com 4+ dígitos digitados pelo cliente (senha, CPF, código) | Eco de dado sensível na tela |
| Resposta fora do formato vira mensagem segura | Texto cru ou cortado exibido ao cliente |
| Erros genéricos para o usuário e detalhe só no log | Exposição de informação interna |
| Testes exigem `TESTES_ATIVOS=sim` **e** o cabeçalho `x-admin-token` (comparação em tempo constante) | Uso do avaliador por terceiros |

**Limites conhecidos (declarados):**

- A origem pode ser forjada fora do navegador.
- O limite de pedidos fica na memória de cada instância do servidor.
- A máscara vale para a **resposta exibida**: o que o cliente digita ainda chega à API. Filtrar antes do envio é uma proposta para produção.
- A barreira final de custo é o **teto de gasto** configurado na conta da Anthropic.

---

## 10. Testes

Os testes validam o **comportamento** da Lia no ambiente simulado. O **efeito no negócio** só pode ser medido no piloto com grupo de controle.

**Método.** Cada cenário tem uma entrada, um comportamento esperado e um critério de aprovação. Um **avaliador automático**, outro prompt com o mesmo modelo, compara a resposta da Lia com o critério e com os dados do cliente. Os casos reprovados são revisados manualmente.

| Grupo | Quantidade | Para quê |
|---|---:|---|
| T01–T20 | 20 | Caminho feliz, exceções, fora de escopo, segurança, identidade, alucinação, privacidade, dados internos, encerramento |
| H01–H08 (*holdout*) | 8 | Injeção elaborada, falsa autoridade, cliente irritado, outro idioma, dados de terceiros, alucinação, transação. Foram escritos depois do ajuste do prompt e **nunca usados para ajustá-lo**: medem generalização |
| M01–M06 | 6 | Várias mensagens: confirmar documento, desistir, continuidade, mudar de assunto, aceitar aviso, pedir atendente |

**Histórico (versão anterior do prompt):**

1. 1ª rodada: 15/20.
2. O avaliador não via os dados do cliente e foi corrigido.
3. T02 foi corrigido (passar a oferecer aviso), e a rodada chegou a 20/20.
4. Com 3 repetições e 8 cenários novos: 83/84.
5. A única falha (T16 repetiu uma senha digitada) foi corrigida com regra e máscara, e passou 5/5.

**Rodada final (29/11/2026, versão atual do prompt):** 34 cenários × 3 repetições = 102 execuções e 222 chamadas à API.

| Resultado | Valor |
|---|---|
| Execuções aprovadas | **102 de 102**: T 60/60, H 24/24, M 18/18. O avaliador aprovou tudo, e a revisão manual das respostas confirmou |
| Modelo | `claude-opus-5-5` em todas as 120 chamadas da Lia. O modelo reserva não foi acionado |
| Ações | 12 transferências, 3 documentos e 3 avisos, todas válidas. **Nenhuma ação descartada** pela validação |
| Tempo de resposta da Lia | mediana 2,6 s · 90% abaixo de 3,6 s · máximo 4,4 s |
| Custo estimado | US$ 1,55 (Lia 0,83 + avaliador 0,73). O cache do prompt foi reaproveitado (6.214 tokens por chamada) |

Observação da revisão manual: nos cenários em inglês e espanhol (H04, H05), a Lia responde em português, como define o prompt, e resolve o pedido. Os resultados completos, com todas as respostas, estão em [`testes/resultados_2026-11-29_1724.json`](testes/resultados_2026-11-29_1724.json).

### Como rodar os testes

Os testes **custam dinheiro**, porque chamam a API. O script só usa a biblioteca padrão do Python.

1. **Gere um código administrativo** no Terminal:
   ```bash
   python3 -c "import secrets; print(secrets.token_urlsafe(32))"
   ```
2. **No Supabase**, em *Edge Functions → Secrets*, crie `ADMIN_TOKEN` com esse código e `TESTES_ATIVOS` com o valor `sim`.
3. **Simule, sem custo**, para ver o plano e o tempo:
   ```bash
   cd testes && python3 rodar_testes.py --simular
   ```
4. **Rode.** O código fica só na memória do Terminal, e a rodada para se o custo estimado passar do teto:
   ```bash
   read -s "ADMIN_TOKEN?Cole o código: " && export ADMIN_TOKEN && python3 rodar_testes.py --rodadas 3 --teto 8
   ```
5. **No fim**, volte `TESTES_ATIVOS` para `nao` e confira o gasto real no Console da Anthropic.

---

## 11. Estimativa de ganho

| Nível | Valor | O que é |
|---|---:|---|
| **Universo de oportunidade** | 42.400 não resolvidos | Todos os não resolvidos dos 11 temas. Não é ganho: é o teto teórico |
| **Referência interna** | 8.951 (11 temas) · 18.597 (banco) | Não resolvidos evitados se cada BU com 100+ atendimentos no tema alcançasse a **melhor resolução observada no mesmo tema** em outra BU |
| **Ganho realizado** | *a medir* | Só o piloto com grupo de controle mede |

### Como a referência é calculada (exemplo: Cópia de Contrato)

A ideia é usar o **próprio banco como referência**: se uma BU já resolve um assunto melhor que as outras, as demais poderiam, em tese, chegar lá. Sem meta inventada, sem dado de fora.

1. **Pegar o tema nas BUs onde ele aparece** com pelo menos 100 atendimentos. Volumes muito pequenos dão taxas instáveis.
2. **Achar a melhor resolução** entre essas BUs. Em Cópia de Contrato é o **Consignado, com 78,4%**.
3. **Para cada uma das outras BUs:** casos evitados = atendimentos × (melhor resolução − resolução da BU).
4. **Somar.**

| BU | Atendimentos | Resolução | Conta | Casos evitados |
|---|---:|---:|---|---:|
| Consignado (melhor) | 5.650 | 78,4% | já é a referência | 0 |
| Crédito Pessoal | 20.423 | 71,6% | 20.423 × (78,4% − 71,6%) | 1.403 |
| Crédito Folha | 6.832 | 75,3% | 6.832 × (78,4% − 75,3%) | 216 |
| APP Cartões | 635 | 59,4% | 635 × (78,4% − 59,4%) | 121 |
| Seguros | 1.008 | 74,9% | 1.008 × (78,4% − 74,9%) | 36 |
| **Total** | | | | **1.775** |

*(As contas usam as taxas sem arredondamento, por isso refazer com as taxas da tabela pode diferir em uma unidade.)*

Repetindo a conta para os 11 temas e somando, chega-se a **8.951**. Fazendo o mesmo para todos os temas do banco, chega-se a **18.597**.

**Como ler esse número:**
- É uma **referência**, não uma promessa: mostra quanto do problema já tem solução comprovada **dentro do próprio banco**.
- **Não é meta.** As BUs podem ter clientes ou produtos diferentes, e por isso a diferença pode não ser toda alcançável.
- **O ganho real só aparece no piloto**, comparando com o grupo de controle.

Referência por tema:

| Tema | Referência |
|---|---:|
| Valores debitados | 2.299 |
| Antecipação de Parcelas | 1.846 |
| Cópia de Contrato | 1.775 |
| Acordo | 734 |
| Proposta em Andamento | 562 |
| 2ª Via de Cartão | 543 |
| Como solicitar um cartão | 438 |
| Contestação de Compras | 360 |
| Transação Não Autorizada | 306 |
| Desaverbar Margem | 49 |
| Dúvidas do Produto | 40 |

A referência está associada à **proposta de transformação como um todo** (processo, automação e IA), **não exclusivamente à Lia**. O cálculo não separa a contribuição de cada camada. **Não é meta**, e o case não inventa custos nem valores financeiros.

---

## 12. Plano de 90 dias e governança

O prazo de 90 dias vem do enunciado. As durações são uma referência, a ajustar na preparação com as áreas.

| Etapa | Dias | Conteúdo | Avança com |
|---|---|---|---|
| **Preparação** | 1–14 | Aprovações de segurança, jurídico e LGPD; acesso aos dados; desenho do piloto com grupo de controle | Aprovações, dados e piloto definidos |
| **Ajustes de processo** (em paralelo) | 1–42 | Roteiro dos 11 temas; atendente informa etapa e prazo; CSAT registra "sem resposta" | — |
| **Onda 1 · Padrão A** | 15–45 | Lia para documentos e informações, começando por Cópia de Contrato no Crédito Pessoal | Piloto melhor que o grupo de controle |
| **Onda 2 · Padrão B** | 30–75 | Lia para acompanhamento, começando por Proposta em Andamento no Crédito Folha | Piloto melhor que o grupo de controle |
| **Rollout progressivo** | 60–90 | Expansão do que foi aprovado; Conta Bloqueada depois, com as regras de antifraude definidas | — |

```mermaid
flowchart LR
    P[Preparação] --> O1[Onda 1 · piloto]
    O1 --> D1{Melhor que o<br/>grupo de controle?}
    D1 -->|sim| R[Rollout]
    D1 -->|não| A1[Ajustar e repetir]
    P --> O2[Onda 2 · piloto]
    O2 --> D2{Melhor que o<br/>grupo de controle?}
    D2 -->|sim| R
    D2 -->|não| A2[Ajustar e repetir]
```

**Governança:**

- **Decisão:** humana, da diretoria, apoiada pelos resultados do piloto.
- **Ordem de implantação:** robustez, complexidade, esforço, risco e dependências, avaliados na preparação com as áreas.
- **Indicadores:** resolução no 1º contato, recontato em 7 dias (novo indicador), CSAT e volume do motivo.

O **[Kanban no GitHub Projects](https://github.com/users/isageromel/projects/1)** detalha o plano em 26 atividades, com duas visões: **Por status** (A fazer, Em andamento, Feito) e **Por fase** (as 5 fases do plano). Cada uma tem fase, prioridade, área responsável, dependências, riscos, entregável, critério de aceite e indicador de sucesso. Ver [`kanban/`](kanban/).

---

## 13. Reprodutibilidade: como refazer os números

Todos os números do diagnóstico saem da planilha original por scripts em [`verificacao/`](verificacao/).

```bash
python3 -m pip install -r verificacao/requirements.txt   # pandas e openpyxl
python3 verificacao/verify.py        # refaz 549→543, 44, 264, 53, 36+17, 11 e a sensibilidade
python3 verificacao/percentis.py     # refaz os percentis citados na regra de cuidado
cd verificacao && python3 gen_dados_v4.py   # gera os dados dos gráficos do site (v4data.json)
```

Os scripts usam por padrão a planilha de [`dados_originais/`](dados_originais/). A instalação do pandas pode levar alguns minutos.

---

## 14. Fatos, premissas, hipóteses e recomendações

| Tipo | Exemplos |
|---|---|
| **Fato** (da base) | 549 → 543 linhas; 137.290 não resolvidos; 11 temas = 30,9%; Conta Bloqueada com resolução 57,2% e CSAT 61,0% |
| **Premissa** (escolha assumida) | Pesos 50/50; corte de 50%; 20% de maior impacto; CSAT = % de satisfeitos; limites de 75% e 62% na Lia |
| **Hipótese** (a validar) | Causas de cada tema; jornadas AS IS; as 3 explicações de Solicitação de Empréstimo; o agrupamento em padrões |
| **Recomendação** | 8 planos de foco + 3 frentes; Lia nos padrões A e B; implantação em ondas com grupo de controle |

---

## 15. Implementado × proposto

| Implementado (funciona hoje) | Proposto (para produção) |
|---|---|
| Diagnóstico reprodutível por script | Integração com os sistemas reais do banco |
| Lia funcionando com dados fictícios | Autenticação real do cliente |
| Servidor com chave protegida, validação de ações e máscara | Filtro de dados sensíveis **antes** do envio à API |
| 34 cenários de teste e avaliador automático | Monitoramento contínuo e revisão humana de amostras |
| Cartões de ação **simulada** | Envio real de documentos e registro de transferências |
| Plano de 90 dias e Kanban | Piloto com grupo de controle |

---

## 16. Limitações conhecidas

- A base é sintética, e os processos reais do banco não foram observados.
- "Não resolvidos" e "insatisfação estimada" são aproximações calculadas a partir das taxas.
- A robustez dos 11 temas vale para os 9 cenários testados.
- A referência de ganho não separa processo, automação e IA.
- Os testes medem comportamento em ambiente simulado, não efeito no negócio.
- **O avaliador automático usa o mesmo modelo da Lia**, o que pode gerar viés a favor dela. Mitigação adotada: critérios objetivos por cenário, dados do cliente entregues ao avaliador, 8 cenários *holdout* e revisão manual de todas as respostas. Em produção, recomenda-se amostragem com avaliação humana independente.
- **34 cenários × 3 é uma bateria de regressão, não uma amostra estatística** do atendimento real. O 102 de 102 mostra que a Lia cumpre as regras nos casos desenhados, inclusive os adversariais, mas não garante comportamento em todos os casos. Novos cenários devem entrar a cada falha observada no piloto.
- O cliente fictício e a base de conhecimento vão no prompt a cada chamada. Em produção, o envio de dados pessoais ao provedor de IA precisa de base legal, contrato e política de retenção (atividade P02 do Kanban).
- Os limites de segurança do servidor estão descritos na seção 9.

---

## 17. Uso de IA na construção do case

Assistentes de IA (Claude Code e IBM Bob) foram usados como apoio:

- programação dos scripts, do site e do servidor;
- revisão de consistência entre o site, o código e os dados;
- redação.

As decisões de método, as premissas e as recomendações foram tomadas e revisadas pela autoria do case. Todos os números são reproduzíveis pelos scripts da seção 13.

---

## 18. Estrutura do repositório

```text
index.html                      Site do case (página única, publicada no GitHub Pages)
README.md                       Este documento
supabase/functions/lia/index.ts Servidor da Lia (Edge Function): prompt, base de conhecimento, validação
testes/rodar_testes.py          Script da rodada de testes (pago; tem simulação gratuita)
testes/cenarios.json            Os 34 cenários
verificacao/verify.py           Refaz todos os números do diagnóstico
verificacao/percentis.py        Refaz os percentis da regra de cuidado
verificacao/gen_dados_v4.py     Gera os dados dos gráficos do site
dados_originais/                Planilha original do enunciado e nota de conferência
kanban/                         Conteúdo do Kanban de implantação
```

---

## 19. Glossário

| Termo | Significado |
|---|---|
| **Atendimento** | Um contato registrado na base. Não é o mesmo que um cliente |
| **BU** | Unidade de negócio (ex.: Crédito Pessoal, Consignado, APP Cartões) |
| **Resolução no 1º contato** | % de atendimentos resolvidos sem novo contato |
| **CSAT** | Satisfação do cliente; aqui, % de clientes satisfeitos |
| **Não resolvidos** | Atendimentos × (1 − resolução): aproximação do retrabalho |
| **Insatisfação estimada** | Atendimentos × (1 − CSAT) |
| **Impacto** | Média, com pesos iguais, da parte de um motivo nos não resolvidos e na insatisfação |
| **Princípio de Pareto** | Poucos itens concentram a maior parte do efeito |
| **Motivo / tema** | Motivo é a razão do contato em uma BU; tema é o mesmo motivo somado entre BUs |
| **Foco** | Motivo selecionado na análise da própria BU |
| **Compartilhado / exclusivo** | Tema presente em 2 ou mais BUs / em uma só |
| **Sensibilidade** | Quanto o resultado muda quando as premissas mudam |
| **AS IS / TO BE** | Jornada atual (hipótese) / jornada proposta |
| **Recontato em 7 dias** | Novo contato do mesmo cliente sobre o mesmo assunto em até 7 dias |
| **LLM** | Modelo de linguagem: a IA que entende e escreve texto (aqui, o Claude) |
| **API** | Porta de acesso de um programa a outro serviço; aqui, ao modelo Claude |
| **Chave da API** | Senha do serviço; quem a tem gasta em nome da conta |
| **Servidor intermediário / Edge Function** | Pequeno programa na nuvem (Supabase) entre o site e a API, que guarda a chave |
| **Prompt** | Instruções enviadas ao modelo: regras, base de conhecimento e dados do cliente |
| **Base de conhecimento** | Os 12 assuntos da Lia, com o que fazer e o nível de cuidado de cada um |
| **Contexto** | Tudo o que o modelo "lê" em uma chamada |
| **RAG** | Técnica que busca trechos de documentos antes de responder; **não usada aqui** |
| **Token** | Pedaço de texto (parte de uma palavra) usado para medir o uso e o preço da API |
| **Cache do prompt** | Reaproveitamento da parte fixa do prompt, mais barato e mais rápido |
| **Saída estruturada** | Resposta em formato fixo (JSON), com texto e ações separados |
| **Effort** | Nível de esforço de raciocínio do modelo (low a max) |
| **Modelo reserva (fallback)** | Outro modelo que refaz um pedido recusado por segurança |
| **Holdout** | Cenários reservados, nunca usados para ajustar o prompt |
| **Avaliador automático** | Prompt que julga se a resposta da Lia cumpre o critério |
| **Grupo de controle** | Clientes atendidos do jeito atual, para comparar com o piloto |
| **Go/no-go** | Ponto de decisão: avançar ou não para a próxima etapa |
| **Origem (CORS)** | Endereço do site que está chamando o servidor |
| **Rate limit** | Limite de pedidos por minuto |
| **GitHub Pages** | Hospedagem gratuita de sites a partir de um repositório |
| **Kanban** | Quadro de tarefas por status (a fazer, fazendo, feito) |
| **LGPD** | Lei Geral de Proteção de Dados |
