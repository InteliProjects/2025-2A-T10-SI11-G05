# Documentação Sprint 3

## Sumário
- [Documentação Sprint 3](#documentação-sprint-3)
  - [Sumário](#sumário)
- [1.0 Business Model Canvas (BMC)](#10-business-model-canvas-bmc)
  - [1.1 Introdução BMC](#11-introdução-bmc)
  - [1.2 O Business Model Canvas](#12-o-business-model-canvas)
    - [Blocos do BMC](#blocos-do-bmc)
  - [1.3 Conclusão](#13-conclusão)
- [2.0 Análise PESTEL](#20-análise-pestel)
  - [2.1 P – Politics](#21-p--politics)
  - [2.2 E – Economics](#22-e--economics)
  - [2.3 S – Social](#23-s--social)
  - [2.4 T – Technology](#24-t--technology)
  - [2.5 E – Environment](#25-e--environment)
  - [2.6 L – Legal](#26-l--legal)
  - [2.7 Tabela](#27-tabela)
- [3.0 Documentação do Front-end — Projeto CREA-SP](#30-documentação-do-front-end--projeto-crea-sp)
  - [3.1 Estrutura da Plataforma](#31-estrutura-da-plataforma)
  - [3.2 Fluxo de Navegação](#32-fluxo-de-navegação)
    - [3.2.1 Página Inicial (Login e Cadastro)](#321-página-inicial-login-e-cadastro)
    - [3.2.2 Dashboard](#322-dashboard)
  - [3.3 Funcionalidades Principais](#33-funcionalidades-principais)
    - [3.3.1 Aba Home — Indicadores e Métricas](#331-aba-home--indicadores-e-métricas)
    - [3.3.2 Aba Consultar ART — Upload e Análise](#332-aba-consultar-art--upload-e-análise)
    - [3.3.3 Aba Consultar ART — Escolha do modelo](#333-aba-consultar-art--escolha-do-modelo)
  - [3.4 Perspectivas de Evolução](#34-perspectivas-de-evolução)
  - [3.5 Conclusão](#35-conclusão)
- [4. Relatório de Avaliação de Modelos](#4-relatório-de-avaliação-de-modelos)
  - [Seção 1 — Avaliação de Métricas e Análise de Erros](#seção-1--avaliação-de-métricas-e-análise-de-erros)
  - [1.1 Introdução às Métricas de Avaliação](#11-introdução-às-métricas-de-avaliação)
    - [**Precisão (Precision)**](#precisão-precision)
    - [**Recall (Sensibilidade)**](#recall-sensibilidade)
    - [**F1-Score**](#f1-score)
    - [**AUC-ROC (Área sob a Curva ROC)**](#auc-roc-área-sob-a-curva-roc)
  - [1.2 Resultados Observados nos Notebooks](#12-resultados-observados-nos-notebooks)
    - [**1.2.1 Conjunto *Processos***](#121-conjunto-processos)
    - [**1.2.2 Conjunto *ARTs***](#122-conjunto-arts)
  - [1.3 — Análise de Erros](#13--análise-de-erros)
  - [1.3.1 O que é uma matriz de confusão?](#131-o-que-é-uma-matriz-de-confusão)
  - [1.3.2 Metodologia aplicada](#132-metodologia-aplicada)
  - [1.3.3 Matrizes por Modelo](#133-matrizes-por-modelo)
    - [**Logistic Regression (Processos)**](#logistic-regression-processos)
    - [**Decision Tree (Processos)**](#decision-tree-processos)
    - [**Deep Learning (Processos)**](#deep-learning-processos)
    - [**Logistic Regression (ARTs)**](#logistic-regression-arts)
    - [**MLP (ARTs)**](#mlp-arts)
  - [1.3.3 Conclusão](#133-conclusão)
  - [Seção 2 — Curvas de Aprendizado](#seção-2--curvas-de-aprendizado)
  - [2.1 O que são curvas de aprendizado?](#21-o-que-são-curvas-de-aprendizado)
  - [2.2 Metodologia aplicada](#22-metodologia-aplicada)
  - [2.3 Resultados por modelo](#23-resultados-por-modelo)
    - [**Logistic Regression (Processos)**](#logistic-regression-processos-1)
    - [**Decision Tree (Processos)**](#decision-tree-processos-1)
    - [**Deep Learning (Processos)**](#deep-learning-processos-1)
    - [**Logistic Regression (ARTs)**](#logistic-regression-arts-1)
    - [**MLP (ARTs)**](#mlp-arts-1)
  - [2.4 Discussão sobre eficiência de treinamento](#24-discussão-sobre-eficiência-de-treinamento)
  - [2.5 Conclusão da Seção](#25-conclusão-da-seção)
  - [Seção 3 — Discussão sobre Generalização](#seção-3--discussão-sobre-generalização)
  - [3.1 O que é generalização?](#31-o-que-é-generalização)
  - [3.2 Evidências e Análise](#32-evidências-e-análise)
  - [3.4 Conclusão da Seção](#34-conclusão-da-seção)
  - [Seção 4 — Novos Modelos Com Base Única](#seção-4--novos-modelos-com-base-única)
    - [4.1 Sumário Executivo](#41-sumário-executivo)
    - [4.2 Escopo, Dados e Rótulo](#42-escopo-dados-e-rótulo)
    - [4.3 Análise de Overfitting e Underfitting](#43-análise-de-overfitting-e-underfitting)
    - [4.4 Complemento](#44-complemento)
  - [Seção 5 — Avaliação das Métricas e Matriz de Confusão](#seção-5--avaliação-das-métricas-e-matriz-de-confusão)
    - [5.1 Relatórios de Classificação](#51-relatórios-de-classificação)
    - [5.2 Comparação Direta dos Modelos (ARTs)](#52-comparação-direta-dos-modelos-arts)
    - [5.3 Vizualização das Novas Métricas - Base ART](#53-vizualização-das-novas-métricas---base-art)
      - [5.3.1 Métricas da Regressão Logística](#531-métricas-da-regressão-logística)
      - [5.3.2 Métricas do Keras (MLP)](#532-métricas-do-keras-mlp)
    - [5.4 Conclusão da Seção](#54-conclusão-da-seção)
  - [Seção 6 — Comparação Final dos Modelos](#seção-6--comparação-final-dos-modelos)
    - [6.1 Métricas de Desempenho (Conjunto de Teste)](#61-métricas-de-desempenho-conjunto-de-teste)
      - [6.1.1 Processos — Sprint passada (benchmark)](#611-processos--sprint-passada-benchmark)
      - [6.1.2 ARTs — Sprint II (antes do corte) vs **Sprint atual (≥2021)**](#612-arts--sprint-ii-antes-do-corte-vs-sprint-atual-2021)
      - [6.1.3 Visualizações das Métricas](#613-visualizações-das-métricas)
      - [6.1.4 Análise de Erros (ARTs, teste ≥2021)](#614-análise-de-erros-arts-teste-2021)
      - [6.1.5 Curvas de Aprendizado \& Diagnóstico](#615-curvas-de-aprendizado--diagnóstico)
    - [6.2 Conclusões e Próximos Passos](#62-conclusões-e-próximos-passos)
  - [6.3 Conclusão Final do Relatório](#63-conclusão-final-do-relatório)
- [5.0 Referências](#50-referências)

# 1.0 Business Model Canvas (BMC)

## 1.1 Introdução BMC
&emsp;&emsp;O Business Model Canvas (BMC) é um framework estratégico que permite visualizar de forma estruturada os principais elementos que compõem o modelo de negócio de um projeto. Para o contexto do CREA-SP, este artefato foi utilizado para organizar hipóteses sobre clientes, proposta de valor, atividades, recursos e estrutura de custos da solução preditiva para detecção de inconformidades em ARTs.  

&emsp;&emsp;O objetivo central é compreender como a iniciativa se sustenta e gera valor, tanto do ponto de vista institucional quanto social, facilitando a comunicação com stakeholders e orientando as próximas etapas do desenvolvimento.


## 1.2 O Business Model Canvas

<div align="center">
  <p><b>Figura 01 - Business Model Canvas </b></p>
  <img src="https://res.cloudinary.com/dp4liildh/image/upload/v1757708156/Business_Model_Canvas_eztdit.png" alt="Business Model Canvas">
  <p>Autoria própria (2025).</p>
</div>

### Blocos do BMC

**Parceiros**  
O projeto depende fortemente do CREA-SP como parceiro institucional, pois a autarquia fornece os dados históricos de ARTs e valida as hipóteses levantadas. Além disso, o Inteli atua como parceiro acadêmico responsável pela pesquisa e desenvolvimento. Instituições como SEADE e IBGE surgem como fontes de dados secundários relevantes, possibilitando correlação entre variáveis socioeconômicas e emissão de ARTs. Por fim, fornecedores de tecnologia que oferecem soluções em OCR, IA generativa e infraestrutura em nuvem são essenciais para lidar com a complexidade dos dados não estruturados e garantir o processamento em escala.

**Atividades**  
As atividades centrais do modelo concentram-se na curadoria e pré-processamento dos dados, assegurando a qualidade e a consistência das informações utilizadas na modelagem. A partir disso, o desenvolvimento de modelos preditivos com técnicas de Deep Learning e NLP representa o núcleo da inovação proposta. Outras atividades incluem a engenharia de atributos, testes iterativos e a validação junto a fiscais, garantindo que os resultados reflitam as necessidades práticas do CREA-SP.

**Recursos**  
Os principais recursos do projeto são os dados históricos de ARTs, tanto estruturados quanto não estruturados, que servem de base para o treinamento e validação dos modelos. A equipe multidisciplinar, composta por especialistas em dados, design de interfaces e auditores do CREA-SP, é igualmente fundamental. Para viabilizar o processamento, o projeto demanda infraestrutura tecnológica robusta em servidores e nuvem, além do conhecimento regulatório interno da autarquia, indispensável para interpretar corretamente os padrões de inconformidade.

**Proposta de Valor**  
A proposta de valor está centrada em oferecer uma solução que permita a detecção proativa de fraudes e inconformidades em ARTs, reduzindo a subjetividade atualmente presente na análise manual. Com isso, busca-se proporcionar maior transparência e confiabilidade ao processo fiscalizatório, ao mesmo tempo em que se estrutura uma base de dados organizada e reutilizável que poderá ser aproveitada em futuras iniciativas de inovação do CREA-SP.

**Relacionamento com Clientes**  
O relacionamento com os auditores e técnicos do CREA-SP se dará por meio de suporte contínuo e treinamentos que garantam a correta utilização da ferramenta. Também está previsto o uso de workshops de engajamento e ciclos de feedback para ajustar e aprimorar o sistema de acordo com a experiência dos usuários. Essa dinâmica busca criar confiança no uso do modelo e estimular a adoção prática da solução no dia a dia.

**Segmento de Clientes**  
O segmento principal de clientes é composto pelos fiscais e auditores do CREA-SP, que utilizarão diretamente a plataforma para triagem de ARTs. Em segundo plano, a área de Inovação e Tecnologia da autarquia também se beneficia do projeto ao modernizar processos internos. Indiretamente, a sociedade civil é impactada positivamente com maior segurança em obras e serviços, enquanto órgãos de controle externo, como TCU e Ministério Público, podem utilizar os resultados como subsídio para fiscalizações complementares.

**Canais**  
A entrega de valor ocorrerá principalmente por meio de uma plataforma web interna voltada aos auditores. Essa plataforma será acompanhada de dashboards e relatórios analíticos que facilitarão a interpretação dos resultados. Workshops e treinamentos também funcionam como canais de disseminação e capacitação, além da comunicação institucional promovida pelo CREA-SP junto a seus profissionais registrados.

**Estrutura de Custos**  
A estrutura de custos do projeto é composta por despesas relacionadas à coleta e tratamento de dados, infraestrutura computacional em nuvem e contratação de recursos humanos especializados. Também devem ser considerados os custos de treinamento de usuários e a manutenção contínua da solução, garantindo que ela se mantenha atualizada e eficiente ao longo do tempo.

**Fluxo de Receita (ou Geração de Valor)**  
Embora não exista uma receita financeira direta, o projeto gera valor em diferentes dimensões. Institucionalmente, aumenta a eficiência do CREA-SP ao tornar o uso de seus recursos mais estratégico. Socialmente, promove maior segurança à população, ao reduzir o risco de obras conduzidas por profissionais irregulares. Além disso, o sistema reduz custos indiretos ao evitar fiscalizações ineficazes e abre espaço para potenciais parcerias futuras com órgãos públicos.


## 1.3 Conclusão
&emsp;&emsp;A construção do Business Model Canvas para o projeto reforça como a iniciativa está fundamentada em uma proposta de valor clara e alinhada às necessidades do CREA-SP. O exercício de detalhar cada bloco permitiu compreender a interdependência entre parceiros, recursos e atividades essenciais, além de reforçar que os principais ganhos se concentram na eficiência institucional e no impacto social.  
&emsp;&emsp;Esse artefato consolida uma visão integrada do projeto e servirá como base para análises complementares, como a PESTEL, garantindo que a solução se mantenha estratégica e sustentável.


# 2.0 Análise PESTEL
&emsp;&emsp;
A análise PESTEL é uma ferramenta que serve para identificar e avaliar fatores externos que podem impactar uma organização ou no caso do grupo, o projeto relacionado ao CREA-SP, a ferramenta chega nesta análise dividindo os fatores em 6 grupos: Políticos, Econômicos, Sociais, Tecnológicos, Ambientais e Legais. A ideia por trás da análise PESTEL vem de aumentar o conhecimento macro, para assim antecipar os riscos e oportunidades que não estão diretamente sob controle, mas que acabam influenciando a performance do projeto. Conforme a Investopedia (2025): “É uma técnica de gestão que permite a uma organização avaliar elementos externos-chave que podem impactar suas atividades ou seu desempenho.”

## 2.1 P – Politics
&emsp;&emsp; Visto que o projeto está relacionado a um órgão público, o CREA-SP, que por sua vez está subordinado às diretrizes do Conselho Federal de Engenharia e Agronomia (CONFEA) e, indiretamente, a instituições de controle governamental, existem diversos fatores políticos que tem influência no projeto. Mudanças na administração, orçamento ou novas regulações podem influenciar  o ritmo de implementação e a efetividade do projeto. A estabilidade institucional do CREA traz credibilidade para o projeto, mas mudanças no governo e na gestão pública podem trazer certos desalinhamentos. O impacto político é positivo, pois a associação com instituições renomadas ajuda a reforçar a confiabilidade do projeto, embora haja um certo risco de impactos negativos devido a alterações políticas, com probabilidade média. Pensando nesses riscos, é recomendado realizar um monitoramento contínuo das políticas públicas, e manter contato direto com as instituições, além de manter uma documentação dos processos e dos planos de contingência.

## 2.2 E – Economics
&emsp;&emsp;O projeto com a sua automação tende a reduzir custos operacionais ao minimizar o esforço com análises manuais, permitindo maior foco em casos de maior risco e relevância. Isso gera ganhos de eficiência e melhor alocação de recursos humanos, e orçamento. No cenário macro-econômico, certas movimentaçõea em setores como construção civil e agronegócio afetam diretamente o volume de ARTs o que pode acabar elevando a demanda por fiscalização, que por conseqência pode elevar os recursos para manter o projeto ativo. O impacto econômico é considerado majoritariamente positivo, com probabilidade alta de interferência no projeto. Vale aplicar certas técnicas como análise de cenários, previsões da demanda relacionada as ARTs, estrutura modular para garantir o sucesso do projeto em diferentes cenários econômicos.

## 2.3 S – Social
&emsp;&emsp;No âmbito social, o projeto ajuda a fortalecer a reputação do CREA como órgão regulador eficiente e inovando como instituição. Com o projeto, e o resultado positivo da redução de fraudes, o projeto acaba por promover maior justiça na fiscalização e melhorar a eficiência institucional, a percepção do público tende a ser positiva. Porém, vale a atenção com relação a resistências por parte dos usuários internos, que podem recear a substituição de suas funções por automações. O impacto social é positivo e altamente provável. Como estratégia, recomenda-se uma comunicação clara sobre o papel do sistema como ferramenta de apoio, e não substituto, além de treinamentos, envolvimento participativo das equipes e campanhas de divulgação dos resultados alcançados.

## 2.4 T – Technology
&emsp;&emsp;O projeto utiliza diversas tecnologias para analisar o grande volume de dados relacionados as ARTs, como por exemplo redes neurais profundas, processamento de linguagem natural (NLP) e reconhecimento óptico de caracteres (OCR), o que ajuda a análisar estes dados em diversos formatos. Essa diversidade de formatos representa tanto uma oportunidade quanto um desafio. A ausência da padronização pode gerar algumas nconsistências e vieses nos dados, o que pode afetar a acurácia dos modelos. Para contornar esses riscos, o projeto usa diversas técnicas de balanceamento de dados. Apesar de ser algo complexo, este tipo de tecnologia oferece um grande potencial para uma futura escalabilidade e auxilia na precisão na análise. O impacto é positivo, com probabilidade média de surgimento de problemas técnicos relacionados as ferramentas. Para reduzir este risco, precisa-se de um monitoramento contínuo da performance do projeto, revisão periódica e ajuste dos modelos, e manter a equipe de tecnologia do CREA alinhada e treinada para com o projeto, para saber revisar e ajustar o modelo.


## 2.5 E – Environment
&emsp;&emsp;Apesar do projeto não ter impacto ambiental direto, ele possui efeito indireto. A utilização do projeto, levando a redução de fraudes, reduz também o número de projetos irregulares, os quais infringem regras ambientais, e geram riscos adicionais ao meio ambiente. Além disso, a digitalização de processos reduz a necessidade de deslocamentos frequentes de fiscais e também a necessidade de uso de papel e relacionados, o que leva a uma redução da pegada de carbono das operações no longo prazo. O impacto ambiental é positivo, embora indireto, e sua probabilidade é média. Estratégias recomendadas incluem mensuração e divulgação de indicadores de sustentabilidade, incentivo a práticas ecológicas no CREA-SP, e incorporação de dados ambientais como parte das análises futuras da plataforma.


## 2.6 L – Legal
&emsp;&emsp;O projeto deve sempre estar alinhado com a Lei Geral de Proteção de Dados (LGPD), todos os processos relacionados à coleta, tratamento, análise e armazenamento de dados devem estar em total conformidade com a lei, outro tópico em relação ao âmbito legal do projeto, se dá com a definição de fraudes, é importante destacar que a ferramenta que o projeto traz não substitui a atuação humana na definição de fraudes, mas funciona como suporte ao trabalho dos fiscais, O impacto legal é positivo quando o projeto se mantém alinhado com as leis, porém, pode ser negativo caso ocorra algum tipo de vazamento de dados ou uso indevido. A probabilidade de impacto é média. O CREA deve estar ciente e preparar normas de compliance, controle técnico e jurídico sobre o uso da ferramenta, além de atualizações em caso de mudanças na constituição.

## 2.7 Tabela

&emsp;&emsp; Abaixo há uma tabela para ajudar com um resumo da análise acima

| **Fator**     | **Observações Principais** | **Impacto Potencial** | **Probabilidade** | **Estratégias Sugeridas** |
|---------------|----------------------------|------------------------|-------------------|----------------------------|
| **Político**  | Relacionamento com CONFEA e órgãos governamentais; estabilidade institucional; riscos com mudanças administrativas e políticas públicas. | Positivo (institucional), com risco negativo em mudanças políticas | Média | Monitoramento de políticas públicas, contato com instituições, documentação dos processos e planos de contingência. |
| **Econômico** | Automação reduz custos; dependência de setores como construção civil e agronegócio; aumento de ARTs pode elevar demanda. | Positivo (eficiência e escalabilidade) | Alta | Análise de cenários, projeção de demanda de ARTs, estrutura modular para adaptação a diferentes contextos econômicos. |
| **Social**    | Reforça imagem do CREA como inovador; promove justiça na fiscalização; risco de resistência interna dos servidores. | Positivo (reputação), atenção à resistência interna | Alta | Comunicação clara, treinamentos, envolvimento das equipes, campanhas de divulgação. |
| **Tecnológico** | Uso de IA, NLP e OCR; desafios com inconsistência dos dados; risco de viés técnico; necessidade de manutenção contínua. | Positivo (inovação e precisão), risco técnico | Média | Monitoramento de performance, revisão periódica dos modelos, capacitação da equipe técnica. |
| **Ambiental** | Redução de fraudes evita danos ambientais; menor necessidade de papel e deslocamentos; impacto indireto na pegada de carbono. | Positivo (sustentabilidade indireta) | Média | Medição de indicadores ambientais, incentivo a práticas sustentáveis, uso de dados ambientais no sistema. |
| **Legal**     | Conformidade com LGPD; cuidado com privacidade de dados; ferramenta é apoio à fiscalização e não substituição. | Positivo (se em conformidade), risco se houver vazamento ou uso indevido | Média | Política de compliance, controle jurídico e técnico, atualização conforme mudanças legais. |

# 3.0 Documentação do Front-end — Projeto CREA-SP

<div align="justify">
&emsp;&emsp;Nesta sprint, a fins práticos, ao invés de um mockup, desenvolveu-se um front-end navegável, buscando evitar retrabalhos e se ter uma melhor gestão do tempo empenhado pelo grupo. O front-end foi desenvolvido com o apoio da plataforma Lovable e tem como finalidade oferecer uma interface simples, acessível e eficiente para que os analistas do CREA-SP possam interagir com o modelo de deep learning responsável por identificar inconformidades e possíveis fraudes em Anotações de Responsabilidade Técnica (ARTs). A plataforma foi projetada com base em princípios de usabilidade, segurança e experiência do usuário, garantindo que profissionais sem conhecimento técnico em ciência de dados possam utilizar o sistema de forma intuitiva.
</div>

## 3.1 Estrutura da Plataforma

<div align="justify">
&emsp;&emsp;O sistema é uma aplicação web dividida em módulos que refletem as necessidades práticas dos fiscais e auditores. Sua arquitetura prioriza a clareza visual e o acesso rápido às funcionalidades principais, permitindo tanto consultas rápidas quanto a análise detalhada de ARTs. A plataforma foi concebida inicialmente como uma PoC (Prova de Conceito), mas já contempla recursos escaláveis para versões futuras.
</div>

<div align="justify">
  A plataforma pode ser acessada clicando 
  <a href="https://crea-art-analyzer.lovable.app/" target="_blank" rel="noopener">aqui</a>.  

  A fim de testes, o login pode ser feito com as credenciais informadas abaixo:
  <ul>
    <li>Login: davi.motta@sou.inteli.edu.br</li>
    <li>Chave de acesso: 123456</li>
  </ul>
</div>


## 3.2 Fluxo de Navegação

### 3.2.1 Página Inicial (Login e Cadastro)
<div align="justify">
&emsp;&emsp;A tela inicial contém o login seguro, garantindo que apenas usuários autorizados tenham acesso ao sistema. Existe também a aba de cadastro de novos usuários, que futuramente será restrita apenas a administradores. No momento, por se tratar de uma PoC, essa funcionalidade ainda está disponível de forma aberta.
</div>

<div align="center">
  <figcaption><b>Figura 02</b> - Tela de Login: Entrar</figcaption>  
</div>
<div align="center">
  <img src="https://res.cloudinary.com/dukgpgxwc/image/upload/v1757722056/login-1_ih6tqt.png" width="600">
</div>

<div align="center">
  <figcaption><b>Figura 03</b> - Tela de Login: Cadastrar</figcaption>  
</div>
<div align="center">
  <img src="https://res.cloudinary.com/dukgpgxwc/image/upload/v1757722056/login-1_ih6tqt.png">
</div>

### 3.2.2 Dashboard
<div align="justify">
&emsp;&emsp;Após o login, o usuário acessa o Dashboard, composto por duas abas principais:  
1. Home — Apresenta indicadores gerais das ARTs analisadas.  
2. Consultar ART — Permite a inserção e análise individualizada de ARTs.
</div>

<div align="center">
  <figcaption><b>Figura 04</b> - Dashboard inicial</figcaption>  
</div>
<div align="center">
  <img src="[x](https://res.cloudinary.com/dukgpgxwc/image/upload/v1757722057/consulta-2_fxrdjf.png)" width="600">
</div>

## 3.3 Funcionalidades Principais

### 3.3.1 Aba Home — Indicadores e Métricas
<div align="justify">
&emsp;&emsp;Na aba inicial, são disponibilizadas métricas que auxiliam no monitoramento e análise preliminar das ARTs:  
- Total de ARTs analisadas  
- Cidade ou UF mais comum  
- Valor médio pago (a ser substituído por número de ARTs em faixa crítica de probabilidade de fraude)  

Esses indicadores são alimentados a partir de arquivos .csv carregados diretamente na plataforma, permitindo análises em larga escala e alinhadas à realidade operacional do CREA-SP. Além disso, nesta aba também é possível buscar por ARTs específicas através de suas informações, dado que o analista do CREA-SP pode subir bases com alto volume de dados e ter interesse em analisar um grupo ou um tipo de ART em específico
</div>

<div align="center">
  <figcaption><b>Figura 05</b> - Barra de Pesquisa (aba Home)</figcaption> 
</div>
<div align="center">
  <img src="https://res.cloudinary.com/dukgpgxwc/image/upload/v1757722056/Home-2_nodtrv.png" width="600">
</div>

### 3.3.2 Aba Consultar ART — Upload e Análise
<div align="justify">
&emsp;&emsp;Nesta seção, o usuário pode inserir dados de ARTs por diferentes meios:  
- Upload de imagens (com extração de texto via OCR)  
- Upload de PDF  
- Captura de foto em tempo real  
- Preenchimento manual de campos (funcionalidade que será reduzida futuramente apenas às variáveis utilizadas pelo modelo)  

A tela de consulta de ARTs pode ser acessada no canto superior direito da plataforma, através do botão "Consultar ART", como visto na Figura 06. Nesta seção é possível inputar ARTs utilizando a ferramenta de upload de imagem, de buscar ART por foto - a qual abre diretamente a câmera do usuário e extrai o texto da foto tirada - e fazer o upload de um arquivo PDF de uma ART.

<div align="center">
  <figcaption><b>Figura 06</b> - Tela de Consulta de ART</figcaption>  
</div>
<div align="center">
  <img src="https://res.cloudinary.com/dukgpgxwc/image/upload/v1757722056/consulta1_sc4wge.png" width="600">
</div> 

Além disso, também há a possibilidade de inputar manualmente as informações da ART, o que pode ser útil para checagens rápidas por analistas do CREA-SP mesmo quando estes não dispõem de arquivos .csv, pdfs, imagens ou câmera. Nesse sentido, as variáveis requeridas no input manual podem ser visualizadas nas Figuras 07 e 08.

<div align="center">
  <figcaption><b>Figura 07</b> - Input Manual 1 </figcaption>  
</div>
<div align="center">
  <img src="https://res.cloudinary.com/dukgpgxwc/image/upload/v1757722057/consulta-2_fxrdjf.png" width="600">
</div>

<div align="center">
  <figcaption><b>Figura 08</b> - Input Manual 2</figcaption> 
</div>
<div align="center">
  <img src="https://res.cloudinary.com/dukgpgxwc/image/upload/v1757722056/consulta-3_hhh4il.png" width="600">
</div>

### 3.3.3 Aba Consultar ART — Escolha do modelo
<div align="justify">

Em complemento aos fatores citados acima, após a seção de uploads, há uma seção para a escolha do modelo preditivo a ser utilizado (com ou sem rede neural). Esta ideia surgiu do fato que o grupo está trabalhando com diversos modelos e estes tem apresentado comportamentos mais ou menos positivos a depender da situação. Assi, sendo, uma solução poderia ser alterar o modelo utilizado para ter diferentes perspectivas da análise de probabilidade de fraudes. No entanto, esta é uma feature que ainda está sendo estressada e por isso pode ser descontinuada. De todo modo, mesmo que se mantenha, o objetivo é que esta funcionalidade seja visível apenas a usuários com perfil de administrador. Isto pode ser visto na Figura 09.
</div>

<div align="center">
  <figcaption><b>Figura 09</b> - Escolha do modelo </figcaption>  
</div> 
<div align="center">
  <img src="https://res.cloudinary.com/dukgpgxwc/image/upload/v1757722057/consulta-4_hf7ze4.png" width="600">
</div>

## 3.4 Perspectivas de Evolução

<div align="justify">
&emsp;&emsp;Embora a versão atual seja uma Prova de Conceito, há planos claros para evolução da interface, entre eles:  
- Implementação de tipos de usuário (administrador e comum), com permissões distintas  
- Restrição do cadastro de novos usuários apenas a administradores  
- Integração com mecanismos de escolha e versionamento do modelo, disponível apenas para usuários com perfil de administrador  
- Redução dos campos manuais para apenas aqueles realmente utilizados pelo modelo, otimizando a experiência do usuário  

Neste sentido, quando se fala de redução de campos, deseja-se que estes limitem-se apenas as variáveis citadas abaixo, as quais são utilizadas como input no modelo preditivo:
- VL_PAGO 
- UNIDADE_GRE_OBRA 
- CIDADE_OBRA 
- UF_OBRA 
- TIPO_ART 
- OBRA_SERV 
- ATIVIDADES 
- ANO_REG 
- MES_REG 
</div>

## 3.5 Conclusão

<div align="justify">
&emsp;&emsp;O front-end desenvolvido é parte central da entrega do projeto, pois traduz a complexidade técnica do modelo preditivo em uma ferramenta prática de uso cotidiano pelos auditores e analistas do CREA-SP. Com ele, torna-se possível subir dados em massa, consultar casos individuais e acompanhar métricas agregadas, sempre com foco em simplicidade, interpretabilidade e escalabilidade. Essa interface é um passo fundamental para tornar a inteligência artificial aplicada à fiscalização acessível e efetiva, alinhada à missão do CREA-SP de garantir a integridade e a conformidade das ARTs.
</div>

<br>

# 4. Relatório de Avaliação de Modelos

O relatório abaixo apresenta uma avaliação detalhada do desempenho de diferentes algoritmos de aprendizado de máquina aplicados à detecção de fraudes de ARTs. Para a elaboração desse documento foram considerados dois conjuntos distintos (*Processos* e *ARTs*), com foco em explorar:

- **Métricas de desempenho:** precisão, recall, F1-score e AUC-ROC.
- **Análise de erros:** falsos positivos e falsos negativos.
- **Curvas de aprendizado reais:** avaliando eficiência de treinamento.
- **Discussão sobre generalização:** capacidade dos modelos de extrapolar para dados não vistos.
- **Visualizações comparativas:** gráficos e tabelas que facilitam a interpretação.

O desafio central deste problema é o desbalanceamento de classes: as fraudes representam uma minoria dos casos, tornando especialmente crítico priorizar métricas como recall e AUC-ROC.

O relatório a seguir está organizado com base nos desenvolvimentos por Sprints:

- **Sprint 2:** Seções 1, 2 e 3.
- **Sprint 3:** Seções 4 e 5.
- **Comparação entre Sprints:** Seção 6.

---

## Seção 1 — Avaliação de Métricas e Análise de Erros

## 1.1 Introdução às Métricas de Avaliação

&emsp;&emsp;No processo de detecção de fraudes, o simples uso da acurácia pode ser enganoso devido ao desbalanceamento de classes: nas bases de dados recebidas, tanto de processos quanto ARTs, os casos de fraude são minoria absoluta em relação às emissões legítimas. Assim, métricas mais robustas são necessárias.

As principais métricas avaliadas foram:

### **Precisão (Precision)**

$Precision=VPVP+FPPrecision = \frac{VP}{VP + FP}$

- Mede a proporção de predições de fraude que realmente eram fraudes.
- Alta precisão → poucos falsos positivos.
- Evita acusar clientes legítimos de fraude.

### **Recall (Sensibilidade)**

$Recall=VPVP+FNRecall = \frac{VP}{VP + FN}$

- Mede a proporção de fraudes corretamente detectadas.
- Alta sensibilidade → poucos falsos negativos.
- Fundamental em fraude, pois não detectar fraude (FN) leva a diversos riscos, principalmente por se tratar de ARTs.

### **F1-Score**

$F1=2⋅Precision⋅RecallPrecision+RecallF1 = 2 \cdot \frac{Precision \cdot Recall}{Precision + Recall}$

- Média harmônica entre precisão e recall.
- Busca equilíbrio: um modelo que acerta fraudes, mas também gera muitos falsos alarmes, terá F1 mais baixo.

### **AUC-ROC (Área sob a Curva ROC)**

- Mede a capacidade de distinguir entre fraude e não fraude em todos os limiares de decisão.
- Valores próximos de 1.0 indicam separação quase perfeita.
- Robustez contra variação de threshold; avalia a discriminação global do modelo.

---

## 1.2 Resultados Observados nos Notebooks

### **1.2.1 Conjunto *Processos***

<div align="center">
<p><b>Tabela 01</b> - Métricas do Conjunto de Processos</p>
  
| **Modelo** | **Precisão** | **Recall** | **F1** | **Accuracy** | **AUC-ROC** |
| --- | --- | --- | --- | --- | --- |
| Logistic Regression | 1.000 | 0.789 | 0.882 | 0.915 | 0.966 |
| Decision Tree | 0.905 | 1.000 | 0.950 | 0.957 | 0.964 |
| Deep Learning | 0.889 | 0.696 | 0.780 | 0.845 | 0.898 |

<sup><b>Fonte:</b> Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

**Interpretação:**

- *Decision Tree* obteve recall perfeito (nenhuma fraude passou despercebida) e boa precisão → equilíbrio ideal.
- *Logistic Regression* obteve uma precisão perfeita (nenhum falso positivo), mas deixou passar fraudes (recall 0.789).
- *Deep Learning* não alcançou o desempenho esperado, mostrando recall baixo e sinais de overfitting.

---

### **1.2.2 Conjunto *ARTs***

<div align="center">
<p><b>Tabela 02</b> - Métricas do Conjunto de ARTs</p>
  
| **Modelo** | **Precisão** | **Recall** | **F1** | **Accuracy** | **AUC-ROC** |
| --- | --- | --- | --- | --- | --- |
| Regressão Logística | 0.712 | 0.649 | 0.679 | 0.693 | 0.790 |
| MLP (Rede Neural) | 0.719 | 0.693 | 0.706 | 0.711 | 0.795 |

<sup><b>Fonte:</b> Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

**Interpretação:**

- Ambos os modelos apresentaram resultados modestos, com recall em torno de 0.65–0.70.
- A precisão e o recall próximos indicam underfitting (incapacidade de aprender padrões significativos).
- AUC-ROC < 0.80 mostra limitação na separação entre fraude e não fraude.

---

## 1.3 — Análise de Erros

## 1.3.1 O que é uma matriz de confusão?

A matriz de confusão é uma ferramenta utilizada para compreender como um modelo de classificação acerta e erra suas previsões.

Cada ‘bloco’ representa a comparação entre classe real e classe prevista:

- **Verdadeiro Positivo (VP):** fraudes corretamente detectadas.
- **Verdadeiro Negativo (VN):** ARTs legítimas corretamente classificadas.
- **Falso Positivo (FP):** ARTs legítimas classificadas incorretamente como fraude.
- **Falso Negativo (FN):** fraudes classificadas incorretamente como ARTs legítimas.

---

## 1.3.2 Metodologia aplicada

- As matrizes foram obtidas diretamente das predições dos modelos nos conjuntos de teste disponíveis nos notebooks.
- Cada célula corresponde ao número absoluto de exemplos naquela categoria (VP, VN, FP, FN).
- A interpretação foi feita considerando o trade-off entre recall (detecção de fraudes) e precisão (evitar alarmes falsos).

---

## 1.3.3 Matrizes por Modelo

### **Logistic Regression (Processos)**

- Precisão perfeita (nenhum falso positivo).
- Mas recall limitado (4 fraudes não foram detectadas).

<br>

<div align="center">
  <p><b>Figura 10</b> - Matriz de Confusão: Logistic Regression (Processos)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1757707792/Captura_de_tela_2025-09-12_152346_ebgznf.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

**Interpretação:** modelo conservador, só alerta em casos muito seguros → perde fraudes.

### **Decision Tree (Processos)**

- Recall perfeito (nenhuma fraude passou).
- Poucos FP (2 transações legítimas bloqueadas).
    
<br>

<div align="center">
  <p><b>Figura 11</b> - Matriz de Confusão: Decision Tree (Processos)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1757707792/Captura_de_tela_2025-09-12_152357_giwlja.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

**Interpretação:** excelente para detectar fraudes; ligeiro custo em experiência do cliente.

### **Deep Learning (Processos)**

- Recall mais baixo (7 fraudes não detectadas).
- Alguns FP.
    
<br>

<div align="center">
  <p><b>Figura 12</b> - Matriz de Confusão: Deep Learning (Processos)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1757707792/Captura_de_tela_2025-09-12_152409_p9uszk.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

**Interpretação:** modelo instável, sofre de overfitting → desempenho ruim em generalização.

### **Logistic Regression (ARTs)**

- Recall baixo (muitas fraudes perdidas).
- Muitos FP também.
    
<br>

<div align="center">
  <p><b>Figura 13</b> - Matriz de Confusão: Logistic Regression (ARTs)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1757707793/Captura_de_tela_2025-09-12_152421_zqhsog.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

**Interpretação:** forte underfitting, não consegue distinguir bem fraude de legítimo.

### **MLP (ARTs)**

- Recall levemente superior ao da regressão logística.
- Ainda muitos erros (FP e FN).
    
<br>

<div align="center">
  <p><b>Figura 10</b> - Matriz de Confusão: MLP (ARTs)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1757707793/Captura_de_tela_2025-09-12_152436_xvqvt5.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

**Interpretação:** modelo mais expressivo que a logística, mas ainda insuficiente → underfitting.

---

## 1.3.3 Conclusão

&emsp;&emsp;A análise comparativa mostra que os modelos treinados com a base de Processos superaram amplamente aqueles baseados em ARTs. O Decision Tree destacou-se pelo recall com ótimo resultado, eliminando falsos negativos e maximizando a detecção de fraude, enquanto a Logistic Regression obteve precisão elevada, útil para reduzir falsos positivos. Em contrapartida, o Deep Learning apresentou baixo recall e indícios de overfitting, ficando abaixo do esperado. Já os modelos de ARTs (LogReg e MLP) não conseguiram discriminar adequadamente as classes, evidenciando underfitting e alta taxa de erros, o que exige uma etapa de otimização e melhor desenvolvimento desses modelos.

&emsp;&emsp;Entretanto, o fato de o melhor desempenho até então ter surgido nos modelos de ‘Processos’ expõe uma limitação crítica: essa base contém informações que só estão disponíveis após a ART já ter evoluído para um processo, o que contradiz o propósito do projeto de detectar fraudes antes desse estágio. Isso significa que, embora os resultados com processos demonstrem um melhor potencial dos algoritmos, eles não podem ser diretamente aplicados ao cenário real do projeto. Assim, a principal implicação é que o desafio não reside apenas na escolha do modelo, mas na qualidade e adequação dos atributos utilizados, reforçando a necessidade de aprimorar a base e a construção dos modelos de ARTs para torná-los capazes de sustentar uma detecção preditiva eficaz.

---

## Seção 2 — Curvas de Aprendizado

## 2.1 O que são curvas de aprendizado?

As curvas de aprendizado são representações gráficas que mostram como o desempenho de um modelo evolui à medida que:

- Nos modelos clássicos (Logistic Regression, Decision Tree), aumentamos a quantidade de dados de treino utilizados.
- Nos modelos de Deep Learning (Redes Neurais e MLP), avançamos ao longo das épocas de treinamento.

Elas são essenciais para identificar três situações comuns em aprendizado de máquina:

- **Boa generalização:** curvas de treino e validação próximas, em nível alto e estável.
- **Overfitting:** curva de treino muito acima da curva de validação (modelo “memoriza” os dados).
- **Underfitting:** ambas as curvas baixas (modelo incapaz de aprender padrões).

---

## 2.2 Metodologia aplicada

Para construir as curvas apresentadas:

- **Modelos clássicos (Processos e ARTs):** aplicamos a lógica da função learning_curve do *scikit-learn*, medindo o desempenho progressivamente em 10%, 30%, 50%, 70% e 100% dos dados de treino.
- **Modelos de Deep Learning:** utilizamos o histórico de treinamento do Keras, registrando a evolução da acurácia em treino e validação ao longo de 10 épocas.
- Os valores foram extraídos diretamente dos notebooks de construção do modelo da sprint 2 ****(*Modelos Processos* e *Modelos ARTs*).

---

## 2.3 Resultados por modelo

### **Logistic Regression (Processos)**

- Curvas de treino e validação próximas e estáveis.
- Não há indícios de sobreajuste.
  
<br>

<div align="center">
  <p><b>Figura 14</b> - Curva de Aprendizado: Logistic Regression (Processos)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1757707792/Captura_de_tela_2025-09-12_092010_nauzob.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

**Conclusão:** excelente capacidade de generalização; métrica AUC-ROC estabilizada em 0.966.

### **Decision Tree (Processos)**

- Treino atinge 100% rapidamente.
- Validação estabiliza em torno de 0.95.
- Gap pequeno, mas visível.
    
<br>

<div align="center">
  <p><b>Figura 15</b> - Curva de Aprendizado: Decision Tree (Processos)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1757707792/Captura_de_tela_2025-09-12_092028_rueimj.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>   

**Conclusão:** modelo poderoso, com recall perfeito, mas sujeito a risco de overfitting se a profundidade não for controlada.

### **Deep Learning (Processos)**

- Acurácia de treino cresce até 99%.
- Acurácia de validação estabiliza em ~84%.
- Gap crescente → **overfitting**.
    
<br>

<div align="center">
  <p><b>Figura 16</b> - Curva de Aprendizado: Deep Learning (Processos)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1757707792/Captura_de_tela_2025-09-12_092044_lgyjdd.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

**Conclusão:** o modelo aprende rápido, mas não generaliza bem; precisa de regularização (dropout, early stopping).

### **Logistic Regression (ARTs)**

- Desempenho baixo e próximo em treino e validação (~70%).
    
<br>

<div align="center">
  <p><b>Figura 17</b> - Curva de Aprendizado:: Logistic Regression (ARTs)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1757707792/Captura_de_tela_2025-09-12_092100_jaif4h.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

**Conclusão:** o modelo sofre de underfitting, não captura padrões relevantes.

### **MLP (ARTs)**

- Resultados ligeiramente melhores que a regressão logística (~72%).
- Gap pequeno entre treino e validação.
    
<br>

<div align="center">
  <p><b>Figura 18</b> - Curva de Aprendizado: MLP (ARTs)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1757707792/Captura_de_tela_2025-09-12_092145_qbgb4o.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

**Conclusão:** apesar de ser rede neural, mostra underfitting, indicando falta de atributos discriminativos.

---

## 2.4 Discussão sobre eficiência de treinamento

- **Logistic Regression (Processos):** rápido, estável, excelente baseline.
- **Decision Tree (Processos):** eficiente, mas pode superajustar se não houver poda/profundidade controlada.
- **Deep Learning (Processos):** computacionalmente caro e ineficiente no cenário atual (dados insuficientes para sua complexidade).
- **Modelos ARTs:** rápidos, mas pouco informativos, resultando em underfitting.

---

## 2.5 Conclusão da Seção

&emsp;&emsp;As curvas de aprendizado ajudam a enxergar além dos números das métricas e mostram como cada modelo realmente aprende com os dados. No caso do Decision Tree e da Logistic Regression, as curvas se mantêm próximas e estáveis entre treino e teste, sinal de que esses modelos simples conseguem aprender bem os padrões sem exagerar na memorização. Já o Deep Learning cresce rápido no treino, mas se cansa no teste, o que é um indício claro de que ele está “decorando” os exemplos em vez de aprender algo útil para novos casos. Por outro lado, as curvas dos modelos baseados em ARTs ficam baixas tanto no treino quanto no teste, mostrando que eles não conseguem extrair informações relevantes dos atributos disponíveis (underfitting). Dessa forma, a principal conclusão a partir das curvas de aprendizado é que modelos simples funcionam melhor com os dados atuais, mas que o verdadeiro gargalo está na qualidade das informações das ARTs, logo precisamos buscar um outro jeito de abordar os dados que temos.

---


## Seção 3 — Discussão sobre Generalização

## 3.1 O que é generalização?

Generalização é a capacidade de um modelo de aprender padrões reais nos dados de treino e aplicá-los com sucesso a novos dados não vistos.

- Um modelo que generaliza bem mantém desempenho similar em treino e teste.
- Um modelo que não generaliza apresenta:
    - **Overfitting:** acerta demais no treino, mas falha no teste.
    - **Underfitting:** falha tanto no treino quanto no teste, incapaz de aprender padrões relevantes.

Na detecção de fraudes, a generalização é ainda mais crítica:

- Novas fraudes podem diferir das anteriores.
- O modelo precisa capturar padrões robustos em vez de memorizar casos específicos.

---

## 3.2 Evidências e Análise

<div align="center">
<p><b>Tabela 02</b> - Coletânea Comparativa dos Modelos</p>
  
| **Modelo** | **Conjunto** | **Evidências de Generalização** | **Comparação com os Demais Modelos** |
| --- | --- | --- | --- |
| Logistic Regression | Processos | Curvas de treino e teste próximas e estáveis; AUC-ROC 0.966; boa generalização; modelo simples e robusto; baixo risco de overfitting | Mais estável que Decision Tree e Deep Learning; baseline confiável; não atinge desempenho máximo, mas generaliza melhor |
| Decision Tree | Processos | Treino 100% (risco de memorizar), teste com desempenho alto (recall perfeito, precisão alta, AUC-ROC 0.964); generaliza bem no conjunto atual, mas risco de sobreajuste em bases maiores ou heterogêneas | Desempenho ótimo no conjunto atual, mas menos confiável em cenários maiores; mais propenso a overfitting que Logistic Regression |
| Deep Learning | Processos | Treino próximo de 100%, teste com recall limitado (0.696); gap evidente entre treino e teste; sofre overfitting; memoriza treino e não extrapola bem para novas fraudes | Desempenho inferior à Decision Tree e Logistic Regression; overfitting evidente; não recomendado sem ajustes adicionais |
| Logistic Regression | ARTs | Treino e teste baixos (~0.70); underfitting; modelo não aprende padrões relevantes, mas não superajusta; capacidade de generalização limitada | Melhor que MLP em simplicidade e robustez; ambos apresentam underfitting; desempenho geral fraco |
| MLP | ARTs | Treino e teste modestos (~0.72), próximos entre si; underfitting; sem sinais de overfitting; capacidade de generalização limitada | Ligeiramente melhor em métricas que Logistic Regression ARTs, mas ainda apresenta underfitting; capacidade limitada de generalização |

<sup><b>Fonte:</b> Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

---

## 3.4 Conclusão da Seção

&emsp;&emsp;Nos Processos, Decision Tree apresenta melhor desempenho, combinando recall máximo e alta AUC-ROC, enquanto Logistic Regression oferece generalização estável como baseline; Deep Learning sofre overfitting e baixa capacidade de extrapolação. Nos ARTs, tanto regressão quanto MLP apresentam underfitting, indicando limitação na captura de padrões relevantes.

&emsp;&emsp;Em suma, a capacidade de generalização depende não apenas da arquitetura do modelo, mas, de forma decisiva, da qualidade, diversidade e representatividade dos dados de entrada. Para alcançar desempenho confiável, é imprescindível ajustar modelos e realizar engenharia de features de acordo com o contexto, garantindo que os dados forneçam informações suficientes para que o modelo aprenda padrões reais, evitando tanto underfitting quanto overfitting.

---

## Seção 4 — Novos Modelos Com Base Única 

### 4.1 Sumário Executivo

&emsp;&emsp;Nos experimentos com a base de **ARTs (2021+ corte temporal)**, o modelo **MLP Keras (chunked)** superou a Regressão Logística esparsa em métricas críticas para o cenário de fraude.

* **Ranking (AP):** MLP ≈ 0,187 contra LogReg ≈ 0,075.
* **F1-score:** MLP obteve 0,2933, quase o dobro da LogReg (0,1567).
* **Precisão e Recall (classe fraude):** MLP ≈ 0,6289 e 0,1912 vs LogReg ≈ 0,1673 e 0,1473.
* **Impacto prático:** em um cenário com prevalência extremamente baixa (\~0,0205%), o ganho em AP e precisão representa um avanço substancial frente ao baseline aleatório.

&emsp;&emsp;Nos benchmarks da base de 'Processos' (Sprint 2), a Decision Tree atingiu recall 1.00 e AUC-ROC 0.964, servindo como “teto informacional” (melhor resultado possível em atributos pós-processo). Entretanto, esses atributos não são viáveis em produção, pois só existem quando a ART já se converteu em processo.

---

### 4.2 Escopo, Dados e Rótulo

- **Fonte principal**: BigQuery `crea.arts_model_slim` (derivada de `arts_parquet` com limpeza, unificação de status e engenharia).
- **Corte temporal**: **`ANO_REG ≥ 2021`** (reduzir efeitos de pandemia/obsolescência, Sprint atual).
- **Rótulo (Sprint atual)**: `y=1` se **ANULADA** ou **CANCELADA**; `y=0` se **REGISTRADA** ou **BAIXADA** (proxy de fraude/irregularidade).
- **Prevalência (teste 2021+)**: \~**0,0205%** (extremo desbalanceamento). **Accuracy** é pouco informativa; priorizamos **AUC-PR, AUC-ROC, Precision, Recall, F1**.
  
- **Features** (resumo):
  * **Texto**: `TEXTO_COMBINADO` = `ATIVIDADES` + `OBSERVACAO_ART` (+ comprimentos `TEXT_LEN_*`).
  * **Categóricas**: `UNIDADE_GRE_OBRA`, `CIDADE_OBRA`, `UF_OBRA`, `TIPO_ART`, `OBRA_SERV`.
  * **Numéricas/temporais**: `VL_PAGO`, `ANO_REG`, `MES_REG`.
- **Particionamento & balanceamento**: split estratificado pós-corte; **undersampling** apenas no treino; **recalibração opcional** de probabilidades ao prior real.

---

### 4.3 Análise de Overfitting e Underfitting

**ARTs (Sprint 3):**
- Regressão Logística sofre de *underfitting*: não captura padrões relevantes, recall baixo e F1 muito limitado.
- MLP, treinado com pipeline otimizado (SVD + undersampling + early stopping), apresentou melhor poder de ranking sem sinais fortes de overfitting, mas recall ainda restrito.

**Processos (Sprint 2):**
- Decision Tree: risco de *overfitting* controlado (treino bem sucedido, validação próxima).
- Deep Learning: *overfitting* claro, memoriza exemplos bem mas falha na generalização.

---

### 4.4 Complemento

- **Temporal**: manter validação por janelas (treino em T, teste em T+Δ) para monitorar *drift*.
- **Subgrupos**: estabilidade por UF/tipo/valor/comprimento de texto.
- **Shift**: comparar distribuições treino×teste (KS/PSI simples) e mudanças de política.
- **Erro fora‑da‑amostra**: holdout fixo + cross‑val quando viável.
  
---

## Seção 5 — Avaliação das Métricas e Matriz de Confusão

### 5.1 Relatórios de Classificação

&emsp;&emsp;As tabelas a seguir detalham precisão, recall e F1-score, evidenciando como cada modelo lida com a classe rara de fraude sem que o desbalanceamento distorça a análise.

<div align="center">
<p><b>Tabela 03</b> - Nova Regressão Logística (ARTs)</p>

| Classe           | Precision | Recall | F1-score   | Suporte   |
| ---------------- | --------- | ------ | ---------- | --------- |
| 0 (Legítima)     | 0.9998    | 0.9998 | 0.9998     | 1.554.260 |
| 1 (Fraude)       | 0.1673    | 0.1473 | 0.1567     | 319       |
| **Acurácia**     |           |        | **0.9997** | 1.554.579 |
| **Macro avg**    | 0.5835    | 0.5736 | 0.5783     | 1.554.579 |
| **Weighted avg** | 0.9997    | 0.9997 | 0.9997     | 1.554.579 |

<sup><b>Fonte:</b> Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

*Interpretação:*
&emsp;&emsp;Apesar da acurácia global próxima de 1.0, o desempenho na classe fraude é fraco (precisão 0.167; recall 0.147). Isso significa muitos falsos positivos e, pior, grande número de fraudes não detectadas. O F1 de 0.1567 reforça que o modelo não consegue equilibrar confiabilidade e cobertura, sendo inadequado para uso operacional.

---

<div align="center">
<p><b>Tabela 04</b> - Nova Keras MLP (ARTs)</p>

| Classe           | Precision | Recall | F1-score   | Suporte   |
| ---------------- | --------- | ------ | ---------- | --------- |
| 0 (Legítima)     | 0.9998    | 1.0000 | 0.9999     | 1.554.260 |
| 1 (Fraude)       | 0.6289    | 0.1912 | 0.2933     | 319       |
| **Acurácia**     |           |        | **0.9998** | 1.554.579 |
| **Macro avg**    | 0.8144    | 0.5956 | 0.6466     | 1.554.579 |
| **Weighted avg** | 0.9998    | 0.9998 | 0.9998     | 1.554.579 |

<sup><b>Fonte:</b> Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

*Interpretação:*
&emsp;&emsp;O MLP melhora significativamente: precisão em fraudes de 0.629 (quase 4x superior à LogReg) e F1 de 0.2933. Embora o recall continue baixo (0.191), o modelo captura mais fraudes absolutas (61 vs 47 da LogReg) e reduz falsos positivos (36 vs 234). Isso torna seus alertas mais confiáveis e operacionais.

---

### 5.2 Comparação Direta dos Modelos (ARTs)

&emsp;&emsp;Para consolidar os resultados, a Tabela 05 apresenta a comparação direta dos dois modelos, incluindo métricas adicionais como AUC-ROC, AUC-PR (AP) e limiar de decisão utilizado.

<div align="center">
<p><b>Tabela 05</b> - Comparação Geral Sprint 3</p>

| Modelo    | ROC-AUC | AP     | Accuracy | F1     | Precision | Recall | Threshold |
| --------- | ------- | ------ | -------- | ------ | --------- | ------ | --------- |
| LogReg    | 0.8207  | 0.0749 | 0.9997   | 0.1567 | 0.1673    | 0.1473 | 0.0202    |
| Keras MLP | 0.8091  | 0.1872 | 0.9998   | 0.2933 | 0.6289    | 0.1912 | 0.0135    |

<sup><b>Fonte:</b> Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

*Interpretação:*
- **AUC-ROC:** ambos ~0.81, mostrando separação global moderada.
- **AP (AUC-PR):** MLP destaca-se (0.187 vs 0.075), métrica mais relevante em bases desbalanceadas.
- **F1-score:** MLP praticamente dobra o valor em relação à LogReg.
- **Precision vs Recall:** MLP prioriza precisão, reduzindo falsos positivos. LogReg falha em ambos os aspectos.
- **Threshold:** o ponto ótimo do MLP é mais baixo (0.0135 vs 0.0202), permitindo capturar mais fraudes sem comprometer demais a confiabilidade.

---

### 5.3 Vizualização das Novas Métricas - Base ART

#### 5.3.1 Métricas da Regressão Logística

<br>

<div align="center"> 
  <p><b>Figura 19</b> - Curva ROC: Logistic Regression (ARTs)</p> 
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758116444/Captura_de_tela_2025-09-17_090857_hqoxaj.png" width="400px"> 
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup> 
  </div> 
  
<br> 

<div align="center"> 
  <p><b>Figura 20</b> - Curva Precision-Recall: Logistic Regression (ARTs)</p> 
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758116461/Captura_de_tela_2025-09-17_090921_ioxuwe.png" width="400px"> 
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup> 
  </div> 
  
<br> 

<div align="center"> 
  <p><b>Figura 21</b> - Matriz de Confusão: Logistic Regression (ARTs)</p> 
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758116462/Captura_de_tela_2025-09-17_090946_dcmpis.png" width="400px"> 
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup> 
</div> 

<br>

*Interpretação:*
&emsp;&emsp;A LogReg apresenta AUC-ROC aceitável (0.8207), mas AUC-PR muito baixo (0.0749). Na prática, isso significa baixa capacidade de separar fraudes em limiares úteis, resultando em elevado número de erros.

---

#### 5.3.2 Métricas do Keras (MLP)

<br>

<div align="center">
  <p><b>Figura 22</b> - Curva ROC: Keras MLP (ARTs)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758116462/Captura_de_tela_2025-09-17_091027_bnopdu.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

<div align="center">
  <p><b>Figura 23</b> - Curva Precision-Recall: Keras MLP (ARTs)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758116462/Captura_de_tela_2025-09-17_091050_gdonwt.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

<div align="center">
  <p><b>Figura 24</b> - Matriz de Confusão: Keras MLP (ARTs)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758116464/Captura_de_tela_2025-09-17_091105_kovptm.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

*Interpretação:*
&emsp;&emsp;O MLP mantém AUC-ROC semelhante à LogReg, mas com AUC-PR muito superior (0.1872). Isso reflete maior capacidade de destacar fraudes nas primeiras posições de ranking, com precisão elevada e número reduzido de falsos positivos. Ainda assim, o recall permanece limitado, exigindo novos ajustes para maior cobertura.

---

### 5.4 Conclusão da Seção

- **Logistic Regression (sparse):** útil como baseline, mas sofre de underfitting severo e não detecta fraudes de forma confiável.
- **MLP (Keras):** representa avanço significativo: maior precisão, ranking superior e F1 praticamente dobrado. Ainda carece de recall, mas já é viável operacionalmente em cenários de classe rara.
- O trade-off atual favorece o MLP, que deve ser refinado com engenharia de features e calibração para ampliar recall sem perder confiabilidade.

---

## Seção 6 — Comparação Final dos Modelos

### 6.1 Métricas de Desempenho (Conjunto de Teste)

#### 6.1.1 Processos — Sprint passada (benchmark)

<div align="center">
<p><b>Tabela 06</b> - Modelos de 'Processo'</p>

| Modelo              | Precision |    Recall |        F1 |  Accuracy |   AUC‑ROC |
| ------------------- | --------: | --------: | --------: | --------: | --------: |
| Logistic Regression | **1,000** |     0,789 |     0,882 |     0,915 | **0,966** |
| Decision Tree       |     0,905 | **1,000** | **0,950** | **0,957** |     0,964 |
| Deep Learning       |     0,889 |     0,696 |     0,780 |     0,845 |     0,898 |

<sup><b>Fonte:</b> Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

**Leitura**: Árvores alcançaram **recall 1.00** (zero FN) com boa precisão; LogReg maximiza **precisão** (zero FP). Deep Learning ficou abaixo, com **overfitting**.

#### 6.1.2 ARTs — Sprint II (antes do corte) vs **Sprint atual (≥2021)**

<div align="center">
<p><b>Tabela 07</b> - ARTs (Sprint II, antes do corte)</p>

| Modelo              | Precision |    Recall |        F1 |  Accuracy |   AUC‑ROC |
| ------------------- | --------: | --------: | --------: | --------: | --------: |
| Regressão Logística |     0,712 |     0,649 |     0,679 |     0,693 |     0,790 |
| MLP (Rede Neural)   | **0,719** | **0,693** | **0,706** | **0,711** | **0,795** |

<sup><b>Fonte:</b> Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

> Indício de **underfitting** geral; separação limitada (<0,80 de ROC).

<br>

<div align="center">
<p><b>Tabela 08</b> - ARTs (Sprint atual, teste ≥2021)</p>

| Modelo           | **ROC AUC** | **AP (AUC‑PR)** |    **Acc** |     **F1** | **Precision** | **Recall** |    **Thr** |
| ---------------- | ----------: | --------------: | ---------: | ---------: | ------------: | ---------: | ---------: |
| LogReg (esparsa) |  **0,8207** |          0,0749 |     0,9997 |     0,1567 |        0,1673 |     0,1473 |     0,0202 |
| **Keras MLP**    |      0,8091 |      **0,1872** | **0,9998** | **0,2933** |    **0,6289** | **0,1912** | **0,0135** |

<sup><b>Fonte:</b> Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

**Matrizes de confusão (aprox.) — teste ≥2021**

- **LogReg**: TN=1.554.026 | FP=234 | FN=272 | TP=47 → precision≈0,167 | recall≈0,147
- **MLP**: TN=1.554.224 | **FP=36** | FN=258 | **TP=61** → precision≈**0,629** | recall≈0,191

**Interpretação**: 
Com **prevalência \~0,0205%**, **AP** é a métrica mais informativa de ranking. A **MLP** entrega **melhor AUC‑PR** e **muito menos FP** para leve ganho de recall — **97** alertas → **61** verdadeiros (alto *lift* vs base‑rate). A **ROC AUC** permaneceu \~0,81–0,82 (separação global boa, mas limitada pelo ruído do rótulo proxy).

#### 6.1.3 Visualizações das Métricas

Para cada modelo principal (ARTs e Processos), consolidamos:

1. **Curva ROC** (com AUC e ponto no limiar escolhido).
2. **Curva Precisão–Recall** (com AP e ponto de operação).
3. **Matriz de Confusão** (valores absolutos e taxas).
4. **Curvas de Aprendizado**:

   * *Clássicos*: `learning_curve` (10–30–50–70–100% do treino).
   * *Keras*: histórico `loss`/`metric` **train vs val** por época, com **EarlyStopping**.
5. **Curva Métrica vs Threshold** (Precision/Recall/F1) — para afinar o ponto de operação por metas de negócio (ex.: precision ≥ 70%).

#### 6.1.4 Análise de Erros (ARTs, teste ≥2021)

**Tipos de erro críticos**

- **FN (fraude perdida)**: \~258 casos na MLP; textos curtos, padrões comuns, rótulo ruidoso (cancelamentos administrativos não‑fraude) e classes raríssimas.
- **FP (alarme falso)**: **36 na MLP** (vs 234 na LogReg); proximidade semântica no texto e combinações categóricas pouco frequentes.

**Estratificações sugeridas**

- Por `UF_OBRA`, `CIDADE_OBRA`, `TIPO_ART`, `OBRA_SERV`, faixas de `VL_PAGO`, comprimento de texto e **janelas temporais**.
- Estudo de 3–6 casos **(IDs anonimizados)** com score, rótulo e *features* dominantes (para *hard‑negative mining* e criação de novas features).

**Ações**

- **Features** adicionais (histórico por profissional/empresa, contagens por segmento/UF, interações texto×categoria, janelas de tempo).
- **Custo assimétrico / Focal Loss** (já testada) e/ou **class weights**.
- **Pós‑processamento por regras** (ex.: elevar limiar em segmentos com alto custo de FP).
- **Calibração** (Platt/Isotônica) em *holdout* com distribuição real.

#### 6.1.5 Curvas de Aprendizado & Diagnóstico

- **Processos** (Sprint passada):

  * *LogReg*: treino/val próximos e altos → **boa generalização**.
  * *Decision Tree*: treino \~100% e validação \~0,95 → pequeno *gap*; **risco de overfitting** sem poda.
  * *DL*: *gap* crescente (overfitting).

- **ARTs (Sprint atual)**:

  * *MLP Keras*: `val_loss` estabiliza \~época 15; **EarlyStopping** interrompe na melhor região; **sem overfitting severo**; ganho consistente em **AUC‑PR**.
  * *LogReg*: curvas baixas e próximas (sinal fraco → **underfitting** estrutural do espaço de atributos sem SVD).

### 6.2 Conclusões e Próximos Passos

- **Recomendação atual (ARTs, 2021+)**: usar **MLP Keras** com **limiar afinado** à meta de precision/recall; manter **LogReg** como baseline explicável.
- **Produção**: validação temporal contínua, **calibração** de probabilidades e **re‑treinos** periódicos; monitoramento de **AUC‑PR** e **precision\@k**.
- **Roadmap**: engenharia de **novas features**, *hard‑negative mining*, ajuste de custo assimétrico e enriquecimento de texto (ex.: normalização, n‑grams/char‑grams, sinônimos técnicos).

## 6.3 Conclusão Final do Relatório

&emsp;&emsp;O estudo comparativo dos modelos de detecção de fraudes evidencia uma tendência clara: modelos clássicos (Decision Tree e Logistic Regression) oferecem maior equilíbrio entre desempenho, interpretabilidade e eficiência computacional no contexto atual, superando abordagens mais complexas como redes neurais. Entretanto, a principal limitação encontrada não está nos algoritmos, mas sim na qualidade e representatividade dos dados disponíveis nas ARTs, que sofrem de underfitting e não capturam padrões suficientemente ricos para separar fraudes de forma confiável.

&emsp;&emsp;Na sprint atual, ao restringirmos o período (ANO_REG ≥ 2021) e reestruturarmos o pipeline (TF‑IDF→SVD para texto, OHE→SVD para categorias, regularização, EarlyStopping e undersampling apenas no treino), a MLP Keras passou a superar a LogReg na base de ARTs em métricas críticas de classe rara: AUC‑PR (AP) 0,187 vs 0,075, com precisão ≈ 0,63 e recall ≈ 0,19 no ponto de F1, além de redução acentuada de falsos‑positivos (36 vs 234), mantendo ROC AUC ~0,81–0,82. Operacionalmente, revisar ≈97 alertas resulta em ≈61 verdadeiros, um lift elevado frente ao base‑rate (~0,0205%).

&emsp;&emsp;Dessa forma, embora os modelos baseados em Processos tenham apresentado desempenho mais elevado no passado, o caminho estratégico ideal é investir na engenharia de atributos e no enriquecimento da base de ARTs, de modo que a análise de fraude seja possível antes da abertura de processos. No curto prazo, recomenda‑se adotar a MLP Keras com limiar calibrado às metas de precision/recall (e calibração de probabilidades), sob validação temporal contínua.

&emsp;&emsp;Em resumo, para o cenário atual, a simplicidade bem aplicada supera a complexidade mal calibrada, mas o avanço real virá da melhoria contínua dos dados de entrada — e a sprint atual demonstra que melhorias de pipeline e recorte temporal já são suficientes para elevar substancialmente o desempenho na base de ARTs.

<br>

# 5.0 Referências

INVESTOPEDIA. PEST Analysis: Its Applications and Uses in Business. Disponível em: https://www.investopedia.com/terms/p/pest-analysis.asp, Acesso em: 9 set. 2025.


