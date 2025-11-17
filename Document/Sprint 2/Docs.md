# Sumário
- [1 Modelo de Rede Neural](#1-modelo-de-rede-neural)
  - [1.1 Introdução](#11-introdução)
  - [1.X Conclusão](#12-conclusão)
- [2 User Stories](#2-user-stories)
  - [2.1 Introdução](#21-introdução)
  - [2.X Conclusão](#22-conclusão)
- [3 Wireframe](#3-wireframe)
  - [3.1 Introdução](#31-introdução)
  - [3.X Conclusão](#32-conclusão)

# 1. Modelo de Rede Neural

O presente artefato consolida o processo de preparação de dados, enriquecimento com informações de processos, construção de rótulos, criação das bases de modelagem e desenvolvimento/avaliação de modelos (baseline e MLP) para detecção de fraude em ARTs. Inclui justificativas técnicas e de negócio, hiperparâmetros e próximos passos.

## Contexto e Objetivo

* **Problema**: identificar ARTs potencialmente fraudulentas, preferencialmente **na emissão**, para priorizar fiscalização e reduzir perdas.
* **Fontes**: `arts_parquet` (ARTs) e `processos_merged` (texto/decisões de processos via OCR).
* **Visão**: usar o histórico de processos para **rotular** casos e treinar modelos que ranqueiem novas ARTs por risco, **sem** variáveis pós-evento.
* **Referências de notebook**: *Processos\_Extração.ipynb*, cél. **3–14** (pipeline OCR); *ARTs\_Extração.ipynb*, cél. **3–7** (preparo ARTs).

## Reextração/OCR — Nova Regra de Negócio

O processo de extração foi refeito com o objetivo de reduzir tempo de OCR e capturar o nº da ART corretamente, o que falhou na extração anterior e o motivo da infração.

**Regra implementada**

1. **10% das páginas iniciais** + **15% das páginas finais** (mínimo 1 página por bloco).
2. **Busca do nº da ART**: regex de **17 dígitos** (texto normalizado para apenas dígitos), por exemplo:

   ```
   \b\d{17}\b
   ```
3. **Extrações complementares**: *atividade irregular*, *lei/artigo infringido*, valores e observações relevantes.

**Racional de negócio**: decisões costumam estar em **miolo/final**; a qualificação da conduta, no **início**. O recorte 10%+15% equilibra custo e cobertura.

**Validações**: `num_paginas_pdf`, `paginas_usadas`, `ocr_text_uri` registrados em `processos_merged`.
**Notebook**: *Processos\_Extração.ipynb*, cél. **6, 9, 12**.


## Construção do rótulo fraude (0/1)

O rótulo foi construindo com base na coluna: `atividade_irregular` em `processos_merged`.

**Procedimento**

1. Exportar `atividade_irregular` para CSV.
2. **Categorização semântica** (ChatGPT) → motivos principais (“ART inidônea”, “falta de vínculo”, “documento falso”, “nulidade formal”…).
3. **Mapeamento**: `fraude = 1` quando a categoria implica fraude/nulidade; `0` caso contrário.
4. Gravar `fraude` em `processos_merged` e **propagar** para `arts_parquet` e `art_em_comum` quando houver match por ART-17.

**Padrão**: `fraude` **inteiro 0/1**.
**Notebooks**: *Processos\_Extração.ipynb*, cél. **13–14**; *Modelos Processos.ipynb*, cél. **4–6**.

## Tabelas finais e a **interseção**

> **As três tabelas no fim do processo são:**
> 1. **`art_em_comum`** — join entre ARTs e processos por ART-17. **Contém 70 linhas** (interseção efetiva).
> 2. **`arts_parquet`** — tabela original de ARTs, **enriquecida** com campos `_proc` **somente** quando há correspondência de número (nesses casos, 70).
> 3. **`processos_merged`** — tabela de processos **original** (sem join) usada para os modelos “base processos”.

**Implicações**

* **`art_em_comum` (n=70)** é **pequena**: por isso, não foi usada como base primária de treino; serve para auditoria e verificação de rótulo/motivo.
  
* Os modelos foram treinados em **bases separadas**:

  * **Modelo “base processos”**: usa `processos_merged` puro (sem join).
  * **Modelo “base ARTs”**: usa `arts_parquet` (emissão-safe), com enriquecimento `_proc` apenas onde houve match.

**Notebooks**: *ARTs\_Extração.ipynb*, cél. **8–10** (normalização/join); *Modelos ARTs.ipynb*, cél. **8–9** (checagens de interseção).

> **Nota de negócio**: Dado o tamanho **n=70**, o time está avaliando **se vale a pena** usar `art_em_comum` diretamente para modelagem; por ora, ela é **tabela de auditoria**.

## Bases de modelagem e antivazamento

* **Filtro temporal**: `DT_REGISTRO_ART ≥ 2022` (datas normalizadas).
* **Balanceamento**: undersampling de negativos **no BigQuery** (≈1:1).
* **Antivazamento**:

  * **GroupShuffleSplit** por **NR\_ART** (80/20) — impede mesma ART em treino e teste;
  * Exclusão de **pós-evento** (ex.: `STATUS_ART`, `DT_BAIXA`, `MOTIVO_BAIXA`, campos `*_proc` etc.) quando o objetivo é predição **na emissão**.

**Features (emissão-safe, `arts_parquet`)**

* **Numéricas**: `VL_PAGO`
* **Categóricas**: `UNIDADE_GRE_OBRA`, `CIDADE_OBRA`, `UF_OBRA`, `TIPO_ART`, `OBRA_SERV`, `ANO_REG`, `MES_REG`
* **Texto**: `ATIVIDADES` → **TF-IDF (1–2-gram, max \~1.5–2k)** → **SVD (64)** (vetor denso)
* **Target**: `fraude` (0/1)

**Features (base `processos_merged`)**

* Atributos textuais/estruturados próprios dos processos (para modelos “base processos”).

**Notebooks**: *Modelos ARTs.ipynb*, cél. **10–22** e **16–18** (split); *Modelos Processos.ipynb*, cél. **7–12**.

## Modelos, Hiperparâmetros e Justificativas

### Regressão Logística (baseline)

**O que é:** Classificador binário que modela o **logito** da probabilidade por uma combinação linear dos atributos, seguida de **função logística (sigmoide)**. Treinado por **máxima verossimilhança**; caso clássico de **GLM** com link logit.
**Por que usar:** Interpretável, rápido, robusto e retorna **probabilidades**. Limitações: assume relação linear no logit e é sensível a outliers/multicolinearidade.

**Notebooks**: *Modelos ARTs.ipynb*, cél. **23–24**; *Modelos Processos.ipynb*, cél. **13–15**.

### Rede Neural MLP (Perceptron Multicamadas)

**O que é:** Rede *feed-forward* com camadas densas e ativações **não lineares** (ex.: ReLU), treinada por **retropropagação do erro (backpropagation)**. Capaz de capturar interações complexas e separar dados **não linearmente separáveis**.
**Por que usar:** Explorar ganhos sobre o baseline linear em presença de interações e padrões mais complexos.

**Notebooks**: *Modelos ARTs.ipynb*, cél. **25–27**; *Modelos Processos.ipynb*, cél. **16–19** (variação Keras).

## Resultados & Interpretação

### **Base Processos** 

* **Logistic Regression**: ROC-AUC ≈ **0,966**; F1(1) ≈ **0,882** — bom ranqueamento; amostra pequena (maior variância).
* **Decision Tree**: ROC-AUC ≈ **0,964**; F1(1) ≈ **0,950** — provável **overfit** pela amostra.
* **NN (Keras)**: ROC-AUC ≈ **0,835**; F1(1) ≈ **0,643** — maior **recall** (≈0,78) com precisão menor (útil para triagem).

### Base ARTs (emissão-safe)

* **Baseline (Logística)**: ROC-AUC ≈ **0,79**; PR-AUC ≈ **0,80**; F1(1) ≈ **0,68–0,70**.
* **MLP**: ROC-AUC ≈ **0,80**; PR-AUC ≈ **0,81**; F1(1) ≈ **0,70–0,71**.

**Leitura**: ambos **ranqueiam com utilidade** (AUC \~0,8). Em produção (prevalência menor), calibrar **limiar** para o **recall** alvo e capacidade de triagem.
**Notebooks**: *Modelos Processos.ipynb*, cél. **20–23**; *Modelos ARTs.ipynb*, cél. **28–32**.

## Arquitetura do Projeto

1. **Ingestão**: PDFs → GCS; metadados em `processos_merged`.
2. **OCR/Parsing**: regra 10%+15%; regex ART-17; extração de campos.
3. **Enriquecimento**: join processos↔ART por ART-17; atualização de `_proc` + `fraude` em `arts_parquet` e `art_em_comum` (**n=70**).
4. **Feature store (BQ)**: normalização de datas, filtro ≥2022, **undersampling**.
5. **Modelagem**: pipelines (OHE/TF-IDF/SVD), **Baseline/MLP**, split por **NR\_ART**.
6. **Operação (futuro)**: BQML/Vertex para scoring; dashboard (drift/alertas).
   **Notebooks**: *ARTs\_Extração.ipynb*, cél. **3–10**; *Processos\_Extração.ipynb*, cél. **3–14**; *Modelos ARTs.ipynb*, cél. **10–32**; *Modelos Processos.ipynb*, cél. **4–23**.


## O que deu certo, o que deu errado, melhorias e próximos passos

**Acertos**

* Enriquecimento **sem criar novas tabelas**.
* Regra de OCR 10%+15% + regex ART-17 ⇒ **eficiência** com boa cobertura.
* Antivazamento (split por ART) + remoção de pós-evento.
* Undersampling no BQ ⇒ notebooks estáveis.

**Armadilhas**

* Métricas “perfeitas” (AUC=1,0) ao incluir **pós-evento** (ex.: `STATUS_ART`, `DT_BAIXA`, `observacoes_proc`).
* **Interseção pequena**: `art_em_comum` tem **70** linhas — inviável como base primária.

**Melhorias**

* **Calibração de limiar** (isotônica/Platt) com prevalência real;
* **Features de agregação** por CREASP/contratante/cidade;
* Limpeza de texto (lower/stopwords/acentos) e n-grams de domínio;
* *K-fold* por **NR\_ART** para reduzir variância.

**Próximos passos**

1. Treinar/avaliar outras opções de modelos (com/sem texto) em `arts_parquet` e `processos_merged`.
2. Entregar **curvas PR/ROC** e tabela **limiar vs. recall/precisão** para decisão.
3. Avaliar com orientador e parceiro CREA SP na próxima entrega de sprint.

## Rede Neural Artificial 

**Arquitetura (MLP)**: entrada densa após `OHE` (categorias) + `SVD(64)` (texto); ocultas **256 → 128** (ReLU); saída sigmoide.
**Hiperparâmetros**: `hidden_layer_sizes=(256,128)`, `alpha=1e-4`, `learning_rate_init=1e-3`, `max_iter≈80`, `early_stopping=True`, `n_iter_no_change=5`.
**Código**: `Pipeline(preprocess → MLPClassifier)`; split por **NR\_ART**; métricas **ROC-AUC/PR-AUC** + relatório.
**Resultados (emissão-safe)**: Logística \~0,79 / 0,80; MLP \~0,80 / 0,81 (ROC-AUC / PR-AUC).
**Adequação**: arquitetura ranqueia com utilidade só com dados de emissão; com calibração e novas features tende a elevar recall/precisão.

## Conclusão

Criamos uma solução que aprende com casos reais de fraudes para estimar a probabilidade de uma nova ART ser irregular. Isso ajuda a **priorizar** a fiscalização onde o risco é maior. Testamos um modelo estatístico (regressão logística) e uma rede neural; ambos mostraram boa capacidade de **ranquear** casos (≈**80%** de eficácia na ordenação).

**Importante**: a tabela unida **`art_em_comum`** tem apenas 70 linhas e **não foi usada** como base principal de treino; os modelos foram treinados separadamente em `processos_merged` e `arts_parquet` (este último somente com enriquecimento quando havia match). O time está **avaliando** se vale usar `art_em_comum` para modelagem.

### Apêndice — SQL/ETL (resumo)

* **Join processos → ART (17 dígitos)**: `UNNEST(arts_all)` ∪ {`numero_art`, `numero_art_novo`, `numero_art_antigo`} → normalização com `REGEXP_REPLACE(..., '\D', '')` e `LPAD(..., 17, '0')`.
* **UPDATE** para `arts_parquet` e `art_em_comum` preenchendo `atividade_irregular_proc`, `foi_condenado_proc`, `tipo_nulidade_proc`, `observacoes_proc`, `fraude`.
* **Filtro** `EXTRACT(YEAR FROM dt_reg) ≥ 2022`.
* **Undersampling** de negativos no BQ: manter todos os positivos e aplicar `RAND() < p_neg_sample` (ou amostragem determinística com `FARM_FINGERPRINT`).

**Referências aos notebooks**

* *Processos\_Extração.ipynb*: cél. **3–14** (OCR/regra 10%+15%/regex/atividade irregular → rótulo).
* *ARTs\_Extração.ipynb*: cél. **3–10** (normalização ART-17/join/enriquecimento).
* *Modelos Processos.ipynb*: cél. **4–23** (features, modelos LR/DT/NN, métricas).
* *Modelos ARTs.ipynb*: cél. **10–32** (query BQ, undersampling, pipelines, baseline/MLP, avaliações).

<br>

# 2. User Stories

&emsp;&emsp;As User Stories são utilizadas para descrever de forma simples e centrada no usuário as funcionalidades desejadas em um sistema. Elas têm como objetivo registrar necessidades reais, facilitar o alinhamento entre equipe técnica, de experiência do usuário e de negócio, e garantir que o desenvolvimento seja orientado pelas três frentes. Cada user story apresenta uma descrição concisa, critérios de aceitação e observações que ajudam a orientar tanto a implementação quanto a validação da solução.

&emsp;&emsp;As "histórias" a seguir foram desenvolvidas seguindo o planejamento do wireframe também lebaorado pelo grupo, com o enfoque em entender e proporcionar a melhor experiência ao usuário com a interface. Com base nisso, elas foram elaboradas em torno do "analista fiscal", que entendemos ser o principal agente e uauário ativo do projeto.

### 2.1. Visualização Detalhada de ART na Tabela

<div align="center">
  <p><b>Figura 05</b> - User Story 1: Visualização Detalhada de ART na Tabela</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1756506330/userstory1_f9xkje.png">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

**Descrição Concisa**

Como analista fiscal, quero clicar em uma ART listada na tabela “painel de alerta” para visualizar seus dados completos em uma nova página/pop-up para que eu possa analisar informações sensíveis e tomar decisões com segurança.

**Critérios de Aceitação**
- Ao clicar em uma linha da tabela, o sistema deve abrir uma nova página ou pop-up com os dados detalhados da ART.
- Para visualizar os dados, o sistema deve solicitar chave de acesso/autenticação do analista.
- A tela detalhada deve incluir: dados do engenheiro (nome, CPF, localização, área de atuação), local do requerimento, probabilidade de fraude, tipo de ART, entre outros.
- Caso a chave esteja incorreta, o acesso deve ser negado com mensagem de erro clara.

**Notas/Comentários**
- A chave de acesso pode ser uma senha secundária ou token temporário.
- Esse fluxo precisa atender a requisitos de LGPD (proteção de dados pessoais).

**Prioridade**

*Alta* — base da interação e essencial para aprofundar a análise.

**Estimativa de Esforço**

*Alta* — envolve autenticação extra, controle de acesso e exibição de dados sensíveis.

---

### 2.2. Pesquisa Direta por Código de ART

<div align="center">
  <p><b>Figura 06</b> - User Story 2: Pesquisa Direta por Código de ART</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1756506330/userstory2_kgbngf.png">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

**Descrição Concisa**

Como analista fiscal, quero pesquisar diretamente uma ART pelo seu código na barra de busca para que eu possa acessar rapidamente a análise específica sem percorrer toda a tabela.

**Critérios de Aceitação**
- O sistema deve permitir a inserção do código completo da ART na barra de pesquisa.
- Ao confirmar a busca, a ART correspondente deve ser exibida no topo da tabela.
- Caso o código não exista, o sistema deve retornar mensagem clara: “ART não encontrada”.
- O tempo de resposta deve ser de menos de 3 segundos.

**Notas/Comentários**
- Deve funcionar tanto para ARTs recentes quanto antigas.
- Recurso pensado para otimizar auditorias específicas.

**Prioridade**

*Média* — útil para busca direta, mas não dependente da User Story 1.

**Estimativa de Esforço**

*Média* — exige implementação de busca otimizada no banco de dados.

---

### 2.3. Análise Temporal via Gráfico de Progressão

<div align="center">
  <p><b>Figura 07</b> - User Story 3: Análise Temporal via Gráfico de Progressão</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1756506330/userstory3_tuwpjn.png">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

**Descrição Concisa**

Como analista fiscal, quero visualizar a progressão das probabilidades de fraude em ARTs ao longo do tempo, com filtros chaves para que eu possa identificar padrões, tendências e períodos de maior risco.

**Critérios de Aceitação**
- O dashboard deve apresentar um gráfico temporal (linha/colunas) com a evolução da probabilidade de fraude.
- Deve haver filtros por período (seleção por mês) e por região/local do requerimento.
- O gráfico deve ser atualizado em tempo real após a aplicação dos filtros.

**Notas/Comentários**
- Essa funcionalidade apoia análises estratégicas de fraude.
- Pode ser integrada futuramente a alertas automáticos para os meses de pico.

**Prioridade**

*Média* — útil para análises críticas de acompanhamento e tomada de decisão.

**Estimativa de Esforço**

*Alta* — exige integração de dados históricos, aplicação de filtros dinâmicos e renderização gráfica.

---

### 2.4 Visualização das ARTs com maior probabilidade de Fraude

<div align="center">
  <p><b>Figura 08</b> - User Story 4: Visualização das ARTs com maior probabilidade de Fraude</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1756515378/userstory4_ijadr5.png">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

**Descrição Concisa**  

Como um analista de ARTs do CREA-SP, quero identificar na plataforma web as ARTs com maior probabilidade de serem fraudulentas no último mês, a fim de encaminhar ARTs suspeitas - para os processos de verifcaçaõ de fraudes - de forma padronizada, buscando suprimir meus viéses pessoais.

**Critérios de Aceitação**
- Ao entrar na plataforma, os códigos das ARTs devem ser carregadas na tabela junto com suas respectivas informações e probabilidades de serem fraudulentas;
- As ARTs devem estar elencadas a partir da probabilidade de fraude, sendo as primeiras da lista as com maior probabilidade predita pelo modelo e, as últimas, com menor;
- A tabela deve incluir e dispor aos usuários os números das ARTs, suas respectivas localizações - indicando em qual cidade de São Paulo a obra está ocorrendo - e probabilidades de fraude sem requerer outra autenticação além da realizada na etapa de Login.
 
**Notas/Comentários**
- Essa funcionalidade é o alvo da criação da plataforma web pois torna visíveis os resultados obtidos com o modelo desenvolvido;
- Dado a sua complexidade, o grupo já identificou riscos na implementação desta funcionalidade. Por isto, essa pode ser refatorada, seguindo o princípio iterativo da Metodologia Ágil.

**Prioridade**

*Alta* — apresenta as informações mais importantes da plataforma, as quais são o cerne do projeto.

**Estimativa de Esforço**

*Alta* — envolve a criação de uma API para a integração das informações das ARTs, bem como resultados do modelo em tempo real.

---

### 2.5 Upload de novas ARTs

<div align="center">
  <p><b>Figura 09</b> - User Story 5: Upload de novas ARTs</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1756515378/userstory5_etrr2c.png">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

**Descrição Concisa**  

Como um analista de ARTs do CREA-SP, quero fazer o upload de ARTS específicas no dashboard para que eu receba a probabilidade de serem fraudulentas, buscando entender se faz sentido encaminhá-las para um processo.

**Critérios de Aceitação**
- Ao logar na plataforma, o analista da ART deve ter a disponibilidade de fazer o upload de uma ART nova na plataforma;
- O upload deve ser confirmado pelo usuário;
- Após a leitura do arquivo a plataforma deve disponibilizar a probabilidade da ART ser fraudulenta.

**Notas/Comentários**
- Este provavelmente será o foco na criação do painel, dado que atende ao objetivo de trazer simplicidade na utilização do modelo ao mesmo tempo que traz maior facilidade nos processos de execução e implementação.

**Prioridade**

*Alta* - maior facilidade na execução e visualização dos resultados do modelo, fator que a torna ideal para o MVP
 
**Estimativa de Esforço**
 
*Média* - realizar um mecanismo de upload mostra-se menos custoso e demanda menos capacity do grupo que a criação de uma tabela que recebe dados via API - como na user storie 4.



&emsp;&emsp;As User Stories descritas nesta documentação buscam trazer de forma prática a aplicação dos conceitos da metodologia de desenvolvimento ágil, ao adicionar funcionalidades simples, cujo foco é atender as dores do usuário e agregar valor ao projeto a partir disso. Sendo assim, estas traduzem uma necessidade real do analista fiscal do CREA-SP, trazendo requisitos claros, critérios de aceitação e priorização a partir da compreensão das necessidades do usuário, assegurando que o projeto avance de forma incremental e validada a cada entrega. 
=======

# 3. Wireframe

## 3.1 Introdução

O Wireframe é uma versão simplificada e de baixa fidelidade da interface do nosso Frontend — neste caso, o Dashboard. Seu objetivo é representar de forma visual o fluxo de usabilidade do usuário e a disposição dos principais elementos, permitindo validar funcionalidades e interações antes da etapa de desenvolvimento.

Além disso, incorporamos os princípios de Privacy by Design na concepção do Wireframe. Essa abordagem prioriza a proteção e a transparência no uso dos dados dos usuários, refletida em recursos como alertas visuais, autenticação em duas etapas e termos de consentimento.

## 3.2 Login 

A tela de login foi desenvolvida considerando que o usuário já possui cadastro no sistema. Dessa forma, ela conta com uma área destinada à logo e identidade visual da empresa, um formulário de email e senha, além da opção de recuperação de acesso (ainda não implementada).

<div align="center">
  <p><b>Figura 10 - Login</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384733/LOGIN_s9dhp5.png" alt="wireframe-login">
  <p>Autoria própria.</p>
</div>

Ao enviar o formulário com as credenciais, o usuário pode se deparar com duas situações. Caso os dados estejam corretos, ele visualiza um _pop-up_ de verificação em duas etapas, no qual deve inserir o código enviado por email.

<div align="center">
  <p><b>Figura 11 - Verificação de Duas Etapas</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384733/TWO_FACTOR_VERIFICATION_jxgdkb.png" alt="wireframe-login-two-factor">
  <p>Autoria própria.</p>
</div>

Entretanto, se o sistema identificar que já existe uma sessão ativa para aquele usuário, será exibido um alerta solicitando a desconexão das demais sessões. Essa medida reforça a segurança e evita o compartilhamento de informações sensíveis com terceiros.

<div align="center">
  <p><b>Figura 12 - Alerta Múltiplas Sessões</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384733/DESCONNECT_SESSION_fjoqf8.png" alt="wireframe-login-multiple-sessions">
  <p>Autoria própria.</p>
</div>

## 3.3 Home do Dashboard  

A tela inicial do Dashboard concentra os principais recursos para análise e monitoramento das ARTs registradas, auxiliando o analista do CREA no processo de avaliação e identificação de possíveis fraudes. O layout foi concebido para oferecer uma visão geral clara, bem como ferramentas de investigação mais detalhadas, sempre com base nos princípios de _Privacy by Design_.  

<div align="center">
  <p><b>Figura 13 - Home do Dashboard</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384733/DASHBOARD_HOME_w85prp.png" alt="wireframe-dashboard-home">
  <p>Autoria própria.</p>
</div>  

### Principais Elementos da Tela  

- **Widget de % de Fraude por Período**  
  Exibe a taxa de fraudes detectadas, comparando dados em recortes semanais e mensais. Esse indicador permite identificar tendências e sazonalidades, apoiando a priorização das análises.  

- **Número de ARTs Registradas e ARTs com Alerta**  
  Apresenta a quantidade total de ARTs registradas no sistema e quantas delas possuem alerta de fraude (critérios ainda a definir). Esse dado fornece ao analista uma visão rápida do universo de documentos sob análise e do nível de risco atual.  

- **Tabela de ARTs em Alerta**  
  Lista as principais ARTs sinalizadas pelo modelo, evidenciando campos relevantes para a auditoria:  
  - Número da ART  
  - Nome do engenheiro*  
  - CPF do engenheiro*  
  - Localização da ART  
  - Chance de fraude calculada pelo modelo  
  > \* Informações sensíveis que só podem ser visualizadas mediante autenticação (ver seção seguinte).  

- **Barra de Pesquisa por Número de ART**  
  Permite localizar rapidamente uma ART específica. Ao realizar a busca, a ART correspondente aparece em destaque no topo da tabela, agilizando a verificação individual.  

- **Upload de ART para Análise do Modelo**  
  Espaço dedicado para que o usuário carregue novos documentos no sistema. Essa funcionalidade alimenta continuamente o modelo de detecção de fraudes e exige a aceitação prévia do termo de consentimento.  

- **Probabilidade de Fraude Individual**  
  Após o envio de uma ART ou a seleção de uma ART em alerta, o modelo retorna a probabilidade de fraude associada, exibida de forma clara e destacada ao analista.  

- **Gráfico Comparativo de Alertas**  
  Recurso visual que permite comparar a ocorrência de alertas em diferentes recortes (tempo, cidade, entre outros filtros ainda a definir). Esse gráfico amplia a capacidade de análise estratégica e facilita a identificação de padrões.  

### Pop-ups de Interação e Segurança  

1. **Verificação de Informações Sensíveis**  
   Dados como nome e CPF do engenheiro permanecem ocultos até que o usuário insira uma chave de acesso, reforçando o controle de privacidade.  

   <div align="center">
     <p><b>Figura 14 - Verificação de Informações Sensíveis</b></p>
     <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384733/DASHBOARD_HOME_AVISO_INFO_SENSIVEL_mdhpss.png" alt="wireframe-dashboard-sensitive-info">
     <p>Autoria própria.</p>
   </div>  

2. **Termo de Consentimento para Upload**  
   Antes de realizar o upload de uma ART, o usuário deve aceitar explicitamente o termo, que garante a transparência do uso dos dados: os arquivos são utilizados apenas para diagnóstico do modelo, sem armazenamento em servidores.  

   <div align="center">
     <p><b>Figura 15 - Termo de Consentimento para Upload</b></p>
     <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384733/DASHBOARD_HOME_UPLOAD_ARQUIVOS_rkxzw6.png" alt="wireframe-dashboard-consent">
     <p>Autoria própria.</p>
   </div>  

### Aplicação dos Conceitos de _Privacy by Design_  

A tela Home foi estruturada para equilibrar usabilidade, transparência e proteção de dados:  

- **Minimização:** informações sensíveis permanecem ocultas até autenticação do usuário.  
- **Transparência:** o termo de consentimento deixa claro o uso e o destino dos dados enviados.  
- **Controle pelo usuário:** só após ação consciente (aceitar o termo ou inserir chave) é possível acessar ou enviar dados.  
- **Segurança preventiva:** medidas como mascaramento de dados e autenticação reforçam a proteção contra acessos indevidos.  

Dessa forma, a Home do Dashboard apoia a tomada de decisão do analista do CREA, fornecendo indicadores estratégicos e ferramentas operacionais, ao mesmo tempo em que preserva a privacidade dos dados tratados.  

## 3.4 Detalhes da ART  

A tela de Detalhes da ART foi desenvolvida para apresentar informações aprofundadas sobre um registro específico, oferecendo ao analista do CREA subsídios para avaliar a autenticidade do documento e decidir o encaminhamento adequado.  

<div align="center">
  <p><b>Figura 16 - Detalhes da ART</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384732/ART_DETALHES_mih1td.png" alt="wireframe-detalhes-art">
  <p>Autoria própria.</p>
</div>  

### Principais Elementos da Tela  

- **Informações da ART**  
  Apresenta dados estruturados como número da ART, engenheiro responsável, registro CREA, localização, especialidade, tipo de ART e histórico de fraude associado. Essas informações permitem ao analista identificar irregularidades e cruzar dados com outros registros.  

- **Probabilidade de Fraude**  
  Indicador destacado que expressa, em percentual, o risco calculado pelo modelo para a ART analisada. Esse valor orienta o analista na priorização da decisão.  

- **Opções de Ação**  
  O sistema disponibiliza três opções principais para encaminhamento da ART:  
  - **Marcar como Fraude**: confirma que a ART é considerada fraudulenta.  
  - **Enviar para Análise**: encaminha a ART para avaliação mais aprofundada.  
  - **Descartar Risco**: remove o alerta de fraude, sinalizando que o documento não apresenta inconsistências relevantes.  

  Cada ação exige confirmação do usuário por meio de pop-ups, garantindo maior segurança e evitando decisões equivocadas.  

- **Pesquisa por Número de ART**  
  Um campo de pesquisa permite consultar outra ART diretamente pelo número de registro, exibindo os resultados na mesma tela de detalhes.  

### Pop-ups de Confirmação  

1. **Marcar como Fraude**  
   Antes da confirmação, o sistema exibe um alerta solicitando certeza do analista, dado que a ação é irreversível.  

   <div align="center">
     <p><b>Figura 17 - Pop-up Marcar como Fraude</b></p>
     <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384732/ART_WINDOW_FRAUDE_qyccf8.png" alt="wireframe-art-marcar-fraude">
     <p>Autoria própria.</p>
   </div>  

2. **Enviar para Análise**  
   Pop-up que reforça a confirmação antes de enviar o registro para avaliação adicional.  

   <div align="center">
     <p><b>Figura 18 - Pop-up Enviar para Análise</b></p>
     <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384733/ART_WINDOW_ANALISE_nuehit.png" alt="wireframe-art-enviar-analise">
     <p>Autoria própria.</p>
   </div>  

3. **Descartar Risco**  
   Janela de confirmação que alerta sobre a irreversibilidade da decisão de descartar o risco associado à ART.  

   <div align="center">
     <p><b>Figura 19 - Pop-up Descartar Risco</b></p>
     <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384732/ART_WINDOW_DESCARTAR_ci2ole.png" alt="wireframe-art-descartar-risco">
     <p>Autoria própria.</p>
   </div>   

## 3.5 Conclusão  

O wireframe desenvolvido representa uma etapa essencial na concepção do Dashboard e de suas funcionalidades. Ao estruturar a navegação, os fluxos de interação e os mecanismos de segurança, o wireframe serve como guia prático para a criação dos mockups de alta fidelidade e, posteriormente, do frontend.  

Além de permitir a validação antecipada das principais decisões de design e usabilidade, essa representação garante que os princípios de _Privacy by Design_ estejam incorporados desde o início, assegurando que a solução final seja não apenas eficiente para o analista do CREA, mas também segura e transparente no tratamento de dados sensíveis.  
