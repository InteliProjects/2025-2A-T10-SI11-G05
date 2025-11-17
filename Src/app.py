from fastapi import FastAPI
from pydantic import BaseModel
from tensorflow import keras
import numpy as np
import re
import uvicorn

app = FastAPI(title="API de Detecção de Fraudes em ARTs")

# ===== 1. Carregar modelo .keras =====
model = keras.models.load_model("modelo_fraude.keras")

# ===== 2. Modelo Pydantic para os dados de entrada =====
# Atualizado para receber todos os campos do formulário/JSON
class InputData(BaseModel):
    VL_PAGO: float
    UNIDADE_GRE_OBRA: str
    CIDADE_OBRA: str
    UF_OBRA: str
    TIPO_ART: str
    OBRA_SERV: str
    ATIVIDADES: str
    ANO_REG: int
    MES_REG: int

# ===== 3. Nova função de pré-processamento =====
def preprocess_data(data: InputData) -> np.ndarray:
    """
    Converte o objeto InputData em um vetor NumPy que o modelo Keras espera.
    
    ATENÇÃO: A ordem e a transformação das features aqui devem ser
    EXATAMENTE as mesmas usadas no script de treinamento do modelo.
    """
    
    # Exemplo de transformação:
    # 1. Campos numéricos são usados diretamente.
    # 2. Para campos de texto, usamos o comprimento como uma feature simples.
    
    features = [
        data.VL_PAGO,
        len(data.UNIDADE_GRE_OBRA),
        len(data.CIDADE_OBRA),
        len(data.UF_OBRA),
        len(data.TIPO_ART),
        len(data.OBRA_SERV),
        len(data.ATIVIDADES),
        data.ANO_REG,
        data.MES_REG
    ]
    
    # Converte a lista de features em um array NumPy
    vetor = np.array(features)
    
    # O modelo Keras geralmente espera uma entrada no formato (batch_size, num_features)
    # Como estamos prevendo uma única entrada, o batch_size é 1.
    return vetor.reshape(1, -1)

# ===== 4. Endpoint principal atualizado =====
@app.post("/predict")
def predict(data: InputData):
    """
    Recebe os dados da ART em JSON, pré-processa e retorna a probabilidade de fraude.
    """
    # ETAPA 1: Pré-processar os dados recebidos usando a nova função
    vetor_processado = preprocess_data(data)
    
    # ETAPA 2: Fazer a predição com o vetor numérico
    prob = float(model.predict(vetor_processado)[0][0])
    
    # ETAPA 3: Retornar o resultado
    prob_percentual = round(prob * 100, 2)
    
    return {
        "probabilidade_fraude": prob_percentual,
        "mensagem": f"A probabilidade desta ART ser fraude é de {prob_percentual}%",
        "dados_recebidos": data.dict()
    }

# ===== 5. Rota de teste =====
@app.get("/")
def home():
    return {"status": "API funcionando!"}

# ===== 6. Executar localmente =====
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)