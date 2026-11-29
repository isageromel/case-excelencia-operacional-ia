# Base original do case

`Base_de_dados_SINTETICA.xlsx` é a planilha oficial do enunciado (https://especialistacase.netlify.app/downloads/Base_de_dados_SINTETICA.xlsx),
baixada de novo em 29/11/2026 e conferida byte a byte (mesmo SHA-256 do arquivo oficial):

    0f048da31b3c083a26b8cd59b9069af3c0d19d3101b826763a91928460c4457f

Base 100% sintética: os números não representam a operação real do Agibank.

Observação: havia, em `Downloads`, uma segunda cópia (`Base_de_dados_SINTETICA.xlsx`, SHA-256 `f2e19004…3624dd`) com a coluna "% Atendidas"
preenchida (valores calculados salvos pelo Excel). Os dados das duas são idênticos (549 linhas, 818.430 atendimentos, mesma aba, motivo,
atendimentos, resolução e CSAT em todas as linhas). O arquivo `Base_de_dados_SINTETICA_com_metricas.xlsx` (pasta principal) é derivado e
tem colunas diferentes; por isso o `verify.py` não roda com ele.
