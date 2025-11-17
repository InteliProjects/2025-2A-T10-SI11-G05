# Modelo de Detecção de Fraudes — Artefato de Produção (FastAPI)

Este documento entrega um **modelo de detecção de fraudes pronto para produção**, acompanhado de uma **API FastAPI** e de um **guia de uso** com exemplos práticos.
O objetivo é permitir que o parceiro integre o modelo de forma simples nos seus ambientes (Lovable/Render).

## Entregáveis

* **Modelo Persistido**

  * `artifacts/mlp_art.keras` — modelo Keras (MLP).
  * `artifacts/preprocessors.joblib` — pré-processador **ajustado** (imputação de nulos, TF-IDF + SVD/normalização).
  * `artifacts/calibration.joblib` — **opcional** (calibração Platt para probabilidade).
* **API desenvolvida**: `app.py` (FastAPI) — pronta para rodar localmente e para **deploy no Render**.
* **Guia de Utilização**: este README — instalação, configuração, **chamadas de exemplo** e **interpretação** da saída.

> Observação: conforme orientação do projeto, o formato do modelo pode ser escolhido pelo grupo. Mantivemos o **modelo em `.keras`** e os componentes auxiliares em **`.joblib`**, que é o mais prático para scikit-learn.


## Estrutura

```
art_model_release/
├─ app.py                 # API FastAPI
├─ requirements.txt       # dependências
├─ render.yaml            # blueprint de deploy no Render
├─ sample_request.json    # exemplo de requisição
└─ artifacts/
   ├─ preprocessors.joblib
   ├─ mlp_art.keras
   └─ calibration.joblib  # opcional
```

* O **pré-processador** já trata **campos nulos** (aceita `null`/ausentes).
* O **calibrador** (se presente) transforma o score do MLP em **probabilidade calibrada**.


## Instalação (local)

```bash
pip install -r requirements.txt
```

Copie os artefatos reais para a pasta `artifacts/`:

```
artifacts/
 ├─ preprocessors.joblib
 ├─ mlp_art.keras
 └─ calibration.joblib   # (opcional)
```

## Executar a API (local)

```bash
export ARTIFACTS_DIR=artifacts
export THRESHOLD=0.55           # corte para classificar fraude
# export DISABLE_CALIBRATION=true   # se quiser ignorar calibration.joblib
uvicorn app:app --host 0.0.0.0 --port 8080
```

Endpoints:

* `GET /health` → status
* `GET /metadata` → threshold e se há calibrador
* `POST /predict` → faz a predição (veja o esquema abaixo)
* `GET /docs` → Swagger


## API — Esquema de Entrada e Saída

### Requisição (`POST /predict`)

Todos os campos são **opcionais** e podem ser `null`.

```json
{
  "NR_ART": "123456",
  "TIPO_ART": "ART Obra",
  "OBRA_SERV": "Reforma",
  "VL_PAGO": 1500.0,
  "CIDADE_OBRA": "Curitiba",
  "UF_OBRA": "PR",
  "CIDADE_PROF": "Curitiba",
  "UF_PROF": "PR",
  "OBSERVACAO_ART": "regularizacao"
}
```

### Resposta

```json
{
  "nr_art": "123456",
  "prob_fraude": 0.2371,
  "pred_fraude": 0,
  "threshold": 0.55
}
```

* `prob_fraude`: probabilidade entre 0 e 1 (calibrada se houver `calibration.joblib`).
* `pred_fraude`: 1 se `prob_fraude >= threshold`, senão 0.
* `threshold`: corte usado na decisão (configurável via env var `THRESHOLD`).


## Exemplos de Uso (testes)

### Via cURL (arquivo de exemplo)

```bash
curl -s -X POST http://localhost:8080/predict \
  -H "Content-Type: application/json" \
  -d @sample_request.json | jq .
```

### Via cURL (testando **nulos**)

```bash
curl -s -X POST http://localhost:8080/predict \
  -H "Content-Type: application/json" \
  -d '{
    "NR_ART": "TST-NULLS",
    "TIPO_ART": null,
    "OBRA_SERV": null,
    "VL_PAGO": null,
    "CIDADE_OBRA": null,
    "UF_OBRA": null,
    "CIDADE_PROF": null,
    "UF_PROF": null,
    "OBSERVACAO_ART": null
  }' | jq .
```

### Via Python

```python
import requests, json
payload = json.load(open("sample_request.json"))
r = requests.post("http://localhost:8080/predict", json=payload, timeout=60)
print(r.json())
```

**Interpretação**: use `prob_fraude` para ranking/priorização e `pred_fraude` para decisão binária (usando o `threshold` definido).

## 🚀 Deploy no Render (para usar no Lovable)

### Opção A — com `render.yaml` (recomendada)

1. Suba os arquivos para um repositório (GitHub/GitLab).
2. Crie um **Web Service** no Render apontando para o repositório.
3. O Render lerá o `render.yaml` com:

   * Build: `pip install -r requirements.txt`
   * Start: `uvicorn app:app --host 0.0.0.0 --port $PORT`
   * Env Vars:
     `ARTIFACTS_DIR=artifacts`, `THRESHOLD=0.55`, `DISABLE_CALIBRATION=false`
4. Garanta que os **artefatos** estão na pasta `artifacts/` do repo (ou use Secret Files/Volumes).
5. Teste:

   * `GET https://<seu-servico>.onrender.com/health`
   * `POST https://<seu-servico>.onrender.com/predict`

### Opção B — manual (sem `render.yaml`)

* Build: `pip install -r requirements.txt`
* Start: `uvicorn app:app --host 0.0.0.0 --port $PORT`
* Env: `ARTIFACTS_DIR=artifacts`, `THRESHOLD=0.55`, `DISABLE_CALIBRATION=false`

### Integração no Lovable

* Configure um conector HTTP apontando para `POST /predict` do serviço no Render.
* Use o JSON de **entrada** acima como contrato; campos faltantes são aceitos.


## Boas Práticas

* **Coerência de artefatos**: o `preprocessors.joblib` deve ser o mesmo usado no treino do `mlp_art.keras`.
* **Dimensão incompatível** ao prever → reexporte o pré do notebook de treino correto.
* **Sem calibrador**?

  * Remova `calibration.joblib` **ou** defina `DISABLE_CALIBRATION=true`.
* **Ajustar o threshold** (meta de negócio): altere a env var `THRESHOLD` (ex.: `0.55`).


### Como **testar a API** (resumo rápido)

**Local**

```bash
pip install -r requirements.txt
export ARTIFACTS_DIR=artifacts
export THRESHOLD=0.55
uvicorn app:app --host 0.0.0.0 --port 8080
curl -s http://localhost:8080/health
curl -s -X POST http://localhost:8080/predict -H "Content-Type: application/json" -d @sample_request.json
```

**Render**

```bash
# após o deploy
curl -s https://<seu-servico>.onrender.com/health
curl -s -X POST https://<seu-servico>.onrender.com/predict \
  -H "Content-Type: application/json" -d @sample_request.json
```
