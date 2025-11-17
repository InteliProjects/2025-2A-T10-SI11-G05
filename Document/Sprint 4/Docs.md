# Documentação Sprint 4

## Sumário
- [Documentação Sprint 4](#documentação-sprint-4)
  - [Sumário](#sumário)
- [1.0 Relatório de Otimização do Modelo](#10-relatório-de-otimização-do-modelo)
  - [1.1. Estratégias de Otimização de Hiperparâmetros](#11-estratégias-de-otimização-de-hiperparâmetros)
    - [1.1.1. Conceito de Hiperparâmetros](#111-conceito-de-hiperparâmetros)
    - [1.1.2. Métodos de Busca](#112-métodos-de-busca)
  - [1.2. Hiperparâmetros Testados](#12-hiperparâmetros-testados)
  - [1.3. Análise de Impacto dos Hiperparâmetros](#13-análise-de-impacto-dos-hiperparâmetros)
    - [1.3.1. Random Search](#131-random-search)
    - [1.3.2. Bayesian Optimization](#132-bayesian-optimization)
    - [1.3.3. Comparação](#133-comparação)
  - [1.4. Modelo Final Otimizado](#14-modelo-final-otimizado)
    - [1.4.1. Resultados Gráficos do Baseline](#141-resultados-gráficos-do-baseline)
  - [1.5. Explicação dos Hiperparâmetros Finais](#15-explicação-dos-hiperparâmetros-finais)
      - [Pontos de Atenção para Desenvolvimento Futuro](#pontos-de-atenção-para-desenvolvimento-futuro)
  - [1.6. Conclusão](#16-conclusão)
    - [Interpretação prática](#interpretação-prática)
    - [Implicação no contexto CREA-SP](#implicação-no-contexto-crea-sp)
    - [Possíveis próximos passos](#possíveis-próximos-passos)
- [2.0 Design System](#20-design-system)
  - [2.1 Introdução](#21-introdução)
  - [2.2 Identidade Visual](#22-identidade-visual)
    - [Tipografia](#tipografia)
    - [Paleta de Cores](#paleta-de-cores)
    - [Logotipo e Ícones](#logotipo-e-ícones)
  - [2.3 Componentes Principais](#23-componentes-principais)
  - [2.4 Layout e Grid](#24-layout-e-grid)
  - [2.5 Aplicação Prática](#25-aplicação-prática)
    - [Tela Home](#tela-home)
    - [Tela Consultar ART](#tela-consultar-art)
  - [2.6 Conclusão](#26-conclusão)
- [3.0 Heurísticas de Nielsen](#30-heurísticas-de-nielsen)
  - [3.1 Introdução](#31-introdução)
  - [3.2 Avaliação das Heurísticas](#32-avaliação-das-heurísticas)
    - [3.2.1 Visibilidade do Status do Sistema](#321-visibilidade-do-status-do-sistema)
    - [3.2.2 Consistência e Padrões](#322-consistência-e-padrões)
    - [3.2.3 Prevenção de Erros](#323-prevenção-de-erros)
  - [3.3 Conclusão](#33-conclusão)
- [4.0 Explicabilidade](#40-explicabilidade)
  - [4.1 Introdução](#41-introdução)
  - [4.2 Técnicas Utilizadas](#42-técnicas-utilizadas)
  - [4.3 Aplicação no Projeto CREA-SP](#43-aplicação-no-projeto-crea-sp)
  - [4.4 Conclusão](#44-conclusão)
- [5.0 Análise Financeira](#50-análise-financeira)
  - [5.1 Contexto e Objetivo da Análise](#51-contexto-e-objetivo-da-análise)
  - [5.2 Levantamento de Custos](#52-levantamento-de-custos)
    - [5.2.1 Custos de Implementação Técnica](#521-custos-de-implementação-técnica)
    - [5.2.2 Custos Operacionais (Suporte e Manutenção)](#522-custos-operacionais-suporte-e-manutenção)
    - [5.2.3 Custo de Oportunidade](#523-custo-de-oportunidade)
  - [5.3 Estimativa de Impacto Positivo em Métricas de Negócio](#53-estimativa-de-impacto-positivo-em-métricas-de-negócio)
    - [5.3.1 Maior Eficiência e Cobertura](#531-maior-eficiência-e-cobertura)
    - [5.3.2 Economia de Tempo e Recursos Humanos](#532-economia-de-tempo-e-recursos-humanos)
    - [5.3.3 Aumento da Efetividade na Detecção](#533-aumento-da-efetividade-na-detecção)
    - [5.3.4 Consistência e Redução de Erros Humanos](#534-consistência-e-redução-de-erros-humanos)
    - [5.3.5 Melhoria na Conformidade e Desempenho Institucional](#535-melhoria-na-conformidade-e-desempenho-institucional)
  - [5.4 Projeção de Ganhos Diretos e Indiretos](#54-projeção-de-ganhos-diretos-e-indiretos)
    - [5.4.1 Ganho Financeiro Direto (Multas Aplicadas)](#541-ganho-financeiro-direto-multas-aplicadas)
    - [5.4.2 Benefícios Indiretos (Eficiência, Reputação e Impacto Social)](#542-benefícios-indiretos-eficiência-reputação-e-impacto-social)
  - [5.5 Cenários de Retorno](#55-cenários-de-retorno)
    - [5.5.1 Cenário Otimista (Alta Efetividade)](#551-cenário-otimista-alta-efetividade)
    - [5.5.2 Cenário Conservador (Desempenho Médio Esperado)](#552-cenário-conservador-desempenho-médio-esperado)
    - [5.5.3 Cenário Pessimista (Baixa Efetividade)](#553-cenário-pessimista-baixa-efetividade)
  - [5.6 Indicadores Financeiros](#56-indicadores-financeiros)
    - [5.6.1 Payback](#561-payback)
    - [5.6.2 ROI (Retorno sobre Investimento)](#562-roi-retorno-sobre-investimento)
  - [5.7 Pontos de Incerteza e Variáveis Críticas](#57-pontos-de-incerteza-e-variáveis-críticas)
  - [5.8 Conclusões e Recomendações](#58-conclusões-e-recomendações)
    - [Tabela 01 — Síntese de Custos e Retornos da Análise Financeira](#tabela-01--síntese-de-custos-e-retornos-da-análise-financeira)
- [6.0 Referências](#60-referências)


# 1.0 Relatório de Otimização do Modelo

&emsp;&emsp;Este relatório documenta o processo de otimização do nosso atual modelo baseline MLP para detecção de fraudes em ARTs, a fim de selecionar o melhor desempenho para prosseguir com o projeto. A otimização é uma etapa fundamental no desenvolvimento de modelos de *machine learning*, pois assegura que os hiperparâmetros selecionados maximizem o desempenho, reduzam vieses e melhorem a generalização em dados reais.

&emsp;&emsp;Abordaremos os conceitos de busca de hiperparâmetros, as estratégias empregadas, os hiperparâmetros avaliados e a análise de como suas variações impactam o desempenho do modelo final.

Notebook onde as otimizações foram feitas: [Modelo – Sprint 4.ipynb](https://github.com/Inteli-College/2025-2A-T10-SI11-G05/blob/main/Notebooks/Modelo%20-%20Sprint%204.ipynb)

## 1.1. Estratégias de Otimização de Hiperparâmetros

### 1.1.1. Conceito de Hiperparâmetros

&emsp;&emsp;Hiperparâmetros são variáveis externas ao processo de treinamento que controlam a configuração do modelo, como número de camadas, tamanho do *batch* (lote), taxa de aprendizado, funções de ativação e regularização. Ao contrário dos parâmetros internos (como pesos da rede), eles não são ajustados automaticamente, o que exige estratégias de busca e, consequentemente, o trabalho que foi desenvolvido nesse relatório.

### 1.1.2. Métodos de Busca

Foram aplicadas duas abordagens distintas de otimização:

- **Random Search:** exploração estocástica de combinações, com 20 trials.
- **Bayesian Optimization:** seleção guiada por histórico de resultados, com 15 trials.

&emsp;&emsp;Ambas as abordagens foram implementadas com **KerasTuner**, utilizando um tuner customizado para incluir `batch_size` no espaço de busca.

&emsp;&emsp;O objetivo da otimização foi maximizar a métrica **`val_AUC_PR` (Área sob a Curva Precision–Recall no conjunto de validação)**, mais adequada para bases altamente desbalanceadas, como o caso das ARTs.

&emsp;&emsp;Vale destacar que o dataset contém cerca de 1.550.319 amostras totais, com apenas 319 fraudes (≈0,0206%). O baseline aleatório esperado para AP seria 0.0002058, enquanto o modelo final atingiu 0.1583, ou seja, várias ordens de magnitude acima do acaso. Isso confirma que há sinal relevante nos dados, mas também reforça a dificuldade de obter recall elevado.

## 1.2. Hiperparâmetros Testados

O espaço de busca incluiu:

- **Arquitetura da Rede**
    - Número de camadas densas: 1–3
    - Unidades por camada: 64 a 512 (passo de 64)
- **Regularização**
    - Dropout: 0.0 a 0.5 (passo de 0.05)
    - L2: 1e-5 a 1e-2 (escala logarítmica)
- **Otimização**
    - Taxa de aprendizado (Adam): {5e-4, 1e-3, 2e-3, 3e-3}
    - Batch size: {256, 512, 1024}
- **Função de perda**
    - Binary Crossentropy (padrão)
    - Focal Loss (α = 0.25, γ = 2)

## 1.3. Análise de Impacto dos Hiperparâmetros

### 1.3.1. Random Search

- **Resultados:**
    - 20 trials, melhor val_AUC_PR = **0.424**
    - Tempo total: ~8 minutos (15–20s por trial)
- **Melhor configuração:**
    - 2 camadas densas: [256, 128]
    - Dropout = 0.25
    - L2 = 1e-4
    - LR = 1e-3
    - Batch size = 512
    - Focal Loss ligado
- **Impactos observados:**
    - 3 camadas → overfitting (bom treino, mas queda em validação).
    - Dropout 0.2–0.3 → melhor generalização.
    - L2 muito baixo → pouca regularização; muito alto → queda no recall.
    - Batch size 512 → mais estável que 1024, que oscilava.
    - Focal Loss → ganhos em recall, porém leve queda na precisão.

### 1.3.2. Bayesian Optimization

- **Resultados:**
    - 15 trials, melhor val_AUC_PR = **0.335**
    - Tempo total: ~2min30s
- **Melhor configuração:**
    - 1 camada densa: [256]
    - Dropout = 0.15
    - L2 = 1e-5
    - LR = 2e-3
    - Batch size = 256
    - Focal Loss desligado
- **Impactos observados:**
    - Arquiteturas mais simples (1 camada) → bom AUC-ROC, mas PR baixo.
    - LR mais alto (2e-3) → convergência rápida, mas instável em batches pequenos.

### 1.3.3. Comparação

<div align="center">
<p><b>Tabela 01</b> - Comparação entre Otimizações</p>
  
| Estratégia | Melhor val_AUC_PR | Tempo | Arquitetura | Focal Loss |
| --- | --- | --- | --- | --- |
| Random Search | 0.424 | ~8 min | 2 camadas [256,128] | Sim |
| Bayesian Opt | 0.335 | ~2min | 1 camada [256] | Não |

<sup><b>Fonte:</b> Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

&emsp;&emsp;O **Random Search** apresentou desempenho superior em `val_AUC_PR`, apesar de maior tempo de execução. A Bayesian convergiu rápido, mas para soluções mais simples que não capturaram bem os padrões raros.

Isso pode ser explicado por:

- **Ruído estocástico do objetivo (val_AUC_PR):** BO tende a confiar em superfícies suaves, mas o treino de redes (com inicialização aleatória, minibatches e dropout) é ruidoso. Assim, BO pode convergir para ótimos falsos.
- **Espaço discreto:** parâmetros como batch_size e unidades em múltiplos de 64 criam saltos, dificultando BO.
- **Poucos trials (15):** insuficiente para explorar interações complexas (LR, batch_size, L2).
- **Maior diversidade do RS:** levou a combinações mais eficazes.

## 1.4. Modelo Final Otimizado

&emsp;&emsp;Apesar dos ganhos observados, a decisão da equipe é seguir com o baseline MLP para a última sprint, buscando ainda aprimorá-lo antes da entrega final. Essa escolha se fundamenta em alguns fatores no momento:

- O aumento em `val_AUC_PR` não se traduziu em recall operacional suficiente para justificar a substituição imediata. O recall continua baixo (<~0.13), métrica crítica no processo de fiscalização.
- Os modelos otimizados ainda requerem validação mais robusta (múltiplas execuções, intervalos de confiança) e testes adicionais de thresholding e balanceamento.
- O baseline MLP fornece as melhores métricas naquilo que consideramos o mais importante para o nosso cenário (precision e ROC AUC) em comparação aos modelos otimizados.

### 1.4.1. Resultados Gráficos do Baseline

&emsp;&emsp;Para complementar a análise quantitativa do modelo baseline MLP, apresentamos a seguir os principais gráficos de desempenho obtidos no processo de treinamento e avaliação. Esses resultados visuais permitem compreender melhor como o modelo se comporta em termos de aprendizado, separação de classes e trade-offs entre precisão e recall.

<div align="center">
  <p><b>Figura 01</b> - Histórico de Treino baseline MLP</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758911378/Captura_de_tela_2025-09-26_152111_hotbxj.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

&emsp;&emsp;O gráfico mostra a evolução da *loss* ao longo das épocas para os conjuntos de treino e validação. Observa-se uma rápida queda inicial, estabilizando em valores baixos após a 10ª época. Não há sinais evidentes de *overfitting*, visto que as curvas de treino e validação permanecem próximas. Isso indica que o modelo conseguiu generalizar razoavelmente bem para dados não vistos, embora a melhora em *loss* não se traduza em ganhos significativos de recall.

<br>

<div align="center">
  <p><b>Figura 02</b> - Curva ROC baseline MLP</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758911388/Captura_de_tela_2025-09-26_152117_opm6ew.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

&emsp;&emsp;A curva ROC avalia a capacidade do modelo em distinguir fraudes de não-fraudes em diferentes *thresholds*. O baseline alcançou um **AUC-ROC de 0.8331**, valor considerado bom. Isso confirma que o modelo consegue ordenar os exemplos de forma informativa (fraudes tendem a ter *scores* mais altos que não-fraudes). No entanto, a ROC não reflete o impacto do desbalanceamento extremo, já que mesmo um bom AUC pode corresponder a baixo recall operacional.

<br>

<div align="center">
  <p><b>Figura 03</b> - Curva Precision–Recall baseline MLP</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758911389/Captura_de_tela_2025-09-26_152131_m2i45n.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

&emsp;&emsp;A curva PR é mais adequada para avaliar bases altamente desbalanceadas. Apesar do **AP (área sob a curva)** ser 0.1583, várias ordens de magnitude acima do acaso (0.0002), nota-se que a precisão cai abruptamente conforme tentamos aumentar o recall. Em termos práticos, isso significa que o modelo só consegue ser preciso quando emite pouquíssimos alertas, sacrificando drasticamente a cobertura de fraudes.

<br>

<div align="center">
  <p><b>Figura 04</b> - Matriz de Confusão baseline MLP</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758911389/Captura_de_tela_2025-09-26_152146_ybw74e.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

&emsp;&emsp;A matriz de confusão deixa claro o grande desbalanceamento da base: o modelo acerta quase todos os casos negativos (1.554.251), mas detecta apenas **41 fraudes de 319**, resultando em recall de 12,85%. Embora a precisão seja alta (82%), o número de falsos negativos (278 fraudes não detectadas) é muito elevado, comprometendo a efetividade do sistema em fiscalização real.
  
## 1.5. Explicação dos Hiperparâmetros Finais

&emsp;&emsp;Embora o processo de otimização tenha identificado configurações promissoras (por exemplo, via Random Search), a decisão operacional atual é manter o baseline MLP em produção. Consequentemente, não há hiperparâmetros finais definidos neste momento.

Esta decisão considera:
- A melhoria em métricas como val_AUC_PR não se traduziu em recall consistente e robusto, o que é crítico para a aplicação.
- Custos e riscos associados à troca do modelo em produção.

#### Pontos de Atenção para Desenvolvimento Futuro

&emsp;&emsp;Mesmo sem definição de hiperparâmetros finais, o processo trouxe aprendizados relevantes que devem ser levados em consideração em futuras iterações e especialmente na sprint final:

- **Impacto da regularização:** valores de dropout entre 0.2–0.3 e L2 intermediário apresentaram melhor equilíbrio entre generalização e recall.
- **Batch size:** tamanho intermediário (512) mostrou mais estabilidade durante o treino.
- **Focal Loss:** demonstrou potencial para melhorar recall, principalmente quando combinado com técnicas de balanceamento.
- **Taxa de aprendizado:** ajustes finos podem influenciar convergência e estabilidade.

&emsp;&emsp;Esses pontos podem servir como guia para uma ultima tentativa de aprimoramento do modelo antes da entrega final, visando estabelecer hiperparâmetros finais robustos e consistentes, especialmente se houver a decisão de substituir o baseline MLP.

&emsp;&emsp;Em resumo, no momento, não há hiperparâmetros finais definidos, mas este ponto permanece como um aspecto crítico a ser revisitado e desenvolvido na sprint final.

## 1.6. Conclusão

&emsp;&emsp;O processo de otimização trouxe importantes visões sobre o comportamento do modelo MLP em cenários altamente desbalanceados. Embora tenha sido possível encontrar configurações que melhoraram métricas como `val_AUC_PR`, não houve ganho consistente em recall, métrica crítica para a aplicação em fiscalização.

Em termos de métricas globais (teste final):

* **roc_auc = 0.8331** → boa separação entre fraudes e não-fraudes (ranking confiável).
* **ap (PR-AUC) = 0.1583** → baixo, indicando que ao baixar o *threshold*, a precisão cai rapidamente.
* **acc = 0.9998** → quase perfeita, mas enganosa devido ao desbalanceamento (1,55M não-fraudes vs. 319 fraudes).
* **precision = 0.82** → quando dispara alerta, 82% são fraudes reais.
* **recall = 0.1285** → apenas 12,8% das fraudes detectadas (deixa escapar ~87 a cada 100).
* **f1 = 0.2222** → baixo, refletindo recall insuficiente.
* ***threshold* ótimo = 0.0335** → mesmo reduzido, não conseguiu elevar recall de forma significativa.

### Interpretação prática

* O modelo é **conservador**: só emite alerta quando tem alta confiança, priorizando precisão.
* Essa postura leva a um recall extremamente baixo, permitindo que a maioria das fraudes passem despercebidas.
* A acurácia elevada não é útil como métrica nesse cenário, dada a natureza altamente desbalanceada dos dados.
* O `roc_auc` alto confirma que há **sinal nos dados**: o modelo consegue ordenar riscos, mas a dificuldade está em como aplicar o ***threshold* de decisão**.

### Implicação no contexto CREA-SP

* O modelo geraria poucos alertas, quase todos corretos.
* Porém, a maioria dos engenheiros/empresas fraudulentos não seria identificada, comprometendo a efetividade da fiscalização.

### Possíveis próximos passos

* Ajustar o ***threshold* de decisão** para priorizar recall.
* Aplicar técnicas de **balanceamento de classes** (oversampling, undersampling, focal loss mais agressiva).
* Explorar estratégias que **otimizem diretamente recall e F1**, não apenas AUC.

&emsp;&emsp;Em suma, o modelo atual sabe diferenciar fraudes, mas está configurado de forma excessivamente restritiva. A prioridade agora deve ser **maximizar recall**, mesmo ao custo de aumentar falsos positivos, pois no contexto de fiscalização é mais grave deixar uma fraude passar do que gerar alguns alertas falsos. A decisão operacional atual é manter o baseline MLP em produção, utilizando os aprendizados desta otimização como referência para melhorias futuras, especialmente em possíveis desenvolvimentos para a sprint final.

<br>

# 2.0 Design System

## 2.1 Introdução
&emsp;&emsp;O Design System tem como objetivo garantir **consistência visual, clareza e usabilidade** em todas as interfaces do projeto do CREA-SP. Ele define regras de identidade visual, componentes reutilizáveis e diretrizes de layout, tornando a aplicação mais eficiente para os analistas de fraude que utilizarão a plataforma para verificar inconformidades em ARTs.

## 2.2 Identidade Visual

### Tipografia
- **Título 1**: Inter Bold, 36px  
- **Título 2**: Inter Bold, 24px  
- **Título 3**: Inter Bold, 20px  
- **Parágrafo**: Inter Medium, 16px  

### Paleta de Cores
- **Primárias**:  
  - Azul Escuro: `#0D1F31`  
  - Azul Médio: `#265A8F`  
  - Azul Claro: `#3D69A4`  
- **Secundárias**:  
  - Verde: `#ABD993`  
  - Laranja: `#FCAB3A`  
  - Amarelo: `#FACB33`  
- **Neutras e Feedback**:  
  - Branco: `#FFFFFF`  
  - Cinza: `#B9B9B9`  
  - Erro: `#E23636`  

### Logotipo e Ícones
- Logotipo: variação institucional fornecida no guia.  
- Ícones: estilo minimalista, alinhado ao Material Design.  

## 2.3 Componentes Principais
- **Botões**: primário, secundário, hover, selecionado, desabilitado.  
- **Inputs**: campos de texto e upload de arquivos (PDF, imagem).  
- **Cards**: upload e indicadores de dashboard.  
- **Navegação**: header, topbar e menu lateral.  
- **Feedbacks**: mensagens de sucesso, erro e aviso com cores e ícones específicos.  

## 2.4 Layout e Grid
- **Grid base**: 12 colunas.  
- **Espaçamentos**: margens de 16px e paddings internos de 16px a 24px.  
- **Responsividade**:  
  - Desktop → grid de cards lado a lado.  
  - Tablet → 2 colunas.  
  - Mobile → colunas empilhadas, botões em largura total.  

## 2.5 Aplicação Prática

<div align="center">
  <p><b>Figura 05</b> - Página Home</p>
  <img src="https://res.cloudinary.com/dp4liildh/image/upload/v1758829424/Captura_de_tela_2025-09-25_164253_eo81o3.png">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<div align="center">
  <p><b>Figura 06</b> - Página Consultar ART</p>
  <img src="https://res.cloudinary.com/dp4liildh/image/upload/v1758829792/Captura_de_tela_2025-09-25_164934_yyz8jc.png">
  <br>
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

## 2.6 Conclusão
&emsp;&emsp;O Design System garante padronização visual e praticidade, facilitando a navegação dos analistas de fraude do CREA-SP. Além disso, reforça a confiabilidade da ferramenta ao oferecer uma experiência consistente e alinhada ao Material Design do Google.



# 3.0 Heurísticas de Nielsen

## 3.1 Introdução
&emsp;&emsp; Esta seção apresenta a avaliação de usabilidade do sistema com base em três heurísticas de Nielsen: Visibilidade do Status do Sistema, Consistência e Padrões e Prevenção de Erros. O objetivo é verificar a adequação às diretrizes propostas, identificando riscos e oportunidades de melhoria rápida (quick wins), considerando os elementos já implementados no projeto do CREA-SP.

## 3.2 Avaliação das Heurísticas
### 3.2.1 Visibilidade do Status do Sistema 
&emsp;&emsp;A plataforma oferece feedback em até 500ms, com botões exibindo estados da plataforma (“Entrando…”, “Cadastrando…”), skeleton screens no carregamento de dashboards e tabelas, além de mensagens em formato de toast ou banner para sucesso, erro e processamento longo. Isso mantém o usuário informado sobre cada ação.
<div align="center">
<p><b>Figura 07</b> - Mensagens de processamento</p>
<img src="https://res.cloudinary.com/ddyjqty9s/image/upload/v1758909171/ntitled-2_x4u1aa.png">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>

<p><b>Figura 08</b> - Mensagens de sucesso</p>
<img src="https://res.cloudinary.com/ddyjqty9s/image/upload/v1758909171/Untitled-3_mgwxzh.png">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

### 3.2.2 Consistência e Padrões 
&emsp;&emsp;Há padronização terminológica (“Consultar ART”), uso consistente de botões no estilo azul CREA com cantos arredondados e ícone + texto, tipografia e espaçamentos homogêneos em todos os componentes. Os ícones seguem exclusivamente a biblioteca Lucide, e elementos-chave, como o botão “Sair” e a barra de busca, mantêm posição fixa, garantindo previsibilidade.

<div align="center">
<p><b>Figura 09</b> - Padronização dos botões</p>
<img src="https://res.cloudinary.com/ddyjqty9s/image/upload/v1758909171/Untitled-5_scjbsc.png">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

### 3.2.3 Prevenção de Erros
&emsp;&emsp;A plataforma valida emails e senhas com no mínimo 6 caracteres antes do envio. Ações críticas são confirmadas com modais, campos de Cidade, UF e GRE utilizam autocomplete ou listas suspensas para evitar digitação incorreta, e uploads são restritos a PDF, JPG e PNG, com mensagens construtivas em caso de erro. Mensagens de correção são claras e orientam o usuário a ajustar rapidamente.
<div align="center">
<p><b>Figura 10</b> - Notificação de erro</p>
<img src="https://res.cloudinary.com/ddyjqty9s/image/upload/v1758909172/Untitled-2_x67hdr.png"
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>

<br>

  <p><b>Figura 11</b> - Mensagem de validação ao e-mail</p>
<img src="https://res.cloudinary.com/ddyjqty9s/image/upload/v1758909171/Untitled-4_bxmizd.png">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>


## 3.3 Conclusão
&emsp;&emsp; As três heurísticas escolhidas pelo grupo foram atendidas por inteiro. A plataforma inclui o feedback imediato, padronização visual e textual e prevenção de erros, o que mantém as interfaces claras, previsíveis e menos suscetível a falhas.

<br>

# 4.0 Explicabilidade

## 4.1 Introdução
Nesta seção, o grupo mostra a relevância da explicabilidade em modelos de machine learning usados para identificar fraudes em ARTs. Essa característica é muito importante para que usuários, analistas e outros envolvidos entendam os critérios adotados pelo sistema, o que eleva a confiança na ferramenta e ajuda a detectar possíveis vieses ou erros.

## 4.2 Técnicas Utilizadas
Adotamos várias técnicas de interpretabilidade, incluindo:
•⁠  ⁠Análise de Importância de Variáveis: Avaliação do impacto de cada atributo na previsão final.
•⁠  ⁠LIME (Local Interpretable Model-agnostic Explanations): Criação de explicações locais que mostram como cada variável afeta a decisão em casos específicos.
•⁠  ⁠SHAP (SHapley Additive Explanations): Abordagem baseada na teoria dos jogos que mede a contribuição de cada feature para uma predição individual.
•⁠  ⁠Visualizações Interativas: Gráficos e diagramas que mostram a influência dos atributos, tornando os resultados mais acessíveis ao usuário final.

## 4.3 Aplicação no Projeto CREA-SP
No projeto, as técnicas de explicabilidade foram adicionadas na interface de front-end, permitindo que operadores e gestores do CREA-SP possam:
•⁠  ⁠Visualizar de maneira clara o papel de cada variável na classificação de uma ART.
•⁠  ⁠Entender os motivos por trás de um alerta de possível fraude.
•⁠  ⁠Realizar análises comparativas e identificar áreas para aprimorar o modelo, promovendo melhorias contínuas na acurácia e na transparência das predições.

## 4.4 Conclusão
A adição destes tópicos reforça a imagem e confiabilidade da plataforma, melhorando a comunicação dos resultados e permitindo ajustes no modelo e na estratégia de fiscalização. Essa ajuda na tomada de decisões que ficam mais informadas e eficientes, alinhadas aos objetivos do projeto e do CREA-SP

<br>

# 5.0 Análise Financeira
## 5.1 Contexto e Objetivo da Análise
O CREA-SP (Conselho Regional de Engenharia e Agronomia de São Paulo) enfrenta o desafio de fraudes em Anotações de Responsabilidade Técnica (ARTs), registros que atestam a responsabilidade técnica em obras e serviços. Fraudes nesse contexto prejudicam a credibilidade do sistema de fiscalização e podem acarretar riscos à sociedade. Nessse sentido, o projeto de Detecção de Fraudes em ARTs possui como objetivo aplicar técnicas de inteligência artificial na identificação automática de ARTs fraudulentas, a fim de aumentar a integridade e transparência dos registros. 
Assim sendo, Esta análise financeira tem como fim avaliar de forma abrangente os custos envolvidos, os possíveis ganhos diretos e indiretos, o retorno sobre investimento (ROI), o prazo de payback (retorno do investimento) e os principais riscos do projeto. Em suma, busca-se verificar se o investimento no sistema antifraude se justifica diante dos benefícios esperados e sob quais condições isto ocorre.

## 5.2 Levantamento de Custos
Os principais custos do projeto foram levantados considerando a fase de desenvolvimento (10 semanas) e a operação contínua, bem como o custo de oportunidade associado. Incluem-se:
### 5.2.1 Custos de implementação técnica:
 Foram alocadas aproximadamente 900 horas de desenvolvimento (6 desenvolvedores plenos dedicados 15h/semana cada, ao longo de 10 semanas). Com um custo médio de ~R$80/hora, isso representa cerca de R$72.000 em esforço de desenvolvimento. Além disso, há o custo de infraestrutura em nuvem durante o período de desenvolvimento (aprox. 2,5 meses) estimado em ~R$2.500 (considerando ~R$1.000/mês). Esses valores abrangem atividades de codificação, testes iniciais, reuniões de equipe e implementação do modelo de detecção de fraudes. Recursos computacionais para treinamento do modelo (como instâncias de GPU na nuvem, se necessárias) também estão incluídos nesse montante de infraestrutura. É importante ressaltar que os valores de referência foram estimados com base no contexto das práticas de mercado brasileiras para remuneração de desenvolvedores, bem como nos gastos com infraestrutura vigenentes na realização deste projeto.


### 5.2.2 Custos operacionais (suporte e manutenção):
 Após a entrega, o sistema requer infraestrutura contínua e suporte. A despesa com nuvem para manter o modelo em produção gira em torno de R$1.000 mensais (≈ R$12.000 anuais) - considerando-se o gasto mensal de USD 200,00 com Google Cloud. Além disso, será necessário suporte técnico, correções e retraining periódico do modelo para adaptá-lo a novos padrões de fraude. É recomendável prever custos de manutenção anuais equivalentes a cerca de 10–20% do investimento inicial em desenvolvimento【1. Isso corresponde a aproximadamente R$7.000–14.000 por ano em atividades de manutenção (ajustes no modelo, atualização de dados, atendimento a mudanças no sistema etc.). Esses custos garantem que a solução mantenha acurácia e acompanhe a evolução das táticas de fraude, conforme práticas recomendadas (modelos de IA exigem monitoramento e atualização contínuos para manter desempenho). Também devem ser considerados eventuais custos de suporte ao usuário (equipe do CREA-SP que irá operar/verificar os alertas), treinamento da equipe interna para uso da nova ferramenta e eventuais auditorias de segurança ou conformidade, embora estes sejam de menor impacto financeiro direto.


### 5.2.3 Custo de oportunidade: 
Ao priorizar este projeto, o CREA-SP possivelmente deixou de alocar recursos (horas da equipe de TI e orçamento) em outras iniciativas durante as 10 semanas de acompanhamento do desenvolvimento do projeto. Isso pode ter adiado a implementação de funcionalidades ou projetos alternativos que também trariam benefícios à instituição. Embora difícil de quantificar, o custo de oportunidade significa que os ~R$74.500 investidos (desenvolvimento + infraestrutura de dev) e a capacidade de 6 desenvolvedores não puderam ser usados em, por exemplo, melhorias em outros sistemas corporativos, digitalização de processos distintos ou novas features para associados, durante o período. Esse “custo invisível” deve ser reconhecido: se outro projeto poderia gerar valor, houve uma troca em prol do sistema antifraude. No entanto, assumimos que a decisão de focar neste projeto se baseou na maior relevância estratégica de combater fraudes nas ARTs, dado seu impacto potencial em confiança e conformidade.


## 5.3 Estimativa de Impacto Positivo em Métricas de Negócio
A implementação do sistema de detecção de fraudes traz benefícios diretos nas operações e na qualidade dos serviços do CREA-SP, refletindo-se em métricas de desempenho do negócio. Destacam-se:
### 5.3.1 Maior eficiência e cobertura: 
O uso de IA permite analisar as, aproximadamente, 150.000 ARTs recebidas por mês automaticamente, algo inviável manualmente. Cada ART passa a ser verificada pelo modelo em busca de indícios de fraude, ampliando drasticamente o alcance da fiscalização. Isso aumenta a probabilidade de identificar irregularidades em todo o universo de registros, em vez de depender apenas de denúncias ou amostragens manuais esporádicas. Em termos de produtividade, o processo de verificação de fraudes torna-se muito mais ágil – potencialmente em tempo real ou quase imediato, conforme os ARTs são registrados – evitando atrasos e gargalos na detecção.


### 5.3.2 Economia de tempo e recursos humanos: 
Com o sistema filtrando os casos suspeitos, a equipe de fiscalização pode concentrar sua atenção em um volume muito menor de ocorrências sinalizadas. Tendo como base o volume de fraudes indicadas frente ao montante de ARTs na base, bem como na acurácia do modelo atualmente utilizado, estima-se que apenas cerca de 0,0067% das ARTs (aproximadamente 10 por mês) seriam marcadas como possivelmente fraudulentas pelo modelo, considerando sua taxa de precisão. Ou seja, de 150 mil registros, apenas uma dezena necessitaria de verificação humana aprofundada, reduzindo drasticamente o esforço manual comparado a revisar documentos aleatoriamente. Isso economiza horas de trabalho dos analistas e inspetores, que podem ser redirecionadas a outras atividades estratégicas. Conforme estudos, a diminuição de falsos positivos (alertas incorretos) alivia as revisões manuais desnecessárias e poupa tempo e dinheiro. Na prática, o modelo apresenta precisão ~62,9%, significando que a maioria dos alertas serão de fato fraudes reais (cerca de 6 acertos em 10 alertas, no cenário atual). Essa taxa de acerto relativamente alta minimiza retrabalho com investigações inválidas, aumentando a eficiência do processo de compliance.


### 5.3.3 Aumento da efetividade na detecção (qualidade da fiscalização): 
A principal métrica de sucesso do projeto é a taxa de detecção de fraudes (recall) que o modelo atinge. Atualmente, o melhor modelo (uma rede neural MLP implementada em Keras) obteve um recall em torno de 19,1%, ou seja, identifica aproximadamente 1 em cada 5 fraudes existentes. Embora esse número ainda indique que muitas fraudes podem passar sem detecção automática, representa uma melhora substancial frente à situação anterior, em que a detecção dependia de métodos tradicionais e possivelmente identificava uma parcela menor (talvez apenas casos flagrantes ou denunciados). Em termos absolutos, com ~30 fraudes reais ocorrendo por mês, o sistema tende a identificar cerca de 5 a 6 fraudes mensais que podem ser imediatamente tratadas. Esse aumento na quantidade de fraudes corretamente identificadas eleva a qualidade da fiscalização do CREA-SP, traduzindo-se em menos infrações impunes. Além disso, ao reduzir erros de omissão (fraudes que antes não seriam percebidas) e fazê-lo de forma consistente, o modelo contribui para métricas de conformidade: mais infratores sendo responsabilizados significa um maior percentual de cumprimento das regras profissionais.


### 5.3.4 Consistência e redução de erros humanos: 
O uso de um modelo automatizado traz uniformidade à detecção – as mesmas regras e padrões (derivados dos dados) são aplicados a todos os registros, eliminando vieses ou falhas humanas ocasionais na análise. Isso reduz erros humanos tanto do tipo falso negativo (deixar de punir uma fraude) quanto do tipo falso positivo (suspeitar injustamente de um registro legítimo). Vale ressaltar que, com precisão ~62,9%, haverá alguns falsos alarmes (cerca de 3 a 4 por mês, dado ~9-10 alertas gerados para captar ~6 fraudes reais). Contudo, esse nível de falso positivo é bastante gerenciável – representa apenas ~0,0027% de todos os registros – e é compensado pelos ganhos em detecção. Conforme apontado em estudos, minimizar falsos positivos reduz atritos e retrabalhos, otimizando o fluxo operacional. Assim, o trade-off atual entre recall e precisão foi calibrado para manter a carga de trabalho adicional baixa, o que melhora a razão esforço/resultado para a equipe de analistas do CREA-SP. Em suma, a acurácia do modelo nas métricas atuais (F1-score ~29%) indica espaço para melhorias, mas já proporciona um processo mais confiável e padronizado do que a inspeção manual isolada.


### 5.3.5 Melhoria na conformidade e desempenho institucional: 
Detectar fraudes de forma mais assertiva impacta positivamente indicadores institucionais, como o percentual de ARTs regulares no sistema. Cada fraude eliminada do registro contribui para que os dados do CREA-SP reflitam com maior fidelidade a realidade (ou seja, que as ARTs cadastradas correspondam de fato a responsabilidades técnicas legítimas). Isso melhora a conformidade regulatória da instituição e pode ser medido pelo aumento na proporção de registros em conformidade vs. total de registros. Adicionalmente, tempos de resposta menores para identificar e punir fraudes (que antes poderiam demorar meses ou nem ocorrer) elevam a eficácia operacional do Conselho. Internamente, a adoção de IA em um processo-chave é também um indicador de inovação e eficiência no uso de tecnologia pública, algo que pode ser acompanhado em relatórios de gestão.


## 5.4 Projeção de Ganhos Diretos e Indiretos
Com base nas métricas atuais e informações do projeto, é possível estimar os ganhos financeiros diretos advindos da detecção das fraudes, bem como identificar benefícios indiretos e qualitativos importantes para o CREA-SP:
### 5.4.1 Ganho financeiro direto (multas aplicadas): 
Dado o volume mensal de aproximadamente 150.000 ARTs e uma taxa real de fraudes estimada em 0,0205% (cerca de 30 fraudes por mês), podemos calcular o retorno financeiro em forma de multas. No cenário atual (modelo MLP com ~19% de recall), estima-se que ~6 fraudes por mês sejam detectadas automaticamente. Considerando que cada fraude corretamente identificada resulta numa multa média de ~R$1.650 (variando de R$800 a R$2.500 conforme a gravidade), isso equivale a aproximadamente R$9.900 por mês em multas recolhidas graças ao sistema. Em base anual, esse montante seria da ordem de R$118.000/ano em receitas de multas que, sem o projeto, possivelmente não seriam arrecadadas (pois as fraudes poderiam passar despercebidas). Esse é um benefício financeiro diretamente quantificável: o Conselho converte a eficácia do modelo em aumento de receita por meio das penalidades aos fraudadores. Além disso, ao punir fraudes detectadas, o CREA-SP também previne perdas financeiras indiretas – por exemplo, fraudes podem envolver sonegação de taxas de ART ou outros prejuízos, que agora são em parte recuperados.


### 5.4.2 Benefícios indiretos (eficiência, reputação e impacto social): 
Para além do valor monetário das multas, o projeto entrega uma série of ganhos intangíveis, porém altamente relevantes, para o CREA-SP e seus stakeholders:


Reputação institucional e confiança: A capacidade de identificar e atuar sobre fraudes demonstra compromisso do CREA-SP com a ética e a qualidade dos serviços prestados. Isso reforça a imagem da instituição perante os engenheiros, empresas e sociedade, construindo credibilidade e confiança no sistema profissional. Organizações que implementam fortes mecanismos antifraude protegem não apenas seus ativos financeiros, mas também salvaguardam sua reputação e asseguram conformidade com leis e normas 【2】. No longo prazo, um Conselho visto como ativo no combate a fraudes terá maior respeito dos profissionais registrados e do público, fortalecendo o capital institucional.


Transparência e prestação de contas: O projeto aumenta a transparência nos processos do Conselho. Com um relatório de avaliação de modelos e matrizes de risco documentados, bem como detecções de fraude registradas, o CREA-SP passa a dispor de dados concretos sobre a fiscalização das ARTs. Essa transparência facilita a prestação de contas para órgãos de controle e sociedade, mostrando quantas fraudes foram identificadas e tratadas. Cumprir com rigor a função de fiscalizar o exercício profissional atende às expectativas legais e públicas, reduzindo riscos de omissão e possíveis penalidades regulatórias. De fato, melhorar a conformidade regulatória e fortalecer a confiança do público traz benefícios de longo prazo inestimáveis para a posição institucional do Conselho.


Impacto social e segurança pública: A detecção de fraudes em ARTs traz reflexos positivos à sociedade. ARTs fraudulentas podem encobrir obras feitas por pessoas não habilitadas ou sem a devida responsabilidade técnica, gerando riscos à segurança (por exemplo, construções irregulares sujeitas a falhas). Ao eliminar esses registros fraudulentos, o CREA-SP protege a sociedade de potenciais acidentes, garantindo que somente profissionais qualificados assinem projetos e obras. Há, portanto, um ganho social importante: maior garantia de qualidade e segurança nas atividades técnicas, alinhado à missão pública do Conselho. Esse benefício é difícil de mensurar financeiramente, mas envolve evitar custos sociais elevados (colapso de estruturas, vistorias emergenciais, etc.) e preservar vidas e patrimônios.


Efeito desestimulativo:  A implementação visível de um sistema inteligente de detecção tem também o efeito de desencorajar novas fraudes. Saber que há um filtro automatizado rigoroso pode inibir profissionais ou terceiros mal-intencionados de tentar burlar o sistema de ARTs, por medo de serem pegos e punidos. Com o tempo, isso pode levar a uma redução na taxa real de fraudes (% de ARTs fraudulentas), aumentando ainda mais a proporção de registros legítimos. Ainda que, paradoxalmente, menos fraudes signifique menos multas (redução de um ganho financeiro), essa é uma evolução positiva pois indica maior adesão espontânea às normas – objetivo fim da ação do CREA. Em outras palavras, o retorno qualitativo de promover uma cultura de integridade profissional supera em valor o montante de multas que deixariam de ser necessárias.


Aprendizado organizacional e melhorias de processo: Os resultados do modelo (tanto as fraudes identificadas quanto eventuais falsos positivos ou negativos) fornecem insights valiosos sobre vulnerabilidades e padrões de fraude. Por exemplo, se muitas fraudes envolvem determinado tipo de projeto ou região, o CREA-SP pode direcionar campanhas educativas ou auditorias focadas nesses pontos. O projeto, portanto, retroalimenta a gestão com informações para aprimorar processos e regulamentações. Internamente, a equipe envolvida pode desenvolver competências em Big Data, Machine Learning e análise de riscos, conhecimentos que podem ser aplicados em outras frentes no futuro – um benefício intangível em capital humano e inovação.


De maneira resumida, os ganhos diretos do projeto manifestam-se em receita de multas e economia de recursos, enquanto os ganhos indiretos elevam a performance institucional, a confiança dos usuários do sistema CREA-SP e o cumprimento de sua missão pública. Esses últimos, embora não quantificados em reais, são cruciais na avaliação de valor, pois fortalecem a posição do Conselho no longo prazo e contribuem para um ambiente profissional mais ético e seguro.
## 5.5 Cenários de Retorno
Para projetar o retorno do investimento, consideramos três cenários baseados na efetividade da solução e variáveis de contexto, que são: otimista, conservador (médio) e pessimista. Cada cenário reflete uma combinação de taxa de detecção de fraudes e consequentes ganhos financeiros, permitindo avaliar a sensibilidade do ROI a diferentes desempenhos do modelo e condições de uso:
### 5.5.1 Cenário Otimista (alta efetividade): 
Supõe-se uma melhoria significativa na capacidade de detecção do sistema, seja por aperfeiçoamentos no modelo, maior disponibilidade de dados ou ajustes que aumentem o recall sem comprometer muito a precisão. Por exemplo, o modelo poderia identificar 30–50% das fraudes presentes. Nesse panorama, em vez de ~6 fraudes mensais, teríamos algo em torno de 9 a 15 fraudes detectadas por mês. Em termos financeiros, isso representaria R$14 mil a R$25 mil por mês em multas (tomando R$1.650 como média por fraude), ou ~R$180–300 mil por ano de retorno direto. Esse cenário maximista traria ganhos bastante elevados, acelerando o payback e ampliando o ROI. É plausível esperar, em uma situação assim, um ROI acima de 200% no primeiro ano – algo consistente com resultados observados em sistemas de IA bem-sucedidos em detecção de fraude, que frequentemente superam 200–300% de ROI anual. Além do aspecto financeiro, no cenário otimista o impacto institucional seria marcante: fraudes se tornariam exceção rara e o CREA-SP se consolidaria como referência em uso de IA na gestão pública.


### 5.5.2 Cenário Conservador (desempenho médio esperado): 
Corresponde ao desempenho atual projetado do modelo MLP conforme desenvolvido e avaliado. Mantém-se o recall em torno de 19% e precisão ~63%, próximos aos resultados de teste obtidos. Assim, estima-se a detecção de ~6 fraudes por mês, gerando cerca de R$9.900/mês em multas, ou ~R$120 mil/ano. Esse pode ser considerado o cenário-base do projeto – nem especialmente favorável, nem desastroso, mas de acordo com as expectativas iniciais. Nele, o sistema cumpre seu propósito de identificar uma parcela das fraudes, embora longe do total. Os ganhos financeiros diretos, são significativos e tendem a cobrir o investimento inicial dentro de alguns meses (detalhado adiante na análise de payback). O ROI anual fica positivo, ainda que não tão espetacular quanto no cenário otimista. Além disso, mantêm-se os benefícios intangíveis já discutidos (reputação, etc.), que neste cenário médio já são suficientes para justificar a continuidade e aprimoramento do projeto. Assim, no caso conservador o projeto entrega o valor esperado, com retorno financeiro moderado e melhoria gradual dos indicadores de fraude.


### 5.5.3 Cenário Pessimista (baixa efetividade): 
Considera-se a possibilidade de o modelo ter desempenho aquém do esperado ou enfrentar dificuldades na aplicação em produção. Poderia ocorrer, por exemplo, de o recall real ficar abaixo de 10% (detectando talvez apenas 2 ou 3 fraudes por mês), seja por limitações dos dados, mudança nos padrões de fraude (que tornam o modelo obsoleto) ou restrições na implementação. Nesse caso, os ganhos mensais seriam inferiores a R$5 mil (cerca de R$4.950/mês para 3 fraudes, ou ~R$60 mil/ano). Um retorno tão baixo retardaria muito o payback do investimento e poderia tornar o ROI anual inicial inferior a 100%, exigindo vários anos para recuperar o valor investido. Em termos práticos, esse cenário implicaria que o sistema flagra pouquíssimos casos, possivelmente não justificando plenamente os custos de manutenção e esforço dedicado. É um cenário de retorno mínimo, no qual o principal benefício talvez estivessem mais nos aspectos qualitativos (a mensagem de que o CREA-SP tentou inovar contra fraudes) do que em resultados concretos. Deve-se notar que mesmo nesse panorama pessimático, alguma redução de fraude ocorreria e lições seriam aprendidas, mas a viabilidade financeira ficaria em xeque. Esse cenário ressalta a importância de gerenciar riscos e ter planos de mitigação (como melhorar o modelo ou combinar técnicas) caso a efetividade inicial fique abaixo do necessário.


## 5.6 Indicadores Financeiros
Com os cenários traçados, podemos calcular os indicadores de retorno financeiro mais objetivos do projeto, em especial o payback e o ROI, em cada circunstância:
Payback (tempo de retorno do investimento): Este indicador estima em quanto tempo o ganho acumulado ultrapassa o custo inicial do projeto. Tendo como investimento inicial aproximado R$74.500 (desenvolvimento + infraestrutura de implantação), e considerando os fluxos de caixa positivos mensais (receita de multas menos custos operacionais):


### 5.6.1 Payback - Cenário Otimista: 
O payback ocorreria muito rapidamente, em torno de 3 a 4 meses de operação. Com ~R$15–25 mil mensais de retorno bruto e custos operacionais modestos (~R$1–2 mil/mês), o projeto poderia se pagar em menos de um trimestre. Isso significa recuperar o investimento inicial no mesmo exercício e já gerar excedente financeiro no primeiro ano.


### 5.6.2 Payback - Cenário Conservador: 
O payback seria atingido em aproximadamente 7 a 9 meses. Com ~R$10 mil mensais de multas e descontando-se custos mensais, o projeto recuperaria o investimento antes de completar um ano de uso – possivelmente por volta do 8º mês de operação. A partir desse ponto, os ganhos superariam os gastos, indicando sustentabilidade financeira. Este prazo de retorno inferior a 1 ano é um sinal positivo de viabilidade.


### 5.6.3 Payback - Cenário Pessimista: 
O payback se alongaria para cerca de 15 a 18 meses, possivelmente excedendo 1 ano. Com retornos mensais baixos (~R$5 mil) mal cobrindo as despesas operacionais, estima-se que seriam necessários mais de um ano e meio para recuperar o investimento inicial. Esse prazo elevado acende um alerta, pois significa imobilização de capital por muito tempo – o projeto somente se pagaria completamente no segundo ano de atividade, o que pode ser indesejável sob a ótica de investimento público.


ROI (Retorno sobre Investimento): Medido aqui como a razão entre o ganho líquido e o custo do projeto, indica a rentabilidade da iniciativa. Podemos avaliar o ROI aproximado no horizonte de 1 ano após implantação, em cada cenário:


### 5.6.4 Cenário Otimista: 
O ROI anual projetado excederia 200%. Ou seja, o retorno seria pelo menos duas vezes o valor investido já no primeiro ano completo. Em termos práticos, para cada R$1 investido, retornariam R$3 ou mais (incluindo o próprio R$1 inicial). Esse nível de ROI (200–300%+) alinha-se ao reportado por empresas que implementaram IA antifraude com sucesso, muitas das quais veem o investimento “se pagar” múltiplas vezes em 12 meses. Um ROI tão alto evidencia um forte sucesso econômico do projeto.


### 5.6.5 Cenário Conservador: 
O ROI em um ano ficaria em torno de 130–150%. Significa recuperar o investimento integral (100%) e obter um ganho adicional líquido de ~30–50% sobre ele. Por exemplo, investindo ~R$75 mil, o benefício líquido ao fim de um ano pode ser da ordem de R$20–40 mil além do payback. Em outras palavras, cada R$1 investido retornaria cerca de R$1,3–1,5. Esse ROI, embora mais modesto, ainda é positivo e superior a 1 ( >100% ), indicando que o projeto agrega valor financeiro ao CREA-SP no curto prazo. Vale lembrar que esse cálculo de ROI considera apenas ganhos diretos; se pudéssemos quantificar os ganhos indiretos, a atratividade seria ainda maior.


### 5.6.6 Cenário Pessimista: 
O ROI anual estimado seria inferior a 100%, na faixa de 50–80% talvez. Isso significa que após um ano o retorno acumulado não teria compensado todo o investimento – por exemplo, cada R$1 investido retornaria apenas R$0,5–0,8 nesse período inicial. Um ROI de 50% implica que somente metade do investimento foi recuperado em um ano. Embora o ROI pudesse melhorar em anos subsequentes (atingindo 100% em ~2 anos, conforme o payback previsto), esse resultado denota um desempenho abaixo do ideal. O projeto, nesse caso, teria uma rentabilidade baixa e dependeria de continuidade e melhorias para eventualmente justificar o investimento.


Em suma, pelos indicadores financeiros, o projeto mostra-se viável e atrativo nos cenários otimista e médio, com retorno do capital em menos de um ano e ROI anual expressivo. Mesmo no caso conservador básico, o investimento praticamente se paga no primeiro ano de operação, sugerindo que o risco financeiro é relativamente baixo diante do potencial de ganho. Apenas no cenário pessimista extremo é que o ROI ficaria aquém, ressaltando a importância de se trabalhar para evitar ou corrigir tal situação.

## 5.7 Pontos de Incerteza e Variáveis Críticas
Apesar das projeções promissoras, há diversas incertezas e fatores críticos que podem influenciar os resultados reais do projeto. É fundamental mapeá-los e acompanhá-los de perto:
### 5.7.1 Volume de ARTs e demanda real: 
As projeções assumem ~150.000 ARTs mensais de forma constante. No entanto, esse número pode variar com o tempo, seja por sazonalidade (p.ex., menos obras em certos meses) ou por conjuntura econômica (aquecimento ou retração no setor de engenharia). Menos ARTs significam menos oportunidades de fraudes (reduzindo o ganho potencial), enquanto um volume maior pode elevar tanto fraudes quanto custos de processamento. O modelo de custos deve ser flexível para diferentes volumes de dados.


### 5.7.2 Taxa de fraude e comportamento dos fraudadores: 
A incidência real de fraudes (0,0205%) pode não ser fixa. Há incerteza se fraudadores continuarão agindo no mesmo ritmo ou padrão após a implantação do sistema. Dois efeitos opostos são possíveis: (a) Efeito desestimulador: a presença do detector pode reduzir as tentativas de fraude, baixando as ocorrências (ótimo para a conformidade, mas reduzindo multas arrecadadas); ou (b) Adaptação maliciosa: fraudadores podem mudar suas táticas para escapar do modelo (e.g., passando a fraudar atributos que o modelo atual não monitora). Este último exigiria ajustes constantes. Assim, o retorno do projeto dependerá de quão dinâmicos forem os fraudadores e de nossa capacidade de resposta. Monitorar novos tipos de fraude emergentes e atualizar o sistema rapidamente se fará de extrema importância.


### 5.7.3 Desempenho do modelo em produção: 
Há o risco de que o modelo não mantenha em produção a mesma performance observada nos testes, seja por diferenças nos dados reais, limitações de integração ou falta de atualização. O recall de ~19% pode cair se o modelo enfrentar dados não vistos ou mudança de conceitos ao longo do tempo. Além disso, métricas podem degradar sem manutenção: modelos de IA requerem retraining contínuo para se adaptar a novos padrões e manter acurácia. Se não houver investimento em atualizações (por exemplo, incorporando fraudes recém descobertas ao dataset de treinamento), a efetividade pode cair para níveis pessimistas. Essa variável crítica reforça a necessidade de suporte técnico constante e de uma reserva de recursos para melhorias evolutivas do algoritmo.


### 5.7.4 Qualidade e disponibilidade dos dados: 
O projeto depende de dados históricos de ARTs (e das identificadas como fraude) para treinar e refinar os modelos. Caso haja pouca disponibilidade de exemplos de fraude (o que já ocorre na base de dados), o modelo pode ficar limitado. Mudanças nos sistemas de registro de ART (p.ex., novos campos, novos tipos de ARTs ou mudança nas faixas de preço) também podem exigir recalibração. Se por algum motivo ocorrer falha na coleta de dados ou se os dados de entrada tiverem erros, isso afeta diretamente a performance. Dados limpos e atualizados são insumos críticos; a falta deles introduz incerteza nos resultados do modelo.


### 5.7.5 Taxas de falsos positivos e negativos:
 O balanço entre precision e recall é delicado. Uma taxa de falsos positivos mais alta que a prevista (precisão menor) poderia sobrecarregar a equipe com investigações desnecessárias e gerar insatisfação (profissionais sendo falsamente acusados, por exemplo). Isso afetaria a eficiência e possivelmente a aceitação do sistema internamente. Por outro lado, falsos negativos (fraudes não detectadas) em excesso reduzem o benefício esperado e podem minar a confiança no sistema (“o modelo não pega nada importante”). Encontrar e manter o ponto ótimo de calibração do modelo é um desafio contínuo. Qualquer alteração nesse equilíbrio impacta diretamente o ROI – mais falsos positivos aumentam custo operacional, mais falsos negativos diminuem receita de multas.


### 5.7.6 Engajamento da equipe e integração no processo: 
A eficácia real do projeto não depende só da tecnologia, mas também de como as pessoas e processos se ajustam a ela. Um risco é a resistência dos fiscais ou gestores em confiar nos alertas do modelo ou em ajustar seus workflows. Se os alertas do sistema forem ignorados ou subutilizados pela equipe (por falta de treinamento, preconceito contra IA, etc.), o retorno cai drasticamente. É crítico promover treinamento dos usuários finais, para que os casos sinalizados sejam devidamente investigados e resultem nas ações (multas, punições) esperadas.


Em face dessas incertezas, é importante que o projeto conte com uma matriz de riscos bem definida, já esboçada na documentação deste projeto, incluindo planos de mitigação (ex: realizar pilotos, ajustar parâmetros gradualmente, ter apoio da liderança do CREA-SP para mudanças de processo, etc.). A flexibilidade e a capacidade de adaptação serão essenciais para navegar por essas variáveis sem comprometer os resultados esperados.
## 5.8 Conclusões e Recomendações

Com base na análise, o projeto “Detecção de Fraudes em ARTs” do CREA-SP mostra-se, em geral, economicamente viável e estrategicamente válido. Sob expectativas conservadoras, o investimento inicial (~R$75 mil) tende a ser recuperado em menos de um ano de operação, graças às multas provenientes das fraudes detectadas. O ROI projetado é positivo mesmo em cenários medianos, indicando que os benefícios financeiros superam os custos em horizonte relativamente curto. Mais importante, os benefícios intangíveis  agregam um valor difícil de mensurar, mas extremamente relevante. Esses benefícios de longo prazo, ligados à conformidade regulatória e à confiança do público, têm valor inestimável e solidificam a posição do CREA como uma entidade ativa e moderna. Em suma, o investimento se justifica frente aos riscos identificados, pois mesmo considerando as incertezas, os potenciais ganhos (financeiros e não financeiros) fazem deste projeto um passo alinhado com a missão do CREA-SP e com as tendências de digitalização na gestão pública.
Para além dos fatores acima, por fins demonstrativos, abaixo se faz possível visualizar uma tabela que sintetiza os custos e os retornos estimados em cada cenário desta análise.


<div align="center">
  <figcaption><b>Tabela 01</b> - Tabela de Custos e Retornos da Análise Financeira</figcaption> 
</div>

| Categoria                          | Otimista (~12 fraudes/mês)         | Conservador (~6 fraudes/mês)       | Pessimista (~3 fraudes/mês)        |
|------------------------------------|------------------------------------|------------------------------------|------------------------------------|
| **Custos Iniciais**                |                                    |                                    |                                    |
| Desenvolvimento (900h @ R$80/h)    | 72.000                             | 72.000                             | 72.000                             |
| Infraestrutura (2,5 meses)         | 2.500                              | 2.500                              | 2.500                              |
| **Subtotal Custos Iniciais**       | **74.500**                         | **74.500**                         | **74.500**                         |
|                                    |                                    |                                    |                                    |
| **Custos Operacionais Anuais**     |                                    |                                    |                                    |
| Infraestrutura em nuvem (12 meses) | 12.000                             | 12.000                             | 12.000                             |
| Manutenção e suporte técnico       | 14.000                             | 14.000                             | 14.000                             |
| **Subtotal Operacional (ano 1)**   | **26.000**                         | **26.000**                         | **26.000**                         |
|                                    |                                    |                                    |                                    |
| **Ganhos Anuais Diretos**          |                                    |                                    |                                    |
| Multas aplicadas (média R$1.650)   | ~R$237.600 (12 fraudes/mês)        | ~R$118.800 (6 fraudes/mês)         | ~R$59.400 (3 fraudes/mês)          |
| Benefícios indiretos               | Não mensurável (reputação, etc.)   | Não mensurável (reputação, etc.)   | Não mensurável (reputação, etc.)   |
| **Subtotal Ganhos Anuais**         | **237.600+**                       | **118.800+**                       | **59.400+**                        |
|                                    |                                    |                                    |                                    |
| **Resumo Financeiro (Ano 1)**      |                                    |                                    |                                    |
| Investimento inicial total         | 74.500                             | 74.500                             | 74.500                             |
| Custos anuais recorrentes          | 26.000                             | 26.000                             | 26.000                             |
| Ganho direto anual (multas)        | 237.600                            | 118.800                            | 59.400                             |
| **ROI esperado (Ano 1)**           | ((237.600-26.000-74.500)/74.500) ≈ **+186%** | ((118.800-26.000-74.500)/74.500) ≈ **+24%** | ((59.400-26.000-74.500)/74.500) ≈ **-56%** |
| **Payback estimado**               | 3–4 meses                          | 7–9 meses                          | 15–18 meses                        |

<div align="center">
  <figcaption><b>Fonte:</b> - T Friendz </figcaption> 
</div>

<b></b>Assim sendo, para assegurar que o projeto alcance todo seu potencial de retorno e mitigar os pontos críticos, são recomendadas as seguintes ações e aprimoramentos contínuos:

<b>Investir na melhoria da performance do modelo: </b>:
O recall atual (~19%) embora útil, deixa espaço para evolução. Deve-se considerar novas iterações de modelagem para elevar a taxa de detecção – seja coletando mais dados de fraude (por exemplo, consolidando casos históricos de anos anteriores), seja experimentando algoritmos mais avançados (como ensembles, métodos de anomaly detection ou modelos de aprendizado não supervisionado que possam pegar padrões desconhecidos), ou ajustando o threshold de decisão visando capturar mais fraudes (mesmo que com algum aumento controlado de falsos positivos). A meta em médio prazo poderia ser dobrar o recall (30-40%) mantendo precisão aceitável, o que impulsionaria substancialmente o ROI no futuro. Também é válido acompanhar de perto as métricas de desempenho em produção e implementar um ciclo de melhoria contínua do modelo, alimentado pelos novos exemplos de fraude identificados (ou não identificados) a cada mês.

<b>Integração institucional e capacitação:</b> Para colher os benefícios esperados, é necessário integrar o uso do sistema antifraude aos processos do CREA-SP. Isso inclui treinar a equipe de fiscalização e gestão para interpretar os resultados do modelo e agir rapidamente. Protocolos claros devem ser definidos: o que fazer quando o sistema sinaliza uma ART suspeita? Idealmente, criar um fluxo de trabalho onde a notificação de fraude gera automaticamente um caso para averiguação formal, atribuído a um inspetor, com prazos e procedimentos padrão. A alta direção do Conselho deve apoiar explicitamente a iniciativa, reforçando a mensagem de confiança na tecnologia e exigindo seu uso efetivo. Realizar workshops de treinamento com os funcionários sobre o funcionamento básico da IA (por exemplo, explicando que a precisão não é 100% e como lidar com falsos alarmes) ajudará na adoção cultural da ferramenta. Quanto mais integrada e aceita a solução for, mais ela entregará resultado prático.


<b>Comunicação e transparência com stakeholders: </b>Divulgar, de forma apropriada, os resultados alcançados pelo projeto também é benéfico. Recomenda-se incluir nos relatórios anuais do CREA-SP indicadores de fraudes detectadas e prevenidas após a implementação do sistema, evidenciando a eficácia da medida. Isso presta contas à sociedade e aos profissionais, mostrando que as anuidades e esforços estão revertendo em melhorias concretas (maior lisura nas ARTs). Além disso, compartilhar o sucesso do projeto em fóruns profissionais ou com outros CREAs pelo país pode render troca de experiências e até parcerias (por exemplo, outros regionais adotando soluções semelhantes, aumentando a base de dados de fraudes conhecida nacionalmente). Tal comunicação também reforça a imagem positiva do CREA-SP como órgão inovador e comprometido com a integridade.


Finalizando, a análise indica que o projeto em questão tem um embasamento sólido e alinhado aos objetivos do CREA-SP. A relação custo-benefício tende a ser favorável, especialmente quando se contabiliza o valor intangível de aprimorar a governança e a confiança no conselho profissional. Com os devidos cuidados na implementação e pós-implementação – manutenção técnica, adesão da equipe, mitigação de riscos – o projeto tem tudo para gerar um impacto positivo duradouro, pagando-se financeiramente e deixando um legado de inovação e transparência. Em um mundo onde sistemas de IA antifraude vêm entregando retornos transformadores (ROI de centenas de por cento) e otimização operacional, o CREA-SP posiciona-se na vanguarda ao adotar essa solução. Recomenda-se, portanto, a continuidade e apoio integral a este projeto, complementado pelas melhorias sugeridas, de modo a maximizar o valor entregue à instituição e à sociedade.