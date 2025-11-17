CREATE OR REPLACE VIEW `${BQ_PROJECT}.${BQ_DATASET}.vw_processos_norm` AS
SELECT
  arquivo, gcs_uri, num_paginas_pdf, paginas_usadas, ocr_text_uri, extracted_at,
  protocolo, numero_art,
  autuado_nome, autuado_profissao, creasp, cpf,
  endereco_rua, endereco_bairro, endereco_cidade, endereco_uf, endereco_cep,
  atividade_irregular, lei_infringida, numero_lei,
  valor_multa, moeda, valor_multa_extenso,
  prazo_defesa_dias, data_lavratura, local_lavratura,
  agente_fiscal_nome, agente_fiscal_reg, unidade_fiscal,
  foi_condenado, tipo_nulidade, observacoes,
  valor_multa_num, numero_art_antigo, numero_art_novo,
  arts_all, n_arts, tem_varias_arts,
  fraude
FROM `${BQ_PROJECT}.${BQ_DATASET}.processos_merged`;
