# Kanban · Proposta de implantação no Agibank (plano de 90 dias)

Fonte das atividades do GitHub Projects. Os prazos são uma referência, a ajustar na preparação.
**Não há nomes de pessoas, custos nem metas numéricas**: os responsáveis são áreas ou funções propostas,
e os indicadores não têm meta, porque a linha de base só existe depois da preparação.

26 atividades em 5 fases. Prioridade: Alta = bloqueia a fase ou o go/no-go; Média = importante, sem bloquear.

Os mesmos dados estão em `kanban.csv`, para abrir no Excel.

## 1 · Preparação e validação

### P01 · Aprovar escopo, governança e patrocínio do programa

- **Dias:** 1–7 · **Prioridade:** Alta · **Responsável:** Diretoria de Operações + PMO
- **Descrição e objetivo:** Formalizar o escopo (8 planos de foco + 3 frentes), o patrocinador, os papéis e o rito de decisão go/no-go.
- **Dependências:** —
- **Riscos:** Escopo amplo demais para 90 dias; decisões sem dono.
- **Entregável:** Termo de abertura com escopo, papéis e calendário de decisões.
- **Critério de aceite:** Termo aprovado pela diretoria, com patrocinador e responsáveis nomeados pelas áreas.
- **Indicadores de sucesso:** Marcos de decisão cumpridos no prazo

### P02 · Aprovação de segurança da informação, jurídico e LGPD

- **Dias:** 1–14 · **Prioridade:** Alta · **Responsável:** Segurança da Informação + Jurídico + Encarregado de dados (DPO)
- **Descrição e objetivo:** Aprovar o uso de IA com dados de clientes: base legal, retenção, dados enviados ao modelo, controles e testes de segurança.
- **Dependências:** P01
- **Riscos:** Atraso na aprovação bloqueia as ondas; exigências novas de controle.
- **Entregável:** Parecer de segurança e LGPD com controles obrigatórios.
- **Critério de aceite:** Parecer favorável registrado; controles obrigatórios incluídos no backlog.
- **Indicadores de sucesso:** Controles obrigatórios implementados / previstos

### P03 · Acesso aos dados e às integrações necessárias

- **Dias:** 1–14 · **Prioridade:** Alta · **Responsável:** TI / Arquitetura + Dados
- **Descrição e objetivo:** Garantir acesso seguro aos dados que a Lia consulta (contratos e PDFs, propostas e etapas, débitos) e aos dados de atendimento para medir o piloto.
- **Dependências:** P02
- **Riscos:** Sistemas legados sem interface de consulta; dados incompletos.
- **Entregável:** Mapa de sistemas e interfaces, com acessos liberados em ambiente de teste.
- **Critério de aceite:** Consultas de contrato e de proposta funcionando em ambiente de teste.
- **Indicadores de sucesso:** Disponibilidade das integrações

### P04 · Desenhar o piloto com grupo de controle

- **Dias:** 1–14 · **Prioridade:** Alta · **Responsável:** Dados / Analytics + Excelência Operacional
- **Descrição e objetivo:** Definir amostra, grupo de controle, período, indicadores e regra de go/no-go de cada onda.
- **Dependências:** P03
- **Riscos:** Amostra pequena demais para concluir; contaminação entre grupos.
- **Entregável:** Plano de experimento por onda.
- **Critério de aceite:** Plano aprovado, com indicadores, linha de base e regra de decisão definidos antes do início.
- **Indicadores de sucesso:** Resolução no 1º contato; recontato em 7 dias; CSAT; volume do motivo

### P05 · Validar as hipóteses de causa dos 11 temas

- **Dias:** 1–14 · **Prioridade:** Alta · **Responsável:** Excelência Operacional + BUs envolvidas
- **Descrição e objetivo:** Confirmar ou descartar as hipóteses de causa e as jornadas AS IS (escuta de ligações, áreas responsáveis, dados de recontato).
- **Dependências:** P03
- **Riscos:** Hipótese errada leva a solução errada.
- **Entregável:** Hipóteses confirmadas ou descartadas, com evidência por tema.
- **Critério de aceite:** Cada um dos 11 temas com hipótese confirmada, ajustada ou descartada.
- **Indicadores de sucesso:** Recontato em 7 dias por tema (linha de base)

### P06 · Definir a ordem de implantação

- **Dias:** 8–14 · **Prioridade:** Alta · **Responsável:** PMO + BUs + TI
- **Descrição e objetivo:** Combinar a robustez da priorização com complexidade, esforço, risco e dependências, avaliados com as áreas.
- **Dependências:** P03, P05
- **Riscos:** Ordem definida só pelo volume, sem considerar viabilidade.
- **Entregável:** Ordem de implantação validada.
- **Critério de aceite:** Ordem aprovada no rito de governança.
- **Indicadores de sucesso:** —

### P07 · Investigar o padrão atípico de Solicitação de Empréstimo

- **Dias:** 1–30 · **Prioridade:** Média · **Responsável:** Dados + BUs de crédito
- **Descrição e objetivo:** Testar as 3 hipóteses: pesquisa não enviada; 'sem resposta' gravado como 0; registro de contratação e não de atendimento.
- **Dependências:** P03
- **Riscos:** Conclusão errada sobre 38% da base recebida.
- **Entregável:** Nota técnica com a explicação confirmada.
- **Critério de aceite:** Hipótese confirmada com dado do sistema de origem; decisão sobre incluir ou não o motivo na priorização.
- **Indicadores de sucesso:** Taxa de envio e de resposta da pesquisa

## 2 · Melhorias de processo

### M01 · Roteiro único de atendimento dos 11 temas

- **Dias:** 1–42 · **Prioridade:** Alta · **Responsável:** Excelência Operacional + Treinamento
- **Descrição e objetivo:** Padronizar o que o atendente faz em cada tema (solução compartilhada, não idêntica entre BUs).
- **Dependências:** P05
- **Riscos:** Baixa adesão; roteiro genérico demais.
- **Entregável:** Roteiros publicados e equipes treinadas.
- **Critério de aceite:** Roteiros aprovados pelas BUs e equipes treinadas.
- **Indicadores de sucesso:** Resolução no 1º contato; recontato em 7 dias; CSAT; volume do motivo

### M02 · Atendente informa etapa e prazo nas solicitações (Padrão B)

- **Dias:** 1–42 · **Prioridade:** Alta · **Responsável:** Operações de atendimento + TI
- **Descrição e objetivo:** Garantir que o atendente veja e informe a etapa e o prazo de propostas, contestações e acordos.
- **Dependências:** P03
- **Riscos:** Atendente sem acesso ao status.
- **Entregável:** Tela ou consulta de status disponível ao atendente.
- **Critério de aceite:** Status visível para o atendente nos temas do Padrão B.
- **Indicadores de sucesso:** Recontato em 7 dias; resolução no 1º contato

### M03 · CSAT com a opção 'sem resposta'

- **Dias:** 1–21 · **Prioridade:** Média · **Responsável:** Experiência do Cliente (CX) + Dados
- **Descrição e objetivo:** Separar 'sem resposta' de 'insatisfeito' na pesquisa, para medir o CSAT corretamente.
- **Dependências:** P07
- **Riscos:** Série histórica deixa de ser comparável.
- **Entregável:** Pesquisa ajustada e regra de cálculo documentada.
- **Critério de aceite:** CSAT calculado sem contar 'sem resposta' como zero.
- **Indicadores de sucesso:** CSAT

### M04 · Medir o recontato em 7 dias

- **Dias:** 1–21 · **Prioridade:** Alta · **Responsável:** Dados / Analytics
- **Descrição e objetivo:** Criar o indicador que mede, de fato, o retrabalho (hoje estimado pela resolução).
- **Dependências:** P03
- **Riscos:** Dificuldade de ligar contatos ao mesmo cliente e assunto.
- **Entregável:** Indicador calculado por tema e BU.
- **Critério de aceite:** Indicador disponível com linha de base antes das ondas.
- **Indicadores de sucesso:** Recontato em 7 dias

### M05 · Executar os planos de foco das 8 BUs

- **Dias:** 1–90 · **Prioridade:** Alta · **Responsável:** Gestores das 8 BUs + PMO
- **Descrição e objetivo:** Cada BU trata os seus motivos de foco (Análise 1), além das frentes transversais.
- **Dependências:** P01
- **Riscos:** Planos competindo por recursos com as frentes transversais.
- **Entregável:** Planos de ação por BU com responsáveis e prazos.
- **Critério de aceite:** Planos aprovados e acompanhados no rito de governança.
- **Indicadores de sucesso:** Resolução no 1º contato; recontato em 7 dias; CSAT; volume do motivo

## 3 · Onda 1 · Padrão A

### O101 · Adaptar a base de conhecimento e as regras do Padrão A

- **Dias:** 15–25 · **Prioridade:** Alta · **Responsável:** Excelência Operacional + Produto digital
- **Descrição e objetivo:** Ajustar a base da Lia aos processos reais validados em P05 (Cópia de Contrato e demais temas do Padrão A).
- **Dependências:** P05
- **Riscos:** Base desatualizada em relação ao processo real.
- **Entregável:** Base de conhecimento revisada e aprovada pelas áreas.
- **Critério de aceite:** Base aprovada pela BU e por Compliance.
- **Indicadores de sucesso:** —

### O102 · Integrar a Lia ao repositório de contratos (Crédito Pessoal)

- **Dias:** 15–30 · **Prioridade:** Alta · **Responsável:** TI / Engenharia
- **Descrição e objetivo:** Permitir que a Lia confira e envie o contrato real, com autenticação real do cliente.
- **Dependências:** P02, P03
- **Riscos:** Falha de integração; exposição de dados.
- **Entregável:** Integração em ambiente de homologação.
- **Critério de aceite:** Envio de contrato funcionando em homologação, com controles de P02.
- **Indicadores de sucesso:** Taxa de erro de envio

### O103 · Testes de comportamento e de segurança antes do piloto

- **Dias:** 25–30 · **Prioridade:** Alta · **Responsável:** Qualidade (QA) + Segurança da Informação
- **Descrição e objetivo:** Repetir e ampliar os cenários de teste (caminho feliz, exceções, segurança, várias mensagens) com dados de homologação.
- **Dependências:** O101, O102
- **Riscos:** Comportamento indevido não detectado.
- **Entregável:** Relatório de testes com falhas e correções.
- **Critério de aceite:** Nenhuma falha crítica aberta; aprovação de Segurança.
- **Indicadores de sucesso:** % de cenários aprovados

### O104 · Piloto: Cópia de Contrato no Crédito Pessoal

- **Dias:** 30–45 · **Prioridade:** Alta · **Responsável:** Operações + Dados / Analytics
- **Descrição e objetivo:** Rodar a Lia com parte dos clientes e comparar com o grupo de controle.
- **Dependências:** O103, P04
- **Riscos:** Efeito pequeno demais para medir; incidentes com clientes.
- **Entregável:** Resultados do piloto contra o grupo de controle.
- **Critério de aceite:** Piloto executado conforme o plano de P04.
- **Indicadores de sucesso:** Resolução no 1º contato; recontato em 7 dias; CSAT; volume do motivo

### O105 · Decisão go/no-go da Onda 1

- **Dias:** 45 · **Prioridade:** Alta · **Responsável:** Diretoria + PMO
- **Descrição e objetivo:** Decidir se a Onda 1 avança para o rollout.
- **Dependências:** O104
- **Riscos:** Decisão sem dados suficientes.
- **Entregável:** Ata de decisão.
- **Critério de aceite:** Decisão registrada com base na regra definida em P04.
- **Indicadores de sucesso:** Resolução no 1º contato; recontato em 7 dias; CSAT; volume do motivo

## 4 · Onda 2 · Padrão B

### O201 · Integrar o status de propostas (Crédito Folha)

- **Dias:** 30–50 · **Prioridade:** Alta · **Responsável:** TI / Engenharia
- **Descrição e objetivo:** Permitir que a Lia consulte a etapa e o prazo reais das propostas.
- **Dependências:** P03, M02
- **Riscos:** Etapas externas (averbação, análise) sem dado disponível.
- **Entregável:** Integração em homologação.
- **Critério de aceite:** Consulta de status funcionando em homologação.
- **Indicadores de sucesso:** Disponibilidade da integração

### O202 · Notificação de mudança de etapa (automação)

- **Dias:** 30–60 · **Prioridade:** Média · **Responsável:** Produto digital + TI
- **Descrição e objetivo:** Avisar o cliente quando a solicitação muda de etapa, antes que ele precise perguntar.
- **Dependências:** O201
- **Riscos:** Excesso de notificações.
- **Entregável:** Notificação ativa para propostas.
- **Critério de aceite:** Notificações enviadas corretamente em homologação.
- **Indicadores de sucesso:** Recontato em 7 dias

### O203 · Testes e piloto: Proposta em Andamento no Crédito Folha

- **Dias:** 50–75 · **Prioridade:** Alta · **Responsável:** QA + Operações + Dados / Analytics
- **Descrição e objetivo:** Testar e pilotar a Lia no Padrão B, com grupo de controle.
- **Dependências:** O201, O202, P04
- **Riscos:** Mesmos riscos da Onda 1; dependência de terceiros.
- **Entregável:** Resultados do piloto contra o grupo de controle.
- **Critério de aceite:** Testes aprovados e piloto executado conforme o plano.
- **Indicadores de sucesso:** Resolução no 1º contato; recontato em 7 dias; CSAT; volume do motivo

### O204 · Decisão go/no-go da Onda 2

- **Dias:** 75 · **Prioridade:** Alta · **Responsável:** Diretoria + PMO
- **Descrição e objetivo:** Decidir se a Onda 2 avança para o rollout.
- **Dependências:** O203
- **Riscos:** Decisão sem dados suficientes.
- **Entregável:** Ata de decisão.
- **Critério de aceite:** Decisão registrada com base na regra definida em P04.
- **Indicadores de sucesso:** Resolução no 1º contato; recontato em 7 dias; CSAT; volume do motivo

## 5 · Expansão e melhoria contínua

### E01 · Rollout progressivo do que foi aprovado

- **Dias:** 60–90 · **Prioridade:** Alta · **Responsável:** PMO + BUs + TI
- **Descrição e objetivo:** Expandir para outras BUs e temas do mesmo padrão, em etapas.
- **Dependências:** O105, O204
- **Riscos:** Expansão rápida demais; perda de qualidade.
- **Entregável:** Plano de expansão em execução.
- **Critério de aceite:** Cada expansão com indicadores acompanhados e sem incidente crítico.
- **Indicadores de sucesso:** Resolução no 1º contato; recontato em 7 dias; CSAT; volume do motivo

### E02 · Conta Bloqueada com as regras de antifraude

- **Dias:** 60–90 · **Prioridade:** Média · **Responsável:** Antifraude + Segurança da Informação + Produto
- **Descrição e objetivo:** Definir o que a Lia pode explicar e encaminhar (ela não decide segurança nem desbloqueia).
- **Dependências:** P02, E01
- **Riscos:** Revelar regras de antifraude; risco de fraude.
- **Entregável:** Regras aprovadas e cenários de teste específicos.
- **Critério de aceite:** Aprovação de Antifraude e Segurança.
- **Indicadores de sucesso:** Resolução no 1º contato; recontato em 7 dias; CSAT; volume do motivo

### E03 · Diagnóstico detalhado da frente Conta Digital

- **Dias:** 60–90 · **Prioridade:** Média · **Responsável:** Excelência Operacional + BU Conta Digital
- **Descrição e objetivo:** Aprofundar Pix, Extrato, Erro no App, Conta Bloqueada e Bloqueio de Saldo.
- **Dependências:** P05
- **Riscos:** Frente sem dono.
- **Entregável:** Diagnóstico e plano da frente.
- **Critério de aceite:** Plano aprovado no rito de governança.
- **Indicadores de sucesso:** Resolução no 1º contato; recontato em 7 dias; CSAT; volume do motivo

### E04 · Monitoramento contínuo e revisão de conversas

- **Dias:** 45–90 · **Prioridade:** Alta · **Responsável:** Qualidade / CX + Excelência Operacional
- **Descrição e objetivo:** Revisar amostras de conversas, falhas e transferências; manter a base de conhecimento atualizada.
- **Dependências:** O104
- **Riscos:** Degradação silenciosa da qualidade.
- **Entregável:** Rotina de revisão com registro de falhas e correções.
- **Critério de aceite:** Rotina ativa com responsáveis e periodicidade definidos.
- **Indicadores de sucesso:** % de conversas transferidas; falhas por tipo

### E05 · Recalibrar os limites de cuidado da Lia

- **Dias:** 60–90 · **Prioridade:** Média · **Responsável:** Dados / Analytics + Excelência Operacional
- **Descrição e objetivo:** Revisar os limites de 75% (CSAT) e 62% (resolução), que hoje são premissas experimentais, com os dados do piloto.
- **Dependências:** O104
- **Riscos:** Limites mal calibrados geram excesso ou falta de cuidado.
- **Entregável:** Limites revisados e documentados.
- **Critério de aceite:** Decisão registrada com base nos dados do piloto.
- **Indicadores de sucesso:** CSAT; resolução no 1º contato
