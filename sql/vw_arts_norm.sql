CREATE OR REPLACE VIEW `${BQ_PROJECT}.${BQ_DATASET}.vw_arts_norm` AS
SELECT
  CAST(NR_ART AS STRING)          AS numero_art,     
  STATUS_ART                      AS status_art,
  TIPO_ART                        AS tipo_art,
  DT_REGISTRO_ART                 AS dt_registro_art,
  CIDADE_OBRA                     AS cidade_obra,
  UF_OBRA                         AS uf_obra,

  *
EXCEPT(NR_ART, STATUS_ART, TIPO_ART, DT_REGISTRO_ART, CIDADE_OBRA, UF_OBRA);
