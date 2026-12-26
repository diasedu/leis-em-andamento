-- Estrutura usada pelo pipeline (src/pipeline_votacao_senado.py) e pela API (api.py).

CREATE SCHEMA IF NOT EXISTS votacao_senado;

CREATE TABLE IF NOT EXISTS votacao_senado.votacao_senado (
    id                INTEGER      PRIMARY KEY,
    identificacao     VARCHAR(50)  NOT NULL UNIQUE,
    ementa            TEXT,
    ano               INTEGER,
    data_apresentacao DATE
);

ALTER TABLE votacao_senado.votacao_senado ADD COLUMN IF NOT EXISTS resumo TEXT;
