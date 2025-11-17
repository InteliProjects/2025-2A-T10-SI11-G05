# Modelo preditivo em aplicação de negócio utilizando Deep Learning

## T-Friendz

### Integrantes do grupo:
- [Davi Motta](https://www.linkedin.com/in/davi-motta/)
- [Enzo Boccia](https://www.linkedin.com/in/enzoboccia/)
- [Keylla Oliveira](https://www.linkedin.com/in/keylla-oliveira1206/)
- [Lucas Barbosa](https://www.linkedin.com/in/lucasdasilvabarbosa/)
- [Luiza Santana](https://www.linkedin.com/in/luizarsantana/)
- [Otto Lima](https://www.linkedin.com/in/otto-bernardo-coutinho-lima/)

# Sumário
- [1. Introdução](#1-introdução)
- [2. Personas e Anti-Personas](#2-personas-e-anti-personas)
  - [2.1 Introdução](#21-introdução)
  - [2.2 Personas](#22-personas)
    - [2.2.1 Fiscal Sr.](#221-fiscal-sr)
    - [Persona 2: Gestora de Inovação e Estratégia](#persona-2-gestora-de-inovação-e-estratégia)
    - [Persona 3: Analista de Dados](#persona-3-analista-de-dados)
  - [2.3 Antipersonas](#23-antipersonas)
    - [2.3.1 A aposentada que empresta o nome](#231-a-aposentada-que-empresta-o-nome)
    - [2.3.2 A especialista fora de área](#232-a-especialista-fora-de-área)
    - [2.3.3 O gerador de ruído](#233-o-gerador-de-ruído)
    - [2.3.4 Matriz: Antipersona × Fragilidade × Categoria CREA × Solução](#234-matriz-antipersona--fragilidade--categoria-crea--solução)
    - [2.3.5 Matriz: Antipersonas – Fragilidades e Ações Corretivas](#235-matriz-antipersonas--fragilidades-e-ações-corretivas)
- [3. Análise e Preparação de Dados](#3-análise-e-preparação-de-dados)
  - [3.1 Artefato de Análise e Preparação de Dados (EDA + Pré-processamento)](#31-artefato-de-análise-e-preparação-de-dados-eda--pré-processamento)
  - [3.2 LLMs (Large Language Models)](#32-llms-large-language-models)
  - [3.3 OCR com Tesseract](#33-ocr-com-tesseract)
  - [3.4 Regex (expressões regulares)](#34-regex-expressões-regulares)
  - [3.5 Google Cloud (GCP)](#35-google-cloud-gcp)
  - [3.6 BigQuery](#36-bigquery)
  - [3.7 Vertex AI / Gemini](#37-vertex-ai--gemini)
  - [3.8 Problemas observados na extração e na análise](#38-problemas-observados-na-extração-e-na-análise)
- [4. Canvas de Proposta de Valor e Matriz de Risco](#4-canvas-de-proposta-de-valor-e-matriz-de-risco)
  - [4.1 Matriz de Riscos](#41-matriz-de-riscos)
    - [4.1.1 Sprint 1](#411-sprint-1)
    - [4.1.2 Ameaças](#412-ameaças)
    - [4.1.3 Oportunidades](#413-oportunidades)
    - [4.1.4 Conclusão](#414-conclusão)
  - [4.2 Canvas da Proposta de Valor](#42-canvas-da-proposta-de-valor)
    - [4.2.1 Customer Side](#421-customer-side)
      - [4.2.1.1 Pains – Problemas Identificados](#4211-pains--problemas-identificados)
      - [4.2.1.2 Tasks – Atividades Atuais](#4212-tasks--atividades-atuais)
      - [4.2.1.3 Gains – Resultados Esperados pelo Cliente](#4213-gains--resultados-esperados-pelo-cliente)
    - [4.2.2 Product Side](#422-product-side)
      - [4.2.2.1 Pain Relievers – Soluções para os Problemas](#4221-pain-relievers--soluções-para-os-problemas)
      - [4.2.2.2 Gain Creators – Geração de Valor](#4222-gain-creators--geração-de-valor)
      - [4.2.2.3 Products & Services – Oferta da Solução](#4223-products--services--oferta-da-solução)
    - [4.2.3 Conexão entre Customer Side e Product Side](#423-conexão-entre-customer-side-e-product-side)
- [5. Modelo de Rede Neural](#5-modelo-de-rede-neural)
  - [5.1 Contexto e Objetivo](#51-contexto-e-objetivo)
  - [5.2 Reextração/OCR — Nova Regra de Negócio](#52-reextraçãoocr--nova-regra-de-negócio)
  - [5.3 Construção do rótulo fraude (0/1)](#53-construção-do-rótulo-fraude-01)
  - [5.4 Tabelas finais e a interseção](#54-tabelas-finais-e-a-interseção)
  - [5.5 Bases de modelagem e antivazamento](#55-bases-de-modelagem-e-antivazamento)
  - [5.6 Modelos, Hiperparâmetros e Justificativas](#56-modelos-hiperparâmetros-e-justificativas)
    - [5.6.1 Regressão Logística (baseline)](#561-regressão-logística-baseline)
    - [5.6.2 Rede Neural MLP (Perceptron Multicamadas)](#562-rede-neural-mlp-perceptron-multicamadas)
  - [5.7 Resultados & Interpretação](#57-resultados--interpretação)
  - [5.8 Arquitetura do Projeto](#58-arquitetura-do-projeto)
  - [5.9 O que deu certo, o que deu errado, melhorias e próximos passos](#59-o-que-deu-certo-o-que-deu-errado-melhorias-e-próximos-passos)
  - [5.10 Rede Neural Artificial](#510-rede-neural-artificial)
  - [5.11 Conclusão](#511-conclusão)
- [6. User Stories](#6-user-stories)
  - [6.1 Visualização Detalhada de ART na Tabela](#61-visualização-detalhada-de-art-na-tabela)
  - [6.2 Pesquisa Direta por Código de ART](#62-pesquisa-direta-por-código-de-art)
  - [6.3 Análise Temporal via Gráfico de Progressão](#63-análise-temporal-via-gráfico-de-progressão)
  - [6.4 Visualização das ARTs com maior probabilidade de Fraude](#64-visualização-das-arts-com-maior-probabilidade-de-fraude)
  - [6.5 Upload de novas ARTs](#65-upload-de-novas-arts)
- [7. Wireframe](#7-wireframe)
  - [7.1 Introdução](#71-introdução)
  - [7.2 Login](#72-login)
  - [7.3 Home do Dashboard](#73-home-do-dashboard)
- [8. Business Model Canvas (BMC)](#8-business-model-canvas-bmc)
  - [8.1 Introdução BMC](#81-introducao-bmc)
  - [8.2 O Business Model Canvas](#82-o-business-model-canvas)
    - [8.2.1 Blocos do BMC](#821-blocos-do-bmc)
  - [8.3 Conclusão](#83-conclusao)
- [9. Análise PESTEL](#9-analise-pestel)
  - [9.1 P - Politics](#91-p---politics)
  - [9.2 E - Economics](#92-e---economics)
  - [9.3 S - Social](#93-s---social)
  - [9.4 T - Technology](#94-t---technology)
  - [9.5 E - Environment](#95-e---environment)
  - [9.6 L - Legal](#96-l---legal)
  - [9.7 Tabela](#97-tabela)
- [10. Documentação do Front-end](#10-documentacao-do-front-end)
  - [10.1 Estrutura da Plataforma](#101-estrutura-da-plataforma)
  - [10.2 Fluxo de Navegação](#102-fluxo-de-navegacao)
    - [10.2.1 Página Inicial (Login e Cadastro)](#1021-pagina-inicial-login-e-cadastro)
    - [10.2.2 Dashboard](#1022-dashboard)
  - [10.3 Funcionalidades Principais](#103-funcionalidades-principais)
    - [10.3.1 Aba Home — Indicadores e Métricas](#1031-aba-home--indicadores-e-metricas)
    - [10.3.2 Aba Consultar ART — Upload e Análise](#1032-aba-consultar-art--upload-e-analise)
    - [10.3.3 Aba Consultar ART — Escolha do modelo](#1033-aba-consultar-art--escolha-do-modelo)
  - [10.4 Perspectivas de Evolução](#104-perspectivas-de-evolucao)
  - [10.5 Conclusão](#105-conclusao)
- [11. Relatório de Avaliação de Modelos](#11-relatório-de-avaliação-de-modelos)
  - [Seção 1 — Avaliação de Métricas e Análise de Erros](#seção--1-avaliação-de-métricas-e-análise-de-erros)
  - [Seção 2 — Curvas de Aprendizado](#seção--2-curvas-de-aprendizado)
  - [Seção 3 — Discussão sobre Generalização](#seção-3-discussão-sobre-generalização)
  - [Seção 4 — Novos Modelos Com Base Única](#seção--4-novos-modelos-com-base-única)
  - [Seção 5 — Avaliação das Métricas e Matriz de Confusão](#seção--5-avaliação-das-métricas-e-atriz-de-confusão)
  - [Seção 6 — Comparação Final dos Modelos](#seção--6-comparação-final-dos-modelos)
  - [11.7 Conclusão Final do Relatório](#117-conclusão-final-do-relatório)
- [12. Relatório de Otimização do Modelo](#12-relatório-de-otimização-do-modelo)
  - [12.1. Estratégias de Otimização de Hiperparâmetros](#121-estratégias-de-otimização-de-hiperparâmetros)
    - [12.1.1. Conceito de Hiperparâmetros](#1211-conceito-de-hiperparâmetros)
    - [12.1.2. Métodos de Busca](#1212-métodos-de-busca)
  - [12.2. Hiperparâmetros Testados](#122-hiperparâmetros-testados)
  - [12.3. Análise de Impacto dos Hiperparâmetros](#123-análise-de-impacto-dos-hiperparâmetros)
    - [12.3.1. Random Search](#1231-random-search)
    - [12.3.2. Bayesian Optimization](#1232-bayesian-optimization)
    - [12.3.3. Comparação](#1233-comparação)
  - [12.4. Modelo Final Otimizado](#124-modelo-final-otimizado)
    - [12.4.1. Resultados Gráficos do Baseline](#1241-resultados-gráficos-do-baseline)
  - [12.5. Explicação dos Hiperparâmetros Finais](#125-explicação-dos-hiperparâmetros-finais)
  - [12.6. Conclusão](#126-conclusão)
- [13. Design System](#13-design-system)
  - [13.1. Introdução](#131-introdução)
  - [13.2. Identidade Visual](#132-identidade-visual)
  - [13.3. Componentes Principais](#133-componentes-principais)
  - [13.4. Layout e Grid](#134-layout-e-grid)
  - [13.5. Aplicação Prática](#135-aplicação-prática)
  - [13.6. Conclusão](#136-conclusão)
- [14. Heurísticas de Nielsen](#14-heurísticas-de-nielsen)
  - [14.1. Introdução](#141-introdução)
  - [14.2. Avaliação das Heurísticas](#142-avaliação-das-heurísticas)
    - [14.2.1. Visibilidade do Status do Sistema](#1421-visibilidade-do-status-do-sistema)
    - [14.2.2. Consistência e Padrões](#1422-consistência-e-padrões)
    - [14.2.3. Prevenção de Erros](#1423-prevenção-de-erros)
  - [14.3. Conclusão](#143-conclusão)
- [15. Explicabilidade](#15-explicabilidade)
  - [15.1. Introdução](#151-introdução)
  - [15.2. Técnicas Utilizadas](#152-técnicas-utilizadas)
  - [15.3. Aplicação no Projeto CREA-SP](#153-aplicação-no-projeto-crea-sp)
  - [15.4. Conclusão](#154-conclusão)
- [16. Análise Financeira](#16-análise-financeira)
  - [16.1. Contexto e Objetivo da Análise](#161-contexto-e-objetivo-da-análise)
  - [16.2. Levantamento de Custos](#162-levantamento-de-custos)
    - [16.2.1. Custos de implementação técnica](#1621-custos-de-implementação-técnica)
    - [16.2.2. Custos operacionais (suporte e manutenção)](#1622-custos-operacionais-suporte-e-manutenção)
    - [16.2.3. Custo de oportunidade](#1623-custo-de-oportunidade)
  - [16.3. Estimativa de Impacto Positivo em Métricas de Negócio](#163-estimativa-de-impacto-positivo-em-métricas-de-negócio)
    - [16.3.1. Maior eficiência e cobertura](#1631-maior-eficiência-e-cobertura)
    - [16.3.2. Economia de tempo e recursos humanos](#1632-economia-de-tempo-e-recursos-human)
  
  - [18. Referências](#18-referências)


# 1. Introdução

&emsp;&emsp;Nosso projeto busca criar uma solução que usa inteligência artificial e *deep learning* para ajudar o CREA-SP a identificar de forma automática possíveis fraudes, irregularidades ou comportamentos estranhos na emissão das Anotações de Responsabilidade Técnica (ARTs).  
A ideia é desenvolver uma ferramenta preditiva que facilite o trabalho do conselho, tornando a análise mais rápida e precisa.

&emsp;&emsp;Na Sprint 1, nosso foco foi entender o problema e organizar as bases do projeto para as próximas fases. Produzimos três entregas principais:

#### Personas e Anti-Personas
- Criamos perfis que representam os usuários típicos da ferramenta e também os perfis de risco, como possíveis fraudadores. Isso foi feito com base em dados iniciais e algumas hipóteses, para guiar as escolhas de design, segurança e usabilidade do sistema.

#### Análise e Preparação de Dados
- Fizemos uma análise inicial das bases de dados fornecidas, limpando inconsistências, padronizando informações e deixando tudo pronto para a etapa de modelagem preditiva.

#### Canvas de Proposta de Valor e Matriz de Risco
- Estruturamos a proposta de valor do projeto, ou seja, como ele vai agregar valor ao CREA-SP.  
- Também mapeamos os principais riscos envolvidos e pensamos em estratégias para evitá-los ou minimizá-los.

Essas entregas ajudaram a alinhar o time, unindo as visões das áreas de negócios, tecnologia e design.  
Agora, temos uma base sólida para avançar com clareza sobre o problema, quem vamos atender e os desafios técnicos que podem surgir.


# 2. Personas e Anti-Personas

## 2.1 Introdução
&emsp;&emsp;Personas são representações do cliente ideal de um projeto, criadas a partir de dados e pesquisas reais sobre seus comportamentos, necessidades, objetivos e frustrações. Funcionam como um arquétipo do público-alvo, conferindo um rosto e uma história aos dados demográficos, o que permite que as equipes de desenvolvimento, marketing e design tomem decisões mais empáticas e centradas no usuário. Em contrapartida, as antipersonas representam o perfil de usuário que o projeto não deve focar, ou seja, aquele para quem o produto ou serviço não se destina ou cujo comportamento pode ser prejudicial ao negócio. O impacto do uso combinado dessas ferramentas é profundo: elas proporcionam um foco claro, alinham a visão de toda a equipe e otimizam a alocação de recursos. Ao definir para quem o projeto se destina (persona) e para quem não se destina (antipersona), as empresas conseguem desenvolver soluções mais assertivas, personalizar a comunicação de forma eficaz e evitar desperdícios de tempo e investimento com públicos que não trarão retorno, resultando em um produto final mais coeso e com maiores chances de sucesso no mercado.

## 2.2 Personas

### 2.2.1 Fiscal Sr.

<div align="center">
  <p><b>Figura 01 - Persona 1</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1755266829/persona_1_ras0k8.png" alt="Persona 1">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

#### Persona 1: Fiscal de ARTs

Nome: Evaristo Auditore </br>
Função: Fiscal Sênior

Informações Demográficas:
- Idade: 54 anos
- Profissão: Engenheiro Civil.
- Localização: Mooca, São Paulo - SP.
- Perfil Socioeconômico: Classe média.
- Formação: Engenharia Civil pelo Mackenzie.
- Remuneração: R$11.300,00

#### Background:
Carlos é um "prata da casa", com 25 anos de carreira no CREA-SP. Começou como fiscal de campo, viajando pelo estado, e hoje atua como analista sênior, analisando processos mais complexos. É casado, tem dois filhos cursando a universidade e vê a proximidade da aposentadoria com um misto de alívio e preocupação. Nos fins de semana, seu hobby é a pescaria em um rancho de um amigo no interior, que ele descreve como sua "válvula de escape" para o estresse do trabalho.

#### Dores, Necessidades e Desejos:

- Dor: Sente-se frustrado e sobrecarregado com o processo manual e subjetivo de seleção de ARTs. Acredita que sua experiência é valiosa, mas o volume de trabalho o impede de aplicá-la com a devida atenção.

- Necessidade: Precisa de uma ferramenta que o ajude a "separar o joio do trigo", indicando quais ARTs têm maior probabilidade de irregularidade para que possa focar seus esforços de investigação.

- Desejo: Gostaria de ter dados concretos para justificar suas decisões. Quer substituir o "eu acho que tem algo errado aqui" por "o sistema indicou um risco de 85% com base nestes fatores".

#### Cenários de Interação:

- Onde: Em sua mesa de trabalho, no computador do CREA-SP.

- Quando: Principalmente no início do dia, para planejar as fiscalizações da semana, e de forma pontual, sempre que recebe uma denúncia ou se depara com uma ART que lhe parece suspeita e quer uma "segunda opinião" do sistema.

#### Interesses e Hábitos Relacionados ao Produto:

- Usa diariamente os sistemas internos do CREA-SP, apesar de considerá-los antiquados e pouco intuitivos.

- É usuário proficiente do Pacote Office (Word, Excel).

- Fora do trabalho, usa aplicativos bancários, WhatsApp e Waze, mas não tem interesse em redes sociais ou nas últimas novidades tecnológicas.

#### Nível de Letramento Digital:

<b>Intermediário.</b> É capaz de operar os sistemas necessários para seu trabalho, mas não busca ativamente novas tecnologias. É pragmático e um pouco cético: a ferramenta precisa ser simples, direta e provar seu valor para que ele a adote em sua rotina.

#### Citações Diretas:

"Todo dia é a mesma coisa: uma montanha de papel e a gente tentando achar uma agulha no palheiro. A gente acaba indo pelo cheiro, pela experiência." </br>
"Se esse sistema me disser o porquê de uma ART ser suspeita, já me ajuda a montar meu relatório. Não adianta só dar um número." </br>
"Eu não quero um robô que faça meu trabalho. Eu quero uma ferramenta que me ajude a fazer meu trabalho melhor."

---

### Persona 2: Gestora de Inovação e Estratégia

<div align="center">
  <p><b>Figura 02 - Persona 2</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1755265981/persona_2_hgnpfe.png" alt="Persona 2">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

Nome: Beatriz Lima </br>
Função: Gerente de Inovação e Estratégia

#### Informações Demográficas:

- Idade: 46 anos
- Profissão: Administradora com MBA em Gestão Estratégica de Negócios.
- Localização: Itaim Bibi, São Paulo - SP.
- Perfil Socioeconômico: Classe alta.
- Formação: Administração pela FGV, com MBA pela mesma instituição.
- Remuneração: R$18.400,00

#### Background:
Beatriz construiu uma carreira sólida em consultorias de gestão, liderando projetos de transformação digital em grandes empresas. Foi contratada pelo CREA-SP com o desafio de modernizar a autarquia. É extremamente focada na carreira, não tem filhos e usa seu tempo livre para praticar corrida no Parque Ibirapuera, ler sobre tendências de mercado e fazer networking em eventos de tecnologia e inovação.

#### Dores, Necessidades e Desejos (em ordem de importância):

- **Dor:** Incomoda-se com a cultura reativa da fiscalização, que ela vê como um grande gargalo de eficiência e um risco para a reputação do Conselho.

- **Necessidade:** Precisa urgentemente de um protótipo funcional para provar à diretoria que o investimento em IA não é um "gasto exótico", mas sim um caminho viável para otimizar processos e gerar resultados mensuráveis.

- **Desejo:** Almeja transformar o CREA-SP em um benchmark de inovação no setor público, e este projeto é a pedra fundamental de sua estratégia.

#### Cenários de Interação:

- Onde: Em reuniões de acompanhamento de projeto (virtuais ou presenciais), em seu notebook ou tablet.

- Quando: Quinzenalmente para revisar o status do projeto, e ao final, para avaliar a entrega do protótipo e preparar a apresentação dos resultados para a alta gestão.

#### Interesses e Habits Relacionados ao Produto:

Não será uma usuária direta da ferramenta no dia a dia.

Seu interesse está nos dados gerados sobre a eficácia do modelo, nos KPIs (indicadores-chave de desempenho) e no potencial de escalabilidade da solução.

Utiliza intensamente LinkedIn, plataformas de BI como Power BI, e ferramentas de gestão de projetos como Jira ou Trello.

#### Nível de Letramento Digital:

Avançado. Embora não escreva código, ela compreende profundamente os conceitos de Inteligência Artificial, Machine Learning e Big Data do ponto de vista estratégico e de negócios. Sabe o que perguntar e como avaliar o potencial de uma solução tecnológica.

#### Citações Diretas:

"Precisamos parar de apagar incêndios e começar a usar dados para prever onde eles vão começar." </br>
"O sucesso deste protótipo é crucial. Ele vai abrir as portas para uma transformação muito maior aqui dentro." </br>
"Não me mostre apenas o score de fraude. Me mostre o quanto a nossa assertividade aumentou e o quanto de tempo economizamos. É isso que a diretoria quer ver."

---

### Persona 3: Analista de Dados

<div align="center">
  <p><b>Figura 03 - Persona 3</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1755265981/persona_3_tzazzn.png" alt="Persona 3">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

Nome: Sofia Rocha </br>
Função: Analista de Sistemas Sênior (Especialista em Dados)

#### Informações Demográficas:

- Idade: 31 anos
- Profissão: Cientista da Computação.
- Localização: Pinheiros, São Paulo - SP.
- Perfil Socioeconômico: Classe média-alta.
- Formação: Ciência da Computação pela USP.
- Remuneração: R$9.700,00

#### Background:
Sofia trabalhou por 5 anos em uma fintech, onde se acostumou com um ambiente de desenvolvimento ágil e com as melhores práticas de engenharia de software. Ingressou no CREA-SP buscando maior estabilidade e o desafio de lidar com um volume massivo de dados governamentais. Nas horas vagas, é gamer, participa de hackathons e contribui para projetos open-source no GitHub.

#### Dores, Necessidades e Desejos (em ordem de importância):

- **Dor:** Sua maior dor de cabeça técnica é o fato de as informações mais valiosas sobre fraudes estarem "presas" em milhares de arquivos PDF, exigindo um trabalho complexo de OCR e NLP.

- **Necessidade:** Precisa que o protótipo seja entregue com um código-fonte limpo, organizado e, acima de tudo, bem documentado. Sem isso, a manutenção ou evolução futura do projeto pela equipe interna será impossível.

- **Desejo:** Quer garantir que todo o processo, desde a extração até a modelagem, siga as melhores práticas de segurança da informação e esteja em conformidade com a LGPD (Lei Geral de Proteção de Dados).

#### Cenários de Interação:

- Onde: Em seu ambiente de trabalho, interagindo com bancos de dados, servidores e repositórios de código.

- Quando: Intensamente no início do projeto (para fornecer acesso e explicar a estrutura dos dados), pontualmente durante para tirar dúvidas técnicas, e de forma crítica no final, para revisar a entrega técnica do protótipo.

#### Interesses e Hábitos Relacionados ao Produto:

Não se importa com a aparência da interface, mas sim com a arquitetura do backend, a performance do modelo e a qualidade da API (se houver).

Utiliza diariamente ferramentas como DBeaver, VS Code, Docker, Git e terminais de linha de comando.

Acompanha ativamente blogs de tecnologia, como o Medium e o Hacker News, e fóruns como o Stack Overflow.

#### Nível de Letramento Digital:

**Especialista.** Possui conhecimento profundo e prático em bancos de dados (SQL e NoSQL), linguagens de programação (Python, Java), cloud computing e segurança da informação. É a referência técnica para a viabilidade do projeto.

#### Citações Diretas:

"A frase que eu mais ouço é: 'os dados estão todos aí'. O problema é que 'aí' significa um emaranhado de sistemas legados e PDFs. Meu trabalho é transformar isso em algo utilizável." </br>
"Lixo entra, lixo sai. Se a etapa de tratamento e rotulagem dos dados for malfeita, o melhor modelo de deep learning do mundo não vai fazer milagre."

---

## 2.3 Antipersonas 

### 2.3.1. Antipersona 1: A aposentada que empresta o nome

<div align="center">
  <p><b>Figura 04</b> - Márcia Laranjeiras Torres (Antipersona 1)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1755389286/Captura_de_tela_2025-08-16_203817_dtuka6.png" alt="Antipersona 1">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

&emsp;&emsp;Márcia é engenheira civil aposentada que, em busca de complementar sua renda, cede suas credenciais do CREA-SP a terceiros para emissão de ARTs. Não participa da execução das obras, tampouco verifica o conteúdo técnico dos documentos que assina digitalmente.  

Seu comportamento configura apropriação de atividade técnica, enquadrando-se nas irregularidades das Categorias **1** e **4** do CREA-SP.  

---

### 2.3.2. Antipersona 2: A especialista fora de área

<div align="center">
  <p><b>Figura 05</b> - Patrícia Camaleão Souza (Antipersona 2)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1755389295/Captura_de_tela_2025-08-16_203831_sm5n5r.png" alt="Antipersona 2">
  <sup>Fonte: Material produzido pelo Grupo T-Friends(2025)</sup>
</div>

<br>

&emsp;&emsp;Patrícia é engenheira de produção que aceita demandas de áreas fora de sua atribuição técnica, especialmente em construção civil, emitindo ARTs para agradar clientes e aumentar sua renda. Para contornar detecções, utiliza descrições genéricas e dados superficiais que mascaram a incompatibilidade. 

Enquadra-se nas Categorias **1** e **2**, explorando a ausência de validação cruzada entre o tipo de obra e a especialidade registrada do profissional.

---

### 2.3.3. Antipersona 3: O gerador de ruído

<div align="center">
  <p><b>Figura 06</b> - Carlos Distratto Prado Antipersona 3</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1755389294/Captura_de_tela_2025-08-16_203914_hfgavl.png" alt="Antipersona 3">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

&emsp;&emsp;Carlos é engenheiro elétrico autônomo que não tem intenção de cometer fraude, mas cujos hábitos descuidados criam inconsistências e alarmes falsos. Acessa o sistema de múltiplos dispositivos, reaproveita arquivos antigos sem atenção a detalhes e, por distração, insere datas incorretas ou esquece de dar baixa em ARTs concluídas.  

Enquadra-se nas Categorias **3** e **4**, explorando involuntariamente a falta de validação automática de dados e a ausência de mecanismos preventivos para evitar falsos positivos.

---

### 2.3.4 Matriz: Antipersona × Fragilidade × Categoria CREA × Solução

&emsp;&emsp;A tabela a seguir sintetiza de modo estratégico as principais fragilidades exploradas ou causadas por cada antipersona, relacionando-as às categorias de irregularidades previstas pelo CREA-SP. Além disso, conecta cada comportamento de risco a possiveis melhorias de UX — as quais não necessariamenete serão implementadas nesse projeto mas servem de base para futuras atualizações — no fluxo do sistema e a mecanismos de inteligência artificial/algoritmos, priorizando sinais que permitem a detecção precoce e a mitigação dos problemas identificados.

<div align="center">
<p><b>Tabela 01</b> -  Antipersona × Fragilidade × Categoria CREA × Solução</p>

| **Antipersona** | **Fragilidade  / Comportamento de Risco ** | **Categoria CREA** | **Melhoria UX** | **Melhoria IA/Algoritmo** |
|-----------------|---------------------------------|--------------------|---------------------------------------|----------------------------------------------------|
| Márcia Laranjeiras Torres | Falta de autenticação forte e validação de presença; credenciais cedidas a terceiros | Cat. 1: ART de Gaveta, Registro irregular (aposentada)<br>Cat. 4: Apropriação de Atividade Técnica | *Confirmação/Emissão*: check-in geolocalizado ou biometria no local da obra; QR Code para confirmação de presença; alerta visual quando padrão de emissão divergir | Detecção de anomalias de geolocalização, acessos simultâneos/IPs diferentes; score de risco baseado em incompatibilidade de local/horário |
| Patrícia Camaleão Souza | Falta de validação cruzada entre tipo de obra e especialidade registrada; uso de descrições genéricas para mascarar incompatibilidade | Cat. 2: Atividade fora das atribuições; Atividade deturpada<br>Cat. 1: Ausência de ART correta para escopo | *Preenchimento da Descrição/Escopo*: campo obrigatório para selecionar especialidade compatível; aviso automático de incompatibilidade técnica com justificativa obrigatória | Classificação automática de obra × especialidade; bloqueio ou alerta para divergências acima de um limite pré-estabelescido; detecção de descrições excessivamente genéricas |
| Carlos Distratto Prado | Uso descuidado que gera erros e falsos positivos; múltiplos logins; datas incorretas; ausência de baixa em ART | Cat. 4: ART Nula por erro de preenchimento<br>Cat. 3: Registro pós-serviço sem regularização | *Preenchimento e Baixa*: assistente com validação em tempo real; lembrete automático para baixa de ARTs vencidas; confirmação extra para alterações de data | IA para detecção de inconsistências de datas; alerta para login múltiplo em curto intervalo; prevenção de falsos positivos por reaproveitamento de anexos antigos |

<sup><b>Fonte:</b> Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

---

### 2.3.5 Matriz: Antipersonas – Fragilidades e Ações Corretivas

&emsp;&emsp;Já a tabela abaixo retoma de forma mais conceitual as fragilidades e comportamentos de risco das antipersonas da tabela anterior, e mostra quais os critérios objetivos para detecção, os sinais que o sistema deve monitorar, os pontos do fluxo de verificação e as mensagens corretivas sugeridas.
Assim, condensando os riscos práticos de fraude, uso indevido ou erros não intencionais, além de propor mecanismos de mitigação alinhados ao fluxo de preenchimento e emissão das ARTs para cada cenário. É importante, porém, destacar que apesar da exploração dos dados das ARTs e processos que o grupo teve acesso para a compreensão dos dados, os números utilizados abaixo para estabelescer os "Critérios e Limiar para Alerta" e "Sinais Prioritários de Monitoramento" são apenas hipóteses do que pode ser levado em consideração para cada caso.

<div align="center">
<p><b>Tabela 02</b> - Antipersonas x Fragilidades e Ações Corretivas</p>

| **Antipersona**                                                     | **Fragilidade (síntese) **                                                                                           | **Critérios e Limiar para Alerta **                                                                                                                                                            | **Sinais Prioritários de Monitoramento**                                                                                                                                                                    | **Ponto do Fluxo de Detecção**                                                                                                                                                     | **Ação Corretiva / Mensagem de Alerta**                                                                                     |
| ------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| Márcia Laranjeiras Torres | Uso de credenciais de terceiros; ART de gaveta; ausência de presença física.                                                       | • Distância > **50 km** entre engenheiro e obra.<br>• > **10 ARTs/mês** sem visita presencial.<br>• ARTs com > **80% similaridade** em descrição/anexos.                                              | 1. Acessos simultâneos de IPs/localizações distintas.<br>2. Obras em municípios diferentes no mesmo dia.<br>3. Picos atípicos de emissão (>3 ARTs/hora ou >5 ARTs/dia).<br>4. Similaridade ≥80% entre ARTs. | • **Login/Autenticação**: verificação geolocalização/IP.<br>• **Descrição/Anexos**: análise semântica de similaridade.<br>• **Confirmação/Emissão**: validação cruzada local/data. | "Confirme presença na obra por check-in com geolocalização ou biometria e anexe evidência fotográfica antes de prosseguir." |
| Patrícia Camaleão Souza    | Emissão de ARTs fora da especialidade; descrições genéricas e pouco técnicas.                                                      | • > **20%** das ARTs fora da especialidade.<br>• Descrições < **15 palavras** ou sem termos técnicos.<br>• > **5 ARTs/mês** com descrições idênticas.                                                 | 1. Divergência entre código da atividade e especialidade.<br>2. Uso excessivo de termos genéricos (>70% das ARTs).<br>3. Baixa diversidade de palavras-chave técnicas.                                      | • **Descrição**: análise de palavras-chave e compatibilidade técnica.<br>• **Confirmação/Emissão**: bloqueio se incompatibilidade não for justificada.                             | "Detalhe o escopo técnico com termos compatíveis à sua especialidade ou solicite coautoria de um profissional habilitado."  |
| Carlos Distratto Prado              | Experiente e ético, mas extremamente desorganizado: erros por descuido, reaproveitamento de documentos antigos, atrasos em baixas. | • > **3 ARTs/mês** com datas inconsistentes.<br>• Reaproveitamento de arquivos antigos > **20%** das ARTs.<br>• Alterações pós-emissão > **5 ARTs/mês**.<br>• ARTs abertas >90 dias sem encerramento. | 1. Anexos com data de criação muito anterior à ART.<br>2. Login de múltiplos dispositivos/IPs no mesmo dia.<br>3. Datas de execução incompatíveis (>20% das ARTs).<br>4. ARTs sem baixa dentro do prazo.    | • **Anexos**: checagem automática de metadados/datas.<br>• **Descrição**: validação coerência datas/escopo.<br>• **Fiscalização**: alerta para ARTs abertas há muito tempo.        | "Revise datas e substitua anexos antigos; confirme a conclusão ou atualização da ART antes de prosseguir."                  |


<sup><b>Fonte:</b> Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

---

&emsp;&emsp;A elaboração das antipersonas mostra a importância de identificar os usuários que podem comprometer a confiabilidade do sistema. Nesse sentido, a Márcia Laranjeira exemplifica práticas de fraude intencional, ao ceder suas credenciais sem envolvimento técnico direto; já a Patrícia Camaleão demonstra a extrapolação das atribuições profissionais, motivada por pressões econômicas e pela busca de ampliar sua atuação; enquanto Carlos Distratto representa os impactos de erros não intencionais, consequentes da desorganização e do uso inadequado do sistema.

&emsp;&emsp;As tabelas estruturadas também estruturam as fragilidades associadas a cada antipersona, associando-as às categorias normativas do CREA-SP. Além disso, o cruzamento com propostas de melhorias em UX e inteligência artificial oferece base para a formulação de estratégias de mitigação. A combinação desses elementos aponta para a necessidade de sistemas que conciliam rastreabilidade, usabilidade e mecanismos automatizados de detecção, prevenindo tanto irregularidades de natureza dolosa quanto falhas decorrentes de descuido.


# 3. Análise e Preparação de Dados

## 3.1 Artefato de Análise e Preparação de Dados (EDA + Pré-processamento)

&emsp;&emsp;Este artefato documenta, de forma objetiva, a etapa de Análise Exploratória de Dados (EDA) e o pré-processamento aplicados ao conjunto de ARTs e Processos (Autos de Infração) do projeto CREA. O objetivo é: (i) compreender a estrutura e a qualidade dos dados (estatísticas descritivas e visualizações); (ii) registrar problemas observados (dados não estruturados, formatos irregulares, valores ausentes, duplicidades); e (iii) descrever o pipeline de limpeza/normalização que produz um dataset pronto para modelagem (tabelas/views no BigQuery com deduplicação, normalização de chaves, datas/valores convertidos e categorias derivadas).

&emsp;&emsp;Em alto nível, os PDFs são convertidos em texto (nativo ou via OCR), estruturados (via LLMs com fallback em regex), versionados no Google Cloud Storage e consolidados no BigQuery. A análise se apoia em consultas SQL e gráficos (séries temporais, composição por status, ABC por cidade, cobertura ART×Processo e motivos textuais frequentes), direcionando ajustes futuros (taxonomias, segunda passada de extração nos casos “desconhecidos”, e dashboards). Todo o trabalho desta sprint foi conduzido por **uma única pessoa**, o que acelera a entrega, mas pode introduzir vieses; a próxima sprint prevê revisão e refinamento.

## 3.2 LLMs (Large Language Models)

&emsp;&emsp;Modelos de linguagem de grande porte (**LLMs**) são modelos de IA treinados em grandes corpora textuais que compreendem e geram linguagem natural, geralmente baseados em arquiteturas do tipo *transformer*. Em cenários com PDFs heterogêneos, eles agilizam a  estruturação do texto bruto em JSON (campos-alvo) com mais robustez que um conjunto grande de regras fixas. No projeto, usamos LLMs para extrair de forma consistente números de autos/ARTs, leis, valores e campos semânticos, com temperatura 0 e resposta em JSON — e *fallback* para regex quando necessário. ([IBM][1], [Stanford CRFM][2])

## 3.3 OCR com Tesseract

&emsp;&emsp;;OCR (Reconhecimento Óptico de Caracteres) converte imagens/PDFs scanneados em texto pesquisável. **Tesseract** é um motor OCR aberto, com suporte a dezenas de idiomas (incluindo PT-BR) e boa integração via API. No pipeline: PDFs nativos vão por `pdfminer.six`; PDFs imagem são rasterizados (`pdf2image`), pré-processados (binarização/denoising com OpenCV) e lidos pelo Tesseract (por+eng). Sem essa etapa, parte substantiva dos documentos permaneceria inacessível às consultas/LLMs. ([GitHub][3], [Tesseract OCR][4])

## 3.4 Regex (expressões regulares) 

&emsp;&emsp;Expressões regulares são padrões textuais para localizar/validar trechos (datas, CEPs, CPF, números de ART). Usamos regex como complemento/fallback: (i) validar campos que seguem formato estável; (ii) extrair informações em casos onde o LLM é desnecessário (custo) ou falhou; (iii) criar verificações rápidas de consistência. ([MDN Web Docs][5])

## 3.5 Google Cloud (GCP)

&emsp;&emsp;Google Cloud Platform é o ecossistema de nuvem do Google que reúne computação, armazenamento, dados e IA num mesmo perímetro de segurança e governança. Mantivemos notebooks (Vertex AI Workbench), arquivos (Cloud Storage), data warehouse (BigQuery) e IA (Vertex/Gemini) na mesma região (us-central1) para reduzir latência, simplificar IAM e concentrar custos — além de facilitar auditoria e reprocessamento. ([Google Cloud][6])

## 3.6 BigQuery 

&emsp;&emsp;O BigQuery é o data warehouse serverless do Google Cloud, otimizado para SQL em larga escala e integração nativa com GCS/BI. Ele centraliza as tabelas de ARTs (Parquet) e Processos (linhas extraídas), além de *views* canônicas (`vw_arts_norm`, `vw_processos_status`, `vw_art_processo`). Isso viabiliza EDA rápida (contagens, séries, ABC), materialização de datasets de modelagem e *dashboards* sem orquestrar infraestrutura. ([Google Cloud][7])

## 3.7 Vertex AI / Gemini

&emsp;&emsp;O Vertex AI é a plataforma unificada de ML do Google Cloud; nela consumimos modelos generativos (Gemini) e gerimos *endpoints* com faturamento/segurança do projeto. Usamos Gemini como fallback quando provedores GPT-compatíveis ficaram indisponíveis por créditos, preservando continuidade e governança (dados permanecem no perímetro GCP). ([Google Cloud][8])

## 3.8 Problemas observados na extração e na análise (sintetizado)

* **Dados não estruturados/irregulares**: múltiplos layouts de PDF, carimbos, e trechos escaneados (OCR obrigatório).
* **Chaves não normalizadas**: números de ART com pontuação/máscara → criamos `numero_art_norm` (apenas dígitos) para *join*.
* **Datas/valores heterogêneos**: `dd/MM/yyyy`, `yyyy-MM-dd`, `yyyyMMdd`; valores `1.234,56` → `SAFE.PARSE_DATE` com múltiplos formatos e `SAFE_CAST` após normalizar pontuação.
* **Valores ausentes**: `DT_BAIXA` nula (ART aberta), `tipo_nulidade` vazio (status **Desconhecido** no processo).
* **Cobertura ART×Processo baixa**: milhões de ARTs vs. \~centenas de processos; é crucial distinguir “todas as ARTs” de “ARTs com processo” nas métricas.
* **Custo/estabilidade**: limites de créditos em provedores LLM → fallback Gemini; *notebook kernel* sob memória → processamento em lotes e flush periódico para BQ.

---

&emsp;&emsp;Usamos LLMs porque os PDFs são irregulares e precisamos transformar texto livre em JSON robusto; quando o provedor GPT-compatível bateu no limite, Vertex/Gemini garantiu continuidade ao projeto. O BigQuery centralizou os dados e viabilizou as análises iniciais. A extração foi concluída; a análise está em andamento e seguirá na próxima sprint (normalização de atividades/status, cobertura e dashboards). Novamente, todo o trabalho foi conduzido por uma pessoa, portanto sujeito a vieses.

<br>

# 4. Canvas de Proposta de Valor e Matriz de Risco

## 4.1 Matriz de Riscos

&emsp;&emsp;O objetivo da Matriz de riscos é identificar, avaliar e classificar as principais ameaças e oportunidades do projeto. No contexto do projeto com o CREA-SP, ela permite que o grupo dê atenção aos fatores que podem comprometer o desenvolvimento do projeto, ao mesmo tempo em que destaca situações que fortalecem a aprendizagem e aumentam o impacto positivo da iniciativa.  

&emsp;&emsp;A matriz é estruturada em dois eixos: Probabilidade (ariando entre 10% e 90%) e Impacto (nível de consequência sobre o projeto e grupo, indo de Muito Baixo a Muito Alto). O cálculo de Probabilidade × Impacto (Risco Esperado – RE) ajuda o grupo a definir planos de ação para cada tópico.

### 4.1.1 Sprint 1

<div align="center">
  <p><b>Figura 07</b> - Matriz de Risco</p>
  <img src="https://res.cloudinary.com/ddyjqty9s/image/upload/v1755384473/image_2025-08-16_195131899_xxbco5.png" alt="Matriz de risco">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

---

### 4.1.2 Ameaças

#### 4.1.2.1 Falta de Conhecimento Técnico
- Descrição: A ausência de domínio completo sobre técnicas de *Deep Learning* e tratamento de dados, especialmente pela extração de informação a partir de documentos estruturados e não estruturados (como PDFs e textos livres), pode gerar atrasos e comprometer a eficiência da solução.  
- Plano de Ação: Realizar autoestudos, revisões com profesorres e fazer uso de constantes revisões.  
- Cálculo:  
  - Probabilidade: 70%  
  - Impacto: 4 (Alto)  
  - RE: 2.8  

#### 4.1.2.2 Inconsistências nos Dados
- Descrição: A heterogeneidade e o volume de informações, incluindo documentos não estruturados como citado anteriormente, podem prejudicar a confiabilidade do modelo, e gerar atrasos em tentativas de padronizações.  
- Plano de Ação: Implementar processos de limpeza, padronização e validação das bases de dados.  
- Cálculo:  
  - Probabilidade: 70%  
  - Impacto: 5 (Muito Alto)  
  - RE: 3.5  

#### 4.1.2.3 Problemas com Alinhamento Interno do Grupo
- Descrição: Conflitos de visão ou dificuldades de consenso podem comprometer o ritmo das entregas e a harmonia do grupo.  
- Plano de Ação: Seguir os combinados do grupo, e manter as reuniões de alinhamento diárias.
- Cálculo:  
  - Probabilidade: 50%  
  - Impacto: 4 (Alto)  
  - RE: 2.0  

#### 4.1.2.4 Grupo e Integrantes Sobrecarregados
- Descrição: Distribuição desigual de atividades pode sobrecarregar alguns membros, afetando a qualidade do trabalho e prazos de entrega.
- Plano de Ação: Balancear responsabilidades e acompanhar entregas ao longo das sprints, para entender disponibilidade de cada membro.  
- Cálculo:  
  - Probabilidade: 30%  
  - Impacto: 5 (Muito Alto)  
  - RE: 1.5  

#### 4.1.2.5 Necessidade de Reajustes e Retrabalho
- Descrição: Mudanças constantes de escopo ou falhas de definição, tanto por parte do cliente quanto do grupo, podem gerar retrabalho e perda de tempo.  
- Plano de Ação: Manter reuniões de atualizações diárias, para evitar desentendimentos, e realizar validações com o parceiro sempre que possível.  
- Cálculo:  
  - Probabilidade: 30%  
  - Impacto: 3 (Moderado)  
  - RE: 0.9  

#### 4.1.2.6 Dificuldade na Comunicação com o Parceiro
- Descrição: Falhas na interação com o CREA-SP podem atrasar a liberação de dados e gerar problemas com as entregas.  
- Plano de Ação: Se direcionar diretamente ao corpo docente do Inteli, para que estes facilitem a comunicação.  
- Cálculo:  
  - Probabilidade: 10%  
  - Impacto: 5 (Muito Alto)  
  - RE: 0.5  

---

### 4.1.3 Oportunidades

#### 4.1.3.1 Melhoria na Gestão do Grupo e Tarefas
- Descrição: O projeto melhora a experiência em organização de tarefas e análise de riscos, aumentando a maturidade do grupo.  
- Probabilidade: 90%  
- Impacto: 2 (Baixo)  
- Classificação: Médio  

#### 4.1.3.2 Melhoria em Conhecimento Técnico
- Descrição: A utilização de técnicas avançadas e novas para os membros do grupo consolidam o aprendizado prático e amplia a capacidade de atuação em projetos futuros.  
- Probabilidade: 50%  
- Impacto: 3 (Moderado)  
- Classificação: Médio  

#### 4.1.3.3 Colaboração entre Grupos
- Descrição: A cooperação com outros grupos gera troca de aprendizado, acelera e melhora a qualidade das entregas.  
- Probabilidade: 30%  
- Impacto: 4 (Alto)  
- Classificação: Alto  

### 4.1.4 Conclusão
&emsp;&emsp;Essa matriz apresenta de forma clara os principais riscos que exigem  monitoramento, como as inconsistências nos dados e a falta de conhecimento técnico, ao mesmo tempo em que mostra oportunidades estratégicas de aprendizado e colaboração. Assim, ela se consolida como um recurso de apoio para o grupo no gerenciamento do projeto junto ao CREA-SP.  

---

## 4.2 Canvas da Proposta de Valor

&emsp;&emsp;O Canvas da Proposta de Valor é um framework estratégico utilizado para alinhar as necessidades do cliente e a oferta de valor de um produto ou um serviço. Originado no contexto do Business Model Canvas, este modelo auxilia na estruturação visual e objetiva de dores, expectativas, soluções e ganhos, permitindo que equipes de desenvolvimento trabalhem tendo como foco o cliente, bem como suas dores, tarefas e ganhos esperados. No âmbito de metodologias ágeis, este canvas facilita a priorização de entregas, a comunicação entre áreas e a validação contínua das hipóteses do projeto, reduzindo riscos e aumentando a assertividade nas decisões. 

---

<div align="center">
  <p><b>Figura 08</b> - Framework Canvas da Proposta de Valor 3</p>
  <img src="https://res.cloudinary.com/dukgpgxwc/image/upload/v1755467535/VPC-Geral_k9s3xj.png" alt="Canvas da Proposta de Valor">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

&emsp;&emsp;Sendo assim, nesta seção apresenta-se a cima o framework da proposta de valor do modelo que utiliza redes neurais. Este será desenvolvido para o Conselho Regional de Engenharia e Agronomia do Estado de São Paulo (CREA-SP), integrando as perspectivas do cliente (Customer Side) e do produto (Product Side). Desta forma, o objetivo é demonstrar de forma estruturada como a solução atende aos desafios identificados e gera benefícios concretos para as áreas de fiscalização e inovação da instituição. Nas seções subsequentes é possível analisar em detalhes como o framework foi construído.

---

### 4.2.1 Customer Side

#### 4.2.1.1 Pains – Problemas Identificados
&emsp;&emsp;Como dor, o CREA-SP vivencia a ausência de metodologias ou ferramentas estruturadas de apoio que permitam analisar o alto volume de ARTs recebidas e identificar, de forma sistemática, aquelas com alto potencial de irregularidade. Entre os principais pontos críticos destacam-se:
 - Volume elevado de ARTs processadas mensalmente, aproximadamente 150 mil, inviabilizando uma análise manual efetiva;
 - Dificuldade na regionalização das ARTs, o que compromete a priorização de áreas de fiscalização; 
- Carência de análises históricas capazes de revelar padrões recorrentes em ARTs problemáticas; 
- Dependência de critérios empíricos e experiência individual dos fiscais, gerando variação na qualidade e na precisão da triagem.


#### 4.2.1.2 Tasks – Atividades Atuais
&emsp;&emsp;Tendo em vista os fatores supracitados, a triagem das ARTs é conduzida de forma predominantemente empírica, sem respaldo estatístico ou uso de inteligência artificial. Deste modo, a sequência de trabalho dos colaboradores do CREA-SP responsáveis pela análise destes documentos, inclui;
1. Seleção manual de ARTs com base em indícios pontuais. 
2. Análise detalhada para verificação de irregularidades;
3. Encaminhamento de uma ART para um processo com base na experiência do analista, sem suporte sistemático que maximize a efetividade da seleção;
4. Auditoria do processo para averiguação das irregularidades, podendo resultar em suspensão da ART ou anulação do caso.

Essa abordagem, além de consumir recursos humanos intensivamente, não garante que os casos mais críticos sejam priorizados, o que distancia a instuição da otimização de seus recursos bem como da produção eficiente.

#### 4.2.1.3 Gains – Resultados Esperados pelo Cliente
&emsp;&emsp; O maior resultado esperado é a adoção de um método padronizado para seleção de ARTs problemáticas, o qual permitirá:
- Maior assertividade e coerência na triagem;
- Direcionamento dos esforços de fiscalização para regiões e casos prioritários;
- Uso otimizado dos recursos com aumento da abrangência e impacto das ações; 
- Redução da dependência de análises subjetivas.

Os fatores elencados acima, quando em conjunto, contribuem para o desenvolvimento e manutenção do CREA-SP visto que fortalecem a capacidade preventiva desta autarquia.

### 4.2.2 Product Side

#### 4.2.2.1 Pain Relievers – Soluções para os Problemas
&emsp;&emsp;O modelo proposto atua como mitigador das principais dores do cliente, oferecendo seleção uniforme e padronizada de ARTs problemáticas por meio de um modelo de redes neurais, agilidade no processamento de grandes volumes de dados, clusterização geográfica de ARTs para apoio na definição de áreas estratégicas de fiscalização e integração de dados históricos e não estruturados, garantindo uma visão ampla e consistente.

#### 4.2.2.2 Gain Creators – Geração de Valor
&emsp;&emsp;A solução possibilita a indicação de ARTs críticas - com alta probabilidade de fraude -, análise de padrões históricos para detecção de comportamentos recorrentes, relatórios e insights sobre ARTs emitidas por região e especialidade para apoiar o planejamento estratégico, além de ferramentas que ampliam a capacidade analítica e fortalecem o trabalho proativo de fiscalização.

#### 4.2.2.3 Products & Services – Oferta da Solução
&emsp;&emsp;O produto é um modelo de machine learning baseado em redes neurais, treinado com dados históricos e atributos derivados. Suas funcionalidades principais incluem estimativa da probabilidade de uma ART ser problemática, interface simplificada para carregamento ou preenchimento das informações da ART, retorno rápido e interpretável da análise com indicação dos fatores que influenciaram a classificação e base estruturada de dados para evoluções futuras e integração com sistemas internos do CREA-SP.

### 4.2.3 Conexão entre Customer Side e Product Side
&emsp;&emsp;O projeto alinha-se diretamente às necessidades do CREA-SP ao impulsiornar a eficiência de um processo manual, fragmentado e empírico por uma solução automatizada, padronizada e baseada em evidências quantitativas. Cada dor identificada no lado do cliente é endereçada por um analgésico correspondente, enquanto os ganhos esperados são potencializados pelos criadores de ganho do produto. Assim, a proposta de valor desenvolvida acima garante relevância prática, escalabilidade e aplicabilidade imediata no contexto de fiscalização e inovação da instituição.

# 5. Modelo de Rede Neural

&emsp;&emsp;O presente artefato consolida o processo de preparação de dados, enriquecimento com informações de processos, construção de rótulos, criação das bases de modelagem e desenvolvimento/avaliação de modelos (baseline e MLP) para detecção de fraude em ARTs. Inclui justificativas técnicas e de negócio, hiperparâmetros e próximos passos.

## 5.1 Contexto e Objetivo

* **Problema**: identificar ARTs potencialmente fraudulentas, preferencialmente **na emissão**, para priorizar fiscalização e reduzir perdas.
* **Fontes**: `arts_parquet` (ARTs) e `processos_merged` (texto/decisões de processos via OCR).
* **Visão**: usar o histórico de processos para **rotular** casos e treinar modelos que ranqueiem novas ARTs por risco, **sem** variáveis pós-evento.
* **Referências de notebook**: *Processos\_Extração.ipynb*, cél. **3–14** (pipeline OCR); *ARTs\_Extração.ipynb*, cél. **3–7** (preparo ARTs).

## 5.2 Reextração/OCR — Nova Regra de Negócio

&emsp;&emsp;O processo de extração foi refeito com o objetivo de reduzir tempo de OCR e capturar o nº da ART corretamente, o que falhou na extração anterior e o motivo da infração.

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


## 5.3 Construção do rótulo fraude (0/1)

O rótulo foi construindo com base na coluna: `atividade_irregular` em `processos_merged`.

**Procedimento**

1. Exportar `atividade_irregular` para CSV.
2. **Categorização semântica** (ChatGPT) → motivos principais (“ART inidônea”, “falta de vínculo”, “documento falso”, “nulidade formal”…).
3. **Mapeamento**: `fraude = 1` quando a categoria implica fraude/nulidade; `0` caso contrário.
4. Gravar `fraude` em `processos_merged` e **propagar** para `arts_parquet` e `art_em_comum` quando houver match por ART-17.

**Padrão**: `fraude` **inteiro 0/1**.
**Notebooks**: *Processos\_Extração.ipynb*, cél. **13–14**; *Modelos Processos.ipynb*, cél. **4–6**.

## 5.4 Tabelas finais e a **interseção**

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

## 5.5 Bases de modelagem e antivazamento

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

## 5.6 Modelos, Hiperparâmetros e Justificativas

### 5.6.1 Regressão Logística (baseline)

**O que é:** Classificador binário que modela o **logito** da probabilidade por uma combinação linear dos atributos, seguida de **função logística (sigmoide)**. Treinado por **máxima verossimilhança**; caso clássico de **GLM** com link logit.
**Por que usar:** Interpretável, rápido, robusto e retorna **probabilidades**. Limitações: assume relação linear no logit e é sensível a outliers/multicolinearidade.

**Notebooks**: *Modelos ARTs.ipynb*, cél. **23–24**; *Modelos Processos.ipynb*, cél. **13–15**.

### 5.6.2 Rede Neural MLP (Perceptron Multicamadas)

**O que é:** Rede *feed-forward* com camadas densas e ativações **não lineares** (ex.: ReLU), treinada por **retropropagação do erro (backpropagation)**. Capaz de capturar interações complexas e separar dados **não linearmente separáveis**.
**Por que usar:** Explorar ganhos sobre o baseline linear em presença de interações e padrões mais complexos.

**Notebooks**: *Modelos ARTs.ipynb*, cél. **25–27**; *Modelos Processos.ipynb*, cél. **16–19** (variação Keras).

## 5.7 Resultados & Interpretação

### 5.7.1 Base Processos

* **Logistic Regression**: ROC-AUC ≈ **0,966**; F1(1) ≈ **0,882** — bom ranqueamento; amostra pequena (maior variância).
* **Decision Tree**: ROC-AUC ≈ **0,964**; F1(1) ≈ **0,950** — provável **overfit** pela amostra.
* **NN (Keras)**: ROC-AUC ≈ **0,835**; F1(1) ≈ **0,643** — maior **recall** (≈0,78) com precisão menor (útil para triagem).

### 5.7.2 Base ARTs (emissão-safe)

* **Baseline (Logística)**: ROC-AUC ≈ **0,79**; PR-AUC ≈ **0,80**; F1(1) ≈ **0,68–0,70**.
* **MLP**: ROC-AUC ≈ **0,80**; PR-AUC ≈ **0,81**; F1(1) ≈ **0,70–0,71**.

**Leitura**: ambos **ranqueiam com utilidade** (AUC \~0,8). Em produção (prevalência menor), calibrar **limiar** para o **recall** alvo e capacidade de triagem.
**Notebooks**: *Modelos Processos.ipynb*, cél. **20–23**; *Modelos ARTs.ipynb*, cél. **28–32**.

## 5.8 Arquitetura do Projeto

1. **Ingestão**: PDFs → GCS; metadados em `processos_merged`.
2. **OCR/Parsing**: regra 10%+15%; regex ART-17; extração de campos.
3. **Enriquecimento**: join processos↔ART por ART-17; atualização de `_proc` + `fraude` em `arts_parquet` e `art_em_comum` (**n=70**).
4. **Feature store (BQ)**: normalização de datas, filtro ≥2022, **undersampling**.
5. **Modelagem**: pipelines (OHE/TF-IDF/SVD), **Baseline/MLP**, split por **NR\_ART**.
6. **Operação (futuro)**: BQML/Vertex para scoring; dashboard (drift/alertas).
   **Notebooks**: *ARTs\_Extração.ipynb*, cél. **3–10**; *Processos\_Extração.ipynb*, cél. **3–14**; *Modelos ARTs.ipynb*, cél. **10–32**; *Modelos Processos.ipynb*, cél. **4–23**.

## 5.9 O que deu certo, o que deu errado, melhorias e próximos passos

### 5.9.1 Acertos

* Enriquecimento **sem criar novas tabelas**.
* Regra de OCR 10%+15% + regex ART-17 ⇒ **eficiência** com boa cobertura.
* Antivazamento (split por ART) + remoção de pós-evento.
* Undersampling no BQ ⇒ notebooks estáveis.

### 5.9.2 Armadilhas

* Métricas “perfeitas” (AUC=1,0) ao incluir **pós-evento** (ex.: `STATUS_ART`, `DT_BAIXA`, `observacoes_proc`).
* **Interseção pequena**: `art_em_comum` tem **70** linhas — inviável como base primária.

### 5.9.3 Melhorias

* **Calibração de limiar** (isotônica/Platt) com prevalência real;
* **Features de agregação** por CREASP/contratante/cidade;
* Limpeza de texto (lower/stopwords/acentos) e n-grams de domínio;
* *K-fold* por **NR\_ART** para reduzir variância.

### 5.9.4 Próximos passos

1. Treinar/avaliar outras opções de modelos (com/sem texto) em `arts_parquet` e `processos_merged`.
2. Entregar **curvas PR/ROC** e tabela **limiar vs. recall/precisão** para decisão.
3. Avaliar com orientador e parceiro CREA SP na próxima entrega de sprint.

## 5.10 Rede Neural Artificial 

**Arquitetura (MLP)**: entrada densa após `OHE` (categorias) + `SVD(64)` (texto); ocultas **256 → 128** (ReLU); saída sigmoide.
**Hiperparâmetros**: `hidden_layer_sizes=(256,128)`, `alpha=1e-4`, `learning_rate_init=1e-3`, `max_iter≈80`, `early_stopping=True`, `n_iter_no_change=5`.
**Código**: `Pipeline(preprocess → MLPClassifier)`; split por **NR\_ART**; métricas **ROC-AUC/PR-AUC** + relatório.
**Resultados (emissão-safe)**: Logística \~0,79 / 0,80; MLP \~0,80 / 0,81 (ROC-AUC / PR-AUC).
**Adequação**: arquitetura ranqueia com utilidade só com dados de emissão; com calibração e novas features tende a elevar recall/precisão.

## 5.11 Conclusão
&emsp;&emsp;Criamos uma solução que aprende com casos reais de fraudes para estimar a probabilidade de uma nova ART ser irregular. Isso ajuda a **priorizar** a fiscalização onde o risco é maior. Testamos um modelo estatístico (regressão logística) e uma rede neural; ambos mostraram boa capacidade de **ranquear** casos (≈**80%** de eficácia na ordenação).

**Importante**: a tabela unida **`art_em_comum`** tem apenas 70 linhas e **não foi usada** como base principal de treino; os modelos foram treinados separadamente em `processos_merged` e `arts_parquet` (este último somente com enriquecimento quando havia match). O time está **avaliando** se vale usar `art_em_comum` para modelagem.

### 5.11.1 Apêndice — SQL/ETL (resumo)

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

# 6. User Stories

&emsp;&emsp;As User Stories são utilizadas para descrever de forma simples e centrada no usuário as funcionalidades desejadas em um sistema. Elas têm como objetivo registrar necessidades reais, facilitar o alinhamento entre equipe técnica, de experiência do usuário e de negócio, e garantir que o desenvolvimento seja orientado pelas três frentes. Cada user story apresenta uma descrição concisa, critérios de aceitação e observações que ajudam a orientar tanto a implementação quanto a validação da solução.

&emsp;&emsp;As "histórias" a seguir foram desenvolvidas seguindo o planejamento do wireframe também lebaorado pelo grupo, com o enfoque em entender e proporcionar a melhor experiência ao usuário com a interface. Com base nisso, elas foram elaboradas em torno do "analista fiscal", que entendemos ser o principal agente e uauário ativo do projeto.

### 6.1. Visualização Detalhada de ART na Tabela

<div align="center">
  <p><b>Figura 09</b> - User Story 1: Visualização Detalhada de ART na Tabela</p>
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

### 6.2. Pesquisa Direta por Código de ART

<div align="center">
  <p><b>Figura 10</b> - User Story 2: Pesquisa Direta por Código de ART</p>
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

### 6.3. Análise Temporal via Gráfico de Progressão

<div align="center">
  <p><b>Figura 11</b> - User Story 3: Análise Temporal via Gráfico de Progressão</p>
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

### 6.4 Visualização das ARTs com maior probabilidade de Fraude

<div align="center">
  <p><b>Figura 12</b> - User Story 4: Visualização das ARTs com maior probabilidade de Fraude</p>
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

### 6.5 Upload de novas ARTs

<div align="center">
  <p><b>Figura 13</b> - User Story 5: Upload de novas ARTs</p>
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

# 7. Wireframe

## 7.1 Introdução

&emsp;&emsp;O Wireframe é uma versão simplificada e de baixa fidelidade da interface do nosso Frontend — neste caso, o Dashboard. Seu objetivo é representar de forma visual o fluxo de usabilidade do usuário e a disposição dos principais elementos, permitindo validar funcionalidades e interações antes da etapa de desenvolvimento.

&emsp;&emsp;Além disso, incorporamos os princípios de Privacy by Design na concepção do Wireframe. Essa abordagem prioriza a proteção e a transparência no uso dos dados dos usuários, refletida em recursos como alertas visuais, autenticação em duas etapas e termos de consentimento.

## 7.2 Login 

A tela de login foi desenvolvida considerando que o usuário já possui cadastro no sistema. Dessa forma, ela conta com uma área destinada à logo e identidade visual da empresa, um formulário de email e senha, além da opção de recuperação de acesso (ainda não implementada).

<div align="center">
  <p><b>Figura 14 - Login</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384733/LOGIN_s9dhp5.png" alt="wireframe-login">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

Ao enviar o formulário com as credenciais, o usuário pode se deparar com duas situações. Caso os dados estejam corretos, ele visualiza um _pop-up_ de verificação em duas etapas, no qual deve inserir o código enviado por email.

<div align="center">
  <p><b>Figura 15 - Verificação de Duas Etapas</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384733/TWO_FACTOR_VERIFICATION_jxgdkb.png" alt="wireframe-login-two-factor">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

Entretanto, se o sistema identificar que já existe uma sessão ativa para aquele usuário, será exibido um alerta solicitando a desconexão das demais sessões. Essa medida reforça a segurança e evita o compartilhamento de informações sensíveis com terceiros.

<div align="center">
  <p><b>Figura 16 - Alerta Múltiplas Sessões</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384733/DESCONNECT_SESSION_fjoqf8.png" alt="wireframe-login-multiple-sessions">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

## 7.3 Home do Dashboard  

A tela inicial do Dashboard concentra os principais recursos para análise e monitoramento das ARTs registradas, auxiliando o analista do CREA no processo de avaliação e identificação de possíveis fraudes. O layout foi concebido para oferecer uma visão geral clara, bem como ferramentas de investigação mais detalhadas, sempre com base nos princípios de _Privacy by Design_.  

<div align="center">
  <p><b>Figura 17 - Home do Dashboard</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384733/DASHBOARD_HOME_w85prp.png" alt="wireframe-dashboard-home">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

### 7.3.1 Principais Elementos da Tela  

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

### 7.3.2 Pop-ups de Interação e Segurança  

1. **Verificação de Informações Sensíveis**  
   Dados como nome e CPF do engenheiro permanecem ocultos até que o usuário insira uma chave de acesso, reforçando o controle de privacidade.  

<div align="center">
  <p><b>Figura 18 - Verificação de Informações Sensíveis</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384733/DASHBOARD_HOME_AVISO_INFO_SENSIVEL_mdhpss.png" alt="wireframe-dashboard-sensitive-info">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

2. **Termo de Consentimento para Upload**  
   Antes de realizar o upload de uma ART, o usuário deve aceitar explicitamente o termo, que garante a transparência do uso dos dados: os arquivos são utilizados apenas para diagnóstico do modelo, sem armazenamento em servidores.  

<div align="center">
  <p><b>Figura 19 - Termo de Consentimento para Upload</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384733/DASHBOARD_HOME_UPLOAD_ARQUIVOS_rkxzw6.png" alt="wireframe-dashboard-consent">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

### 7.3.3 Aplicação dos Conceitos de _Privacy by Design_  

A tela Home foi estruturada para equilibrar usabilidade, transparência e proteção de dados:  

- **Minimização:** informações sensíveis permanecem ocultas até autenticação do usuário.  
- **Transparência:** o termo de consentimento deixa claro o uso e o destino dos dados enviados.  
- **Controle pelo usuário:** só após ação consciente (aceitar o termo ou inserir chave) é possível acessar ou enviar dados.  
- **Segurança preventiva:** medidas como mascaramento de dados e autenticação reforçam a proteção contra acessos indevidos.  

Dessa forma, a Home do Dashboard apoia a tomada de decisão do analista do CREA, fornecendo indicadores estratégicos e ferramentas operacionais, ao mesmo tempo em que preserva a privacidade dos dados tratados.  

## 7.4 Detalhes da ART  

A tela de Detalhes da ART foi desenvolvida para apresentar informações aprofundadas sobre um registro específico, oferecendo ao analista do CREA subsídios para avaliar a autenticidade do documento e decidir o encaminhamento adequado.  

<div align="center">
  <p><b>Figura 20 - Detalhes da ART</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384732/ART_DETALHES_mih1td.png" alt="wireframe-detalhes-art">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

### 7.4.1 Principais Elementos da Tela  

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

### 7.4.2 Pop-ups de Confirmação  

1. **Marcar como Fraude**  
   Antes da confirmação, o sistema exibe um alerta solicitando certeza do analista, dado que a ação é irreversível.  

<div align="center">
  <p><b>Figura 21 - Pop-up Marcar como Fraude</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384732/ART_WINDOW_FRAUDE_qyccf8.png" alt="wireframe-art-marcar-fraude">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

2. **Enviar para Análise**  
   Pop-up que reforça a confirmação antes de enviar o registro para avaliação adicional.  

<div align="center">
  <p><b>Figura 22 - Pop-up Enviar para Análise</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384733/ART_WINDOW_ANALISE_nuehit.png" alt="wireframe-art-enviar-analise">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

3. **Descartar Risco**  
   Janela de confirmação que alerta sobre a irreversibilidade da decisão de descartar o risco associado à ART.  

<div align="center">
  <p><b>Figura 23 - Pop-up Descartar Risco</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1756384732/ART_WINDOW_DESCARTAR_ci2ole.png" alt="wireframe-art-descartar-risco">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div> 

## 7.5 Conclusão  
&emsp;&emsp;O wireframe desenvolvido representa uma etapa essencial na concepção do Dashboard e de suas funcionalidades. Ao estruturar a navegação, os fluxos de interação e os mecanismos de segurança, o wireframe serve como guia prático para a criação dos mockups de alta fidelidade e, posteriormente, do frontend.  

&emsp;&emsp;Além de permitir a validação antecipada das principais decisões de design e usabilidade, essa representação garante que os princípios de _Privacy by Design_ estejam incorporados desde o início, assegurando que a solução final seja não apenas eficiente para o analista do CREA, mas também segura e transparente no tratamento de dados sensíveis.  

# 8. Business Model Canvas (BMC)

## 8.1 Introdução BMC
&emsp;&emsp;O Business Model Canvas (BMC) é um framework estratégico que permite visualizar de forma estruturada os principais elementos que compõem o modelo de negócio de um projeto. Para o contexto do CREA-SP, este artefato foi utilizado para organizar hipóteses sobre clientes, proposta de valor, atividades, recursos e estrutura de custos da solução preditiva para detecção de inconformidades em ARTs.  

&emsp;&emsp;O objetivo central é compreender como a iniciativa se sustenta e gera valor, tanto do ponto de vista institucional quanto social, facilitando a comunicação com stakeholders e orientando as próximas etapas do desenvolvimento.

## 8.2 O Business Model Canvas

<div align="center">
  <p><b>Figura 24 - Business Model Canvas </b></p>
  <img src="https://res.cloudinary.com/dp4liildh/image/upload/v1757708156/Business_Model_Canvas_eztdit.png" alt="Business Model Canvas">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div> 

### 8.2.1 Blocos do BMC

**Parceiros**  
&emsp;&emsp;O projeto depende fortemente do CREA-SP como parceiro institucional, pois a autarquia fornece os dados históricos de ARTs e valida as hipóteses levantadas. Além disso, o Inteli atua como parceiro acadêmico responsável pela pesquisa e desenvolvimento. Instituições como SEADE e IBGE surgem como fontes de dados secundários relevantes, possibilitando correlação entre variáveis socioeconômicas e emissão de ARTs. Por fim, fornecedores de tecnologia que oferecem soluções em OCR, IA generativa e infraestrutura em nuvem são essenciais para lidar com a complexidade dos dados não estruturados e garantir o processamento em escala.

**Atividades**  
&emsp;&emsp;As atividades centrais do modelo concentram-se na curadoria e pré-processamento dos dados, assegurando a qualidade e a consistência das informações utilizadas na modelagem. A partir disso, o desenvolvimento de modelos preditivos com técnicas de Deep Learning e NLP representa o núcleo da inovação proposta. Outras atividades incluem a engenharia de atributos, testes iterativos e a validação junto a fiscais, garantindo que os resultados reflitam as necessidades práticas do CREA-SP.

**Recursos**  
&emsp;&emsp;Os principais recursos do projeto são os dados históricos de ARTs, tanto estruturados quanto não estruturados, que servem de base para o treinamento e validação dos modelos. A equipe multidisciplinar, composta por especialistas em dados, design de interfaces e auditores do CREA-SP, é igualmente fundamental. Para viabilizar o processamento, o projeto demanda infraestrutura tecnológica robusta em servidores e nuvem, além do conhecimento regulatório interno da autarquia, indispensável para interpretar corretamente os padrões de inconformidade.

**Proposta de Valor**  
&emsp;&emsp;A proposta de valor está centrada em oferecer uma solução que permita a detecção proativa de fraudes e inconformidades em ARTs, reduzindo a subjetividade atualmente presente na análise manual. Com isso, busca-se proporcionar maior transparência e confiabilidade ao processo fiscalizatório, ao mesmo tempo em que se estrutura uma base de dados organizada e reutilizável que poderá ser aproveitada em futuras iniciativas de inovação do CREA-SP.

**Relacionamento com Clientes**  
&emsp;&emsp;O relacionamento com os auditores e técnicos do CREA-SP se dará por meio de suporte contínuo e treinamentos que garantam a correta utilização da ferramenta. Também está previsto o uso de workshops de engajamento e ciclos de feedback para ajustar e aprimorar o sistema de acordo com a experiência dos usuários. Essa dinâmica busca criar confiança no uso do modelo e estimular a adoção prática da solução no dia a dia.

**Segmento de Clientes**  
&emsp;&emsp;O segmento principal de clientes é composto pelos fiscais e auditores do CREA-SP, que utilizarão diretamente a plataforma para triagem de ARTs. Em segundo plano, a área de Inovação e Tecnologia da autarquia também se beneficia do projeto ao modernizar processos internos. Indiretamente, a sociedade civil é impactada positivamente com maior segurança em obras e serviços, enquanto órgãos de controle externo, como TCU e Ministério Público, podem utilizar os resultados como subsídio para fiscalizações complementares.

**Canais**  
&emsp;&emsp;A entrega de valor ocorrerá principalmente por meio de uma plataforma web interna voltada aos auditores. Essa plataforma será acompanhada de dashboards e relatórios analíticos que facilitarão a interpretação dos resultados. Workshops e treinamentos também funcionam como canais de disseminação e capacitação, além da comunicação institucional promovida pelo CREA-SP junto a seus profissionais registrados.

**Estrutura de Custos**  
&emsp;&emsp;A estrutura de custos do projeto é composta por despesas relacionadas à coleta e tratamento de dados, infraestrutura computacional em nuvem e contratação de recursos humanos especializados. Também devem ser considerados os custos de treinamento de usuários e a manutenção contínua da solução, garantindo que ela se mantenha atualizada e eficiente ao longo do tempo.

**Fluxo de Receita (ou Geração de Valor)**  
&emsp;&emsp;Embora não exista uma receita financeira direta, o projeto gera valor em diferentes dimensões. Institucionalmente, aumenta a eficiência do CREA-SP ao tornar o uso de seus recursos mais estratégico. Socialmente, promove maior segurança à população, ao reduzir o risco de obras conduzidas por profissionais irregulares. Além disso, o sistema reduz custos indiretos ao evitar fiscalizações ineficazes e abre espaço para potenciais parcerias futuras com órgãos públicos.

## 8.3 Conclusão
&emsp;&emsp;A construção do Business Model Canvas para o projeto reforça como a iniciativa está fundamentada em uma proposta de valor clara e alinhada às necessidades do CREA-SP. O exercício de detalhar cada bloco permitiu compreender a interdependência entre parceiros, recursos e atividades essenciais, além de reforçar que os principais ganhos se concentram na eficiência institucional e no impacto social.  
&emsp;&emsp;Esse artefato consolida uma visão integrada do projeto e servirá como base para análises complementares, como a PESTEL, garantindo que a solução se mantenha estratégica e sustentável.


# 9. Análise PESTEL
&emsp;&emsp;A análise PESTEL é uma ferramenta que serve para identificar e avaliar fatores externos que podem impactar uma organização ou no caso do grupo, o projeto relacionado ao CREA-SP, a ferramenta chega nesta análise dividindo os fatores em 6 grupos: Políticos, Econômicos, Sociais, Tecnológicos, Ambientais e Legais. A ideia por trás da análise PESTEL vem de aumentar o conhecimento macro, para assim antecipar os riscos e oportunidades que não estão diretamente sob controle, mas que acabam influenciando a performance do projeto. Conforme a Investopedia (2025): “É uma técnica de gestão que permite a uma organização avaliar elementos externos-chave que podem impactar suas atividades ou seu desempenho.”

## 9.1 P – Politics
&emsp;&emsp; Visto que o projeto está relacionado a um órgão público, o CREA-SP, que por sua vez está subordinado às diretrizes do Conselho Federal de Engenharia e Agronomia (CONFEA) e, indiretamente, a instituições de controle governamental, existem diversos fatores políticos que tem influência no projeto. Mudanças na administração, orçamento ou novas regulações podem influenciar  o ritmo de implementação e a efetividade do projeto. A estabilidade institucional do CREA traz credibilidade para o projeto, mas mudanças no governo e na gestão pública podem trazer certos desalinhamentos. O impacto político é positivo, pois a associação com instituições renomadas ajuda a reforçar a confiabilidade do projeto, embora haja um certo risco de impactos negativos devido a alterações políticas, com probabilidade média. Pensando nesses riscos, é recomendado realizar um monitoramento contínuo das políticas públicas, e manter contato direto com as instituições, além de manter uma documentação dos processos e dos planos de contingência.

## 9.2 E – Economics
&emsp;&emsp;O projeto com a sua automação tende a reduzir custos operacionais ao minimizar o esforço com análises manuais, permitindo maior foco em casos de maior risco e relevância. Isso gera ganhos de eficiência e melhor alocação de recursos humanos, e orçamento. No cenário macro-econômico, certas movimentaçõea em setores como construção civil e agronegócio afetam diretamente o volume de ARTs o que pode acabar elevando a demanda por fiscalização, que por conseqência pode elevar os recursos para manter o projeto ativo. O impacto econômico é considerado majoritariamente positivo, com probabilidade alta de interferência no projeto. Vale aplicar certas técnicas como análise de cenários, previsões da demanda relacionada as ARTs, estrutura modular para garantir o sucesso do projeto em diferentes cenários econômicos.

## 9.3 S – Social
&emsp;&emsp;No âmbito social, o projeto ajuda a fortalecer a reputação do CREA como órgão regulador eficiente e inovando como instituição. Com o projeto, e o resultado positivo da redução de fraudes, o projeto acaba por promover maior justiça na fiscalização e melhorar a eficiência institucional, a percepção do público tende a ser positiva. Porém, vale a atenção com relação a resistências por parte dos usuários internos, que podem recear a substituição de suas funções por automações. O impacto social é positivo e altamente provável. Como estratégia, recomenda-se uma comunicação clara sobre o papel do sistema como ferramenta de apoio, e não substituto, além de treinamentos, envolvimento participativo das equipes e campanhas de divulgação dos resultados alcançados.

## 9.4 T – Technology
&emsp;&emsp;O projeto utiliza diversas tecnologias para analisar o grande volume de dados relacionados as ARTs, como por exemplo redes neurais profundas, processamento de linguagem natural (NLP) e reconhecimento óptico de caracteres (OCR), o que ajuda a análisar estes dados em diversos formatos. Essa diversidade de formatos representa tanto uma oportunidade quanto um desafio. A ausência da padronização pode gerar algumas nconsistências e vieses nos dados, o que pode afetar a acurácia dos modelos. Para contornar esses riscos, o projeto usa diversas técnicas de balanceamento de dados. Apesar de ser algo complexo, este tipo de tecnologia oferece um grande potencial para uma futura escalabilidade e auxilia na precisão na análise. O impacto é positivo, com probabilidade média de surgimento de problemas técnicos relacionados as ferramentas. Para reduzir este risco, precisa-se de um monitoramento contínuo da performance do projeto, revisão periódica e ajuste dos modelos, e manter a equipe de tecnologia do CREA alinhada e treinada para com o projeto, para saber revisar e ajustar o modelo.

## 9.5 E – Environment
&emsp;&emsp;Apesar do projeto não ter impacto ambiental direto, ele possui efeito indireto. A utilização do projeto, levando a redução de fraudes, reduz também o número de projetos irregulares, os quais infringem regras ambientais, e geram riscos adicionais ao meio ambiente. Além disso, a digitalização de processos reduz a necessidade de deslocamentos frequentes de fiscais e também a necessidade de uso de papel e relacionados, o que leva a uma redução da pegada de carbono das operações no longo prazo. O impacto ambiental é positivo, embora indireto, e sua probabilidade é média. Estratégias recomendadas incluem mensuração e divulgação de indicadores de sustentabilidade, incentivo a práticas ecológicas no CREA-SP, e incorporação de dados ambientais como parte das análises futuras da plataforma.

## 9.6 L – Legal
&emsp;&emsp;O projeto deve sempre estar alinhado com a Lei Geral de Proteção de Dados (LGPD), todos os processos relacionados à coleta, tratamento, análise e armazenamento de dados devem estar em total conformidade com a lei, outro tópico em relação ao âmbito legal do projeto, se dá com a definição de fraudes, é importante destacar que a ferramenta que o projeto traz não substitui a atuação humana na definição de fraudes, mas funciona como suporte ao trabalho dos fiscais, O impacto legal é positivo quando o projeto se mantém alinhado com as leis, porém, pode ser negativo caso ocorra algum tipo de vazamento de dados ou uso indevido. A probabilidade de impacto é média. O CREA deve estar ciente e preparar normas de compliance, controle técnico e jurídico sobre o uso da ferramenta, além de atualizações em caso de mudanças na constituição.

## 9.7 Tabela

&emsp;&emsp; Abaixo há uma tabela para ajudar com um resumo da análise acima.

<div align="center">
<p><b>Tabela 03</b> - Resumo PESTEL</p>

| **Fator**     | **Observações Principais** | **Impacto Potencial** | **Probabilidade** | **Estratégias Sugeridas** |
|---------------|----------------------------|------------------------|-------------------|----------------------------|
| **Político**  | Relacionamento com CONFEA e órgãos governamentais; estabilidade institucional; riscos com mudanças administrativas e políticas públicas. | Positivo (institucional), com risco negativo em mudanças políticas | Média | Monitoramento de políticas públicas, contato com instituições, documentação dos processos e planos de contingência. |
| **Econômico** | Automação reduz custos; dependência de setores como construção civil e agronegócio; aumento de ARTs pode elevar demanda. | Positivo (eficiência e escalabilidade) | Alta | Análise de cenários, projeção de demanda de ARTs, estrutura modular para adaptação a diferentes contextos econômicos. |
| **Social**    | Reforça imagem do CREA como inovador; promove justiça na fiscalização; risco de resistência interna dos servidores. | Positivo (reputação), atenção à resistência interna | Alta | Comunicação clara, treinamentos, envolvimento das equipes, campanhas de divulgação. |
| **Tecnológico** | Uso de IA, NLP e OCR; desafios com inconsistência dos dados; risco de viés técnico; necessidade de manutenção contínua. | Positivo (inovação e precisão), risco técnico | Média | Monitoramento de performance, revisão periódica dos modelos, capacitação da equipe técnica. |
| **Ambiental** | Redução de fraudes evita danos ambientais; menor necessidade de papel e deslocamentos; impacto indireto na pegada de carbono. | Positivo (sustentabilidade indireta) | Média | Medição de indicadores ambientais, incentivo a práticas sustentáveis, uso de dados ambientais no sistema. |
| **Legal**     | Conformidade com LGPD; cuidado com privacidade de dados; ferramenta é apoio à fiscalização e não substituição. | Positivo (se em conformidade), risco se houver vazamento ou uso indevido | Média | Política de compliance, controle jurídico e técnico, atualização conforme mudanças legais. |

<sup><b>Fonte:</b> Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

# 10. Documentação do Front-end
&emsp;&emsp;Na sprint 3, a fins práticos, ao invés de um mockup, desenvolveu-se um front-end navegável, buscando evitar retrabalhos e se ter uma melhor gestão do tempo empenhado pelo grupo. O front-end foi desenvolvido com o apoio da plataforma Lovable e tem como finalidade oferecer uma interface simples, acessível e eficiente para que os analistas do CREA-SP possam interagir com o modelo de deep learning responsável por identificar inconformidades e possíveis fraudes em Anotações de Responsabilidade Técnica (ARTs). A plataforma foi projetada com base em princípios de usabilidade, segurança e experiência do usuário, garantindo que profissionais sem conhecimento técnico em ciência de dados possam utilizar o sistema de forma intuitiva.

## 10.1 Estrutura da Plataforma

&emsp;&emsp;O sistema é uma aplicação web dividida em módulos que refletem as necessidades práticas dos fiscais e auditores. Sua arquitetura prioriza a clareza visual e o acesso rápido às funcionalidades principais, permitindo tanto consultas rápidas quanto a análise detalhada de ARTs. A plataforma foi concebida inicialmente como uma PoC (Prova de Conceito), mas já contempla recursos escaláveis para versões futuras.

<div align="justify">
  A plataforma pode ser acessada clicando 
  <a href="https://crea-art-analyzer.lovable.app/" target="_blank" rel="noopener">aqui</a>.  

  A fim de testes, o login pode ser feito com as credenciais informadas abaixo:
  <ul>
    <li>Login: davi.motta@sou.inteli.edu.br</li>
    <li>Chave de acesso: 123456</li>
  </ul>
</div>


## 10.2 Fluxo de Navegação

### 10.2.1 Página Inicial (Login e Cadastro)

&emsp;&emsp;A tela inicial contém o login seguro, garantindo que apenas usuários autorizados tenham acesso ao sistema. Existe também a aba de cadastro de novos usuários, que futuramente será restrita apenas a administradores. No momento, por se tratar de uma PoC, essa funcionalidade ainda está disponível de forma aberta.

<div align="center">
  <figcaption><b>Figura 24</b> - Tela de Login: Entrar</figcaption>  
</div>
<div align="center">
  <img src="https://res.cloudinary.com/dukgpgxwc/image/upload/v1757722056/login-1_ih6tqt.png" width="600">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

<div align="center">
  <figcaption><b>Figura 25</b> - Tela de Login: Cadastrar</figcaption>  
</div>
<div align="center">
  <img src="https://res.cloudinary.com/dukgpgxwc/image/upload/v1757722056/login-1_ih6tqt.png" width="600">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

---

### 10.2.2 Dashboard

&emsp;&emsp;Após o login, o usuário acessa o Dashboard, composto por duas abas principais:  

1. Home — Apresenta indicadores gerais das ARTs analisadas.  
2. Consultar ART — Permite a inserção e análise individualizada de ARTs.

<div align="center">
  <figcaption><b>Figura 26</b> - Dashboard inicial</figcaption>  
</div>
<div align="center">
  <img src="[x](https://res.cloudinary.com/dukgpgxwc/image/upload/v1757722057/consulta-2_fxrdjf.png)" width="600">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

---

## 10.3 Funcionalidades Principais

### 10.3.1 Aba Home — Indicadores e Métricas
&emsp;&emsp;Na aba inicial, são disponibilizadas métricas que auxiliam no monitoramento e análise preliminar das ARTs:

- Total de ARTs analisadas  
- Cidade ou UF mais comum  
- Valor médio pago (a ser substituído por número de ARTs em faixa crítica de probabilidade de fraude)  

&emsp;&emsp;Esses indicadores são alimentados a partir de arquivos .csv carregados diretamente na plataforma, permitindo análises em larga escala e alinhadas à realidade operacional do CREA-SP. Além disso, nesta aba também é possível buscar por ARTs específicas através de suas informações, dado que o analista do CREA-SP pode subir bases com alto volume de dados e ter interesse em analisar um grupo ou um tipo de ART em específico.

<div align="center">
  <figcaption><b>Figura 27</b> - Barra de Pesquisa (aba Home)</figcaption> 
</div>
<div align="center">
  <img src="https://res.cloudinary.com/dukgpgxwc/image/upload/v1757722056/Home-2_nodtrv.png" width="600">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

---

### 10.3.2 Aba Consultar ART — Upload e Análise
&emsp;&emsp;Nesta seção, o usuário pode inserir dados de ARTs por diferentes meios: 

- Upload de imagens (com extração de texto via OCR)  
- Upload de PDF  
- Captura de foto em tempo real  
- Preenchimento manual de campos (funcionalidade que será reduzida futuramente apenas às variáveis utilizadas pelo modelo)  

&emsp;&emsp;A tela de consulta de ARTs pode ser acessada no canto superior direito da plataforma, através do botão "Consultar ART", como visto na Figura 06. Nesta seção é possível inputar ARTs utilizando a ferramenta de upload de imagem, de buscar ART por foto - a qual abre diretamente a câmera do usuário e extrai o texto da foto tirada - e fazer o upload de um arquivo PDF de uma ART.

<div align="center">
  <figcaption><b>Figura 28</b> - Tela de Consulta de ART</figcaption>  
</div>
<div align="center">
  <img src="https://res.cloudinary.com/dukgpgxwc/image/upload/v1757722056/consulta1_sc4wge.png" width="600">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

&emsp;&emsp;Além disso, também há a possibilidade de inputar manualmente as informações da ART, o que pode ser útil para checagens rápidas por analistas do CREA-SP mesmo quando estes não dispõem de arquivos .csv, pdfs, imagens ou câmera. Nesse sentido, as variáveis requeridas no input manual podem ser visualizadas nas Figuras 29 e 30.

<div align="center">
  <figcaption><b>Figura 29</b> - Input Manual 1 </figcaption>  
</div>
<div align="center">
  <img src="https://res.cloudinary.com/dukgpgxwc/image/upload/v1757722057/consulta-2_fxrdjf.png" width="600">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

<div align="center">
  <figcaption><b>Figura 30</b> - Input Manual 2</figcaption> 
</div>
<div align="center">
  <img src="https://res.cloudinary.com/dukgpgxwc/image/upload/v1757722056/consulta-3_hhh4il.png" width="600">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

---

### 10.3.3 Aba Consultar ART — Avaliar com Modelo
&emsp;&emsp;Em complemento aos fatores citados acima, após a seção de uploads, encontra-se a área responsável pela avaliação automática da ART. Nesta etapa, o sistema envia as informações da ART para um modelo preditivo único e otimizado, desenvolvido e ajustado especificamente para o contexto de detecção de fraudes.
  Diferentemente da versão anterior — em que o usuário podia escolher entre diferentes modelos (com ou sem rede neural) —, o novo modelo unificado foi selecionado após um processo de testes e comparações, apresentando o melhor desempenho geral nas métricas de precisão, recall e F1-score.
  Assim, ao acionar a avaliação, o sistema processa automaticamente os dados e retorna a probabilidade de fraude associada à ART, acompanhada de uma classificação interpretável (por exemplo, Baixa, Média ou Alta probabilidade de fraude).
  Com essa mudança, busca-se simplificar a experiência do usuário, reduzir ambiguidades e garantir maior consistência nos resultados das análises. A Figura 31 apresenta a nova interface da funcionalidade.

<div align="center">
  <figcaption><b>Figura 31</b> - Avaliação do Modelo </figcaption>  
</div> 
<div align="center">
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1760055176/screenshot-modelo-avaliacao_fsimb3.png" width="600">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

## 10.4 Perspectivas de Evolução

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

## 10.5 Conclusão
&emsp;&emsp;O front-end desenvolvido é parte central da entrega do projeto, pois traduz a complexidade técnica do modelo preditivo em uma ferramenta prática de uso cotidiano pelos auditores e analistas do CREA-SP. Com ele, torna-se possível subir dados em massa, consultar casos individuais e acompanhar métricas agregadas, sempre com foco em simplicidade, interpretabilidade e escalabilidade. Essa interface é um passo fundamental para tornar a inteligência artificial aplicada à fiscalização acessível e efetiva, alinhada à missão do CREA-SP de garantir a integridade e a conformidade das ARTs.

Link para acesso à plataforma: https://crea-art-analyzer.lovable.app/

<br>

# 11. Relatório de Avaliação de Modelos

&emsp;&emsp;O relatório abaixo apresenta uma avaliação detalhada do desempenho de diferentes algoritmos de aprendizado de máquina aplicados à detecção de fraudes de ARTs. Para a elaboração desse documento foram considerados dois conjuntos distintos (*Processos* e *ARTs*), com foco em explorar:

- **Métricas de desempenho:** precisão, recall, F1-score e AUC-ROC.
- **Análise de erros:** falsos positivos e falsos negativos.
- **Curvas de aprendizado reais:** avaliando eficiência de treinamento.
- **Discussão sobre generalização:** capacidade dos modelos de extrapolar para dados não vistos.
- **Visualizações comparativas:** gráficos e tabelas que facilitam a interpretação.

&emsp;&emsp;O desafio central deste problema é o desbalanceamento de classes: as fraudes representam uma minoria dos casos, tornando especialmente crítico priorizar métricas como recall e AUC-ROC.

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
<p><b>Tabela 04</b> - Métricas do Conjunto de Processos</p>
  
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
<p><b>Tabela 05</b> - Métricas do Conjunto de ARTs</p>
  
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
  <p><b>Figura 32</b> - Matriz de Confusão: Logistic Regression (Processos)</p>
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
  <p><b>Figura 33</b> - Matriz de Confusão: Decision Tree (Processos)</p>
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
  <p><b>Figura 34</b> - Matriz de Confusão: Deep Learning (Processos)</p>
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
  <p><b>Figura 35</b> - Matriz de Confusão: Logistic Regression (ARTs)</p>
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
  <p><b>Figura 36</b> - Matriz de Confusão: MLP (ARTs)</p>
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
  <p><b>Figura 37</b> - Curva de Aprendizado: Logistic Regression (Processos)</p>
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
  <p><b>Figura 38</b> - Curva de Aprendizado: Decision Tree (Processos)</p>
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
  <p><b>Figura 39</b> - Curva de Aprendizado: Deep Learning (Processos)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1757707792/Captura_de_tela_2025-09-12_092044_lgyjdd.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

**Conclusão:** o modelo aprende rápido, mas não generaliza bem; precisa de regularização (dropout, early stopping).

### **Logistic Regression (ARTs)**

- Desempenho baixo e próximo em treino e validação (~70%).
    
<br>

<div align="center">
  <p><b>Figura 40</b> - Curva de Aprendizado:: Logistic Regression (ARTs)</p>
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
  <p><b>Figura 41</b> - Curva de Aprendizado: MLP (ARTs)</p>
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
<p><b>Tabela 06</b> - Coletânea Comparativa dos Modelos</p>
  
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
<p><b>Tabela 07</b> - Nova Regressão Logística (ARTs)</p>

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
<p><b>Tabela 08</b> - Nova Keras MLP (ARTs)</p>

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
<p><b>Tabela 09</b> - Comparação Geral Sprint 3</p>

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
  <p><b>Figura 42</b> - Curva ROC: Logistic Regression (ARTs)</p> 
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758116444/Captura_de_tela_2025-09-17_090857_hqoxaj.png" width="400px"> 
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup> 
  </div> 
  
<br> 

<div align="center"> 
  <p><b>Figura 43</b> - Curva Precision-Recall: Logistic Regression (ARTs)</p> 
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758116461/Captura_de_tela_2025-09-17_090921_ioxuwe.png" width="400px"> 
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup> 
  </div> 
  
<br> 

<div align="center"> 
  <p><b>Figura 44</b> - Matriz de Confusão: Logistic Regression (ARTs)</p> 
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
  <p><b>Figura 45</b> - Curva ROC: Keras MLP (ARTs)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758116462/Captura_de_tela_2025-09-17_091027_bnopdu.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

<div align="center">
  <p><b>Figura 46</b> - Curva Precision-Recall: Keras MLP (ARTs)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758116462/Captura_de_tela_2025-09-17_091050_gdonwt.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

<div align="center">
  <p><b>Figura 47</b> - Matriz de Confusão: Keras MLP (ARTs)</p>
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
<p><b>Tabela 10</b> - Modelos de 'Processo'</p>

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
<p><b>Tabela 11</b> - ARTs (Sprint II, antes do corte)</p>

| Modelo              | Precision |    Recall |        F1 |  Accuracy |   AUC‑ROC |
| ------------------- | --------: | --------: | --------: | --------: | --------: |
| Regressão Logística |     0,712 |     0,649 |     0,679 |     0,693 |     0,790 |
| MLP (Rede Neural)   | **0,719** | **0,693** | **0,706** | **0,711** | **0,795** |

<sup><b>Fonte:</b> Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

> Indício de **underfitting** geral; separação limitada (<0,80 de ROC).

<br>

<div align="center">
<p><b>Tabela 12</b> - ARTs (Sprint atual, teste ≥2021)</p>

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

## 11.1 Conclusão Final do Relatório

&emsp;&emsp;O estudo comparativo dos modelos de detecção de fraudes evidencia uma tendência clara: modelos clássicos (Decision Tree e Logistic Regression) oferecem maior equilíbrio entre desempenho, interpretabilidade e eficiência computacional no contexto atual, superando abordagens mais complexas como redes neurais. Entretanto, a principal limitação encontrada não está nos algoritmos, mas sim na qualidade e representatividade dos dados disponíveis nas ARTs, que sofrem de underfitting e não capturam padrões suficientemente ricos para separar fraudes de forma confiável.

&emsp;&emsp;Na sprint atual, ao restringirmos o período (ANO_REG ≥ 2021) e reestruturarmos o pipeline (TF‑IDF→SVD para texto, OHE→SVD para categorias, regularização, EarlyStopping e undersampling apenas no treino), a MLP Keras passou a superar a LogReg na base de ARTs em métricas críticas de classe rara: AUC‑PR (AP) 0,187 vs 0,075, com precisão ≈ 0,63 e recall ≈ 0,19 no ponto de F1, além de redução acentuada de falsos‑positivos (36 vs 234), mantendo ROC AUC ~0,81–0,82. Operacionalmente, revisar ≈97 alertas resulta em ≈61 verdadeiros, um lift elevado frente ao base‑rate (~0,0205%).

&emsp;&emsp;Dessa forma, embora os modelos baseados em Processos tenham apresentado desempenho mais elevado no passado, o caminho estratégico ideal é investir na engenharia de atributos e no enriquecimento da base de ARTs, de modo que a análise de fraude seja possível antes da abertura de processos. No curto prazo, recomenda‑se adotar a MLP Keras com limiar calibrado às metas de precision/recall (e calibração de probabilidades), sob validação temporal contínua.

&emsp;&emsp;Em resumo, para o cenário atual, a simplicidade bem aplicada supera a complexidade mal calibrada, mas o avanço real virá da melhoria contínua dos dados de entrada — e a sprint atual demonstra que melhorias de pipeline e recorte temporal já são suficientes para elevar substancialmente o desempenho na base de ARTs.

# 12. Relatório de Otimização do Modelo

&emsp;&emsp;Este relatório documenta o processo de otimização do nosso atual modelo baseline MLP para detecção de fraudes em ARTs, a fim de selecionar o melhor desempenho para prosseguir com o projeto. A otimização é uma etapa fundamental no desenvolvimento de modelos de *machine learning*, pois assegura que os hiperparâmetros selecionados maximizem o desempenho, reduzam vieses e melhorem a generalização em dados reais.

&emsp;&emsp;Abordaremos os conceitos de busca de hiperparâmetros, as estratégias empregadas, os hiperparâmetros avaliados e a análise de como suas variações impactam o desempenho do modelo final.

Notebook onde as otimizações foram feitas: [Modelo – Sprint 4.ipynb](https://github.com/Inteli-College/2025-2A-T10-SI11-G05/blob/main/Notebooks/Modelo%20-%20Sprint%204.ipynb)

## 12.1. Estratégias de Otimização de Hiperparâmetros

### 12.1.1. Conceito de Hiperparâmetros

&emsp;&emsp;Hiperparâmetros são variáveis externas ao processo de treinamento que controlam a configuração do modelo, como número de camadas, tamanho do *batch* (lote), taxa de aprendizado, funções de ativação e regularização. Ao contrário dos parâmetros internos (como pesos da rede), eles não são ajustados automaticamente, o que exige estratégias de busca e, consequentemente, o trabalho que foi desenvolvido nesse relatório.

### 12.1.2. Métodos de Busca

Foram aplicadas duas abordagens distintas de otimização:

- **Random Search:** exploração estocástica de combinações, com 20 trials.
- **Bayesian Optimization:** seleção guiada por histórico de resultados, com 15 trials.

&emsp;&emsp;Ambas as abordagens foram implementadas com **KerasTuner**, utilizando um tuner customizado para incluir `batch_size` no espaço de busca.

&emsp;&emsp;O objetivo da otimização foi maximizar a métrica **`val_AUC_PR` (Área sob a Curva Precision–Recall no conjunto de validação)**, mais adequada para bases altamente desbalanceadas, como o caso das ARTs.

&emsp;&emsp;Vale destacar que o dataset contém cerca de 1.550.319 amostras totais, com apenas 319 fraudes (≈0,0206%). O baseline aleatório esperado para AP seria 0.0002058, enquanto o modelo final atingiu 0.1583, ou seja, várias ordens de magnitude acima do acaso. Isso confirma que há sinal relevante nos dados, mas também reforça a dificuldade de obter recall elevado.

## 12.2. Hiperparâmetros Testados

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

## 12.3. Análise de Impacto dos Hiperparâmetros

### 12.3.1. Random Search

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

### 12.3.2. Bayesian Optimization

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

### 12.3.3. Comparação

<div align="center">
<p><b>Tabela 13</b> - Comparação entre Otimizações</p>
  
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

## 12.4. Modelo Final Otimizado

&emsp;&emsp;Apesar dos ganhos observados, a decisão da equipe é seguir com o baseline MLP para a última sprint, buscando ainda aprimorá-lo antes da entrega final. Essa escolha se fundamenta em alguns fatores no momento:

- O aumento em `val_AUC_PR` não se traduziu em recall operacional suficiente para justificar a substituição imediata. O recall continua baixo (<~0.13), métrica crítica no processo de fiscalização.
- Os modelos otimizados ainda requerem validação mais robusta (múltiplas execuções, intervalos de confiança) e testes adicionais de thresholding e balanceamento.
- O baseline MLP fornece as melhores métricas naquilo que consideramos o mais importante para o nosso cenário (precision e ROC AUC) em comparação aos modelos otimizados.

### 12.4.1. Resultados Gráficos do Baseline

&emsp;&emsp;Para complementar a análise quantitativa do modelo baseline MLP, apresentamos a seguir os principais gráficos de desempenho obtidos no processo de treinamento e avaliação. Esses resultados visuais permitem compreender melhor como o modelo se comporta em termos de aprendizado, separação de classes e trade-offs entre precisão e recall.

<div align="center">
  <p><b>Figura 48</b> - Histórico de Treino baseline MLP</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758911378/Captura_de_tela_2025-09-26_152111_hotbxj.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

&emsp;&emsp;O gráfico mostra a evolução da *loss* ao longo das épocas para os conjuntos de treino e validação. Observa-se uma rápida queda inicial, estabilizando em valores baixos após a 10ª época. Não há sinais evidentes de *overfitting*, visto que as curvas de treino e validação permanecem próximas. Isso indica que o modelo conseguiu generalizar razoavelmente bem para dados não vistos, embora a melhora em *loss* não se traduza em ganhos significativos de recall.

<br>

<div align="center">
  <p><b>Figura 49</b> - Curva ROC baseline MLP</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758911388/Captura_de_tela_2025-09-26_152117_opm6ew.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

&emsp;&emsp;A curva ROC avalia a capacidade do modelo em distinguir fraudes de não-fraudes em diferentes *thresholds*. O baseline alcançou um **AUC-ROC de 0.8331**, valor considerado bom. Isso confirma que o modelo consegue ordenar os exemplos de forma informativa (fraudes tendem a ter *scores* mais altos que não-fraudes). No entanto, a ROC não reflete o impacto do desbalanceamento extremo, já que mesmo um bom AUC pode corresponder a baixo recall operacional.

<br>

<div align="center">
  <p><b>Figura 50</b> - Curva Precision–Recall baseline MLP</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758911389/Captura_de_tela_2025-09-26_152131_m2i45n.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

&emsp;&emsp;A curva PR é mais adequada para avaliar bases altamente desbalanceadas. Apesar do **AP (área sob a curva)** ser 0.1583, várias ordens de magnitude acima do acaso (0.0002), nota-se que a precisão cai abruptamente conforme tentamos aumentar o recall. Em termos práticos, isso significa que o modelo só consegue ser preciso quando emite pouquíssimos alertas, sacrificando drasticamente a cobertura de fraudes.

<br>

<div align="center">
  <p><b>Figura 51</b> - Matriz de Confusão baseline MLP</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1758911389/Captura_de_tela_2025-09-26_152146_ybw74e.png" width="400px">
  
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

&emsp;&emsp;A matriz de confusão deixa claro o grande desbalanceamento da base: o modelo acerta quase todos os casos negativos (1.554.251), mas detecta apenas **41 fraudes de 319**, resultando em recall de 12,85%. Embora a precisão seja alta (82%), o número de falsos negativos (278 fraudes não detectadas) é muito elevado, comprometendo a efetividade do sistema em fiscalização real.
  
## 12.5. Explicação dos Hiperparâmetros Finais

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

## 12.6. Conclusão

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

# 13. Design System

## 13.1 Introdução
&emsp;&emsp;O Design System tem como objetivo garantir **consistência visual, clareza e usabilidade** em todas as interfaces do projeto do CREA-SP. Ele define regras de identidade visual, componentes reutilizáveis e diretrizes de layout, tornando a aplicação mais eficiente para os analistas de fraude que utilizarão a plataforma para verificar inconformidades em ARTs.

## 13.2 Identidade Visual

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

## 13.3 Componentes Principais
- **Botões**: primário, secundário, hover, selecionado, desabilitado.  
- **Inputs**: campos de texto e upload de arquivos (PDF, imagem).  
- **Cards**: upload e indicadores de dashboard.  
- **Navegação**: header, topbar e menu lateral.  
- **Feedbacks**: mensagens de sucesso, erro e aviso com cores e ícones específicos.  

## 13.4 Layout e Grid
- **Grid base**: 12 colunas.  
- **Espaçamentos**: margens de 16px e paddings internos de 16px a 24px.  
- **Responsividade**:  
  - Desktop → grid de cards lado a lado.  
  - Tablet → 2 colunas.  
  - Mobile → colunas empilhadas, botões em largura total.  

## 13.5 Aplicação Prática

### Tela Home
<div align="center">
  <p><b>Figura 52</b> - Página Home</p>
  <img src="https://res.cloudinary.com/dp4liildh/image/upload/v1758829424/Captura_de_tela_2025-09-25_164253_eo81o3.png">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

### Tela Consultar ART
<div align="center">
  <p><b>Figura 53</b> - Página Consultar ART</p>
  <img src="https://res.cloudinary.com/dp4liildh/image/upload/v1758829792/Captura_de_tela_2025-09-25_164934_yyz8jc.png">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

## 13.6 Conclusão
&emsp;&emsp;O Design System garante padronização visual e praticidade, facilitando a navegação dos analistas de fraude do CREA-SP. Além disso, reforça a confiabilidade da ferramenta ao oferecer uma experiência consistente e alinhada ao Material Design do Google.


# 14. Heurísticas de Nielsen

## 14.1 Introdução
&emsp;&emsp; Esta seção apresenta a avaliação de usabilidade do sistema com base em três heurísticas de Nielsen: Visibilidade do Status do Sistema, Consistência e Padrões e Prevenção de Erros. O objetivo é verificar a adequação às diretrizes propostas, identificando riscos e oportunidades de melhoria rápida (quick wins), considerando os elementos já implementados no projeto do CREA-SP.

## 14.2 Avaliação das Heurísticas
### 14.2.1 Visibilidade do Status do Sistema 
&emsp;&emsp;A plataforma oferece feedback em até 500ms, com botões exibindo estados da plataforma (“Entrando…”, “Cadastrando…”), skeleton screens no carregamento de dashboards e tabelas, além de mensagens em formato de toast ou banner para sucesso, erro e processamento longo. Isso mantém o usuário informado sobre cada ação.

<div align="center">
  <p><b>Figura 54</b> - Mensagens de processamento</p>
  <img src="https://res.cloudinary.com/ddyjqty9s/image/upload/v1758909171/ntitled-2_x4u1aa.png">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

<div align="center">
<p><b>Figura 55</b> - Mensagens de sucesso</p>
  <img src="https://res.cloudinary.com/ddyjqty9s/image/upload/v1758909171/Untitled-3_mgwxzh.png">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

### 14.2.2 Consistência e Padrões 
&emsp;&emsp;Há padronização terminológica (“Consultar ART”), uso consistente de botões no estilo azul CREA com cantos arredondados e ícone + texto, tipografia e espaçamentos homogêneos em todos os componentes. Os ícones seguem exclusivamente a biblioteca Lucide, e elementos-chave, como o botão “Sair” e a barra de busca, mantêm posição fixa, garantindo previsibilidade.

<div align="center">
  <p><b>Figura 56</b> - Padronização dos botões</p>
  <img src="https://res.cloudinary.com/ddyjqty9s/image/upload/v1758909171/Untitled-5_scjbsc.png">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

### 14.2.3 Prevenção de Erros
&emsp;&emsp;A plataforma valida emails e senhas com no mínimo 6 caracteres antes do envio. Ações críticas são confirmadas com modais, campos de Cidade, UF e GRE utilizam autocomplete ou listas suspensas para evitar digitação incorreta, e uploads são restritos a PDF, JPG e PNG, com mensagens construtivas em caso de erro. Mensagens de correção são claras e orientam o usuário a ajustar rapidamente.

<div align="center">
  <p><b>Figura 57</b> - Notificação de erro</p>
  <img src="https://res.cloudinary.com/ddyjqty9s/image/upload/v1758909172/Untitled-2_x67hdr.png">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

<div align="center">
  <p><b>Figura 58</b> - Mensagem de validação ao e-mail</p>
  <img src="https://res.cloudinary.com/ddyjqty9s/image/upload/v1758909171/Untitled-4_bxmizd.png">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

## 14.3 Conclusão
&emsp;&emsp;As três heurísticas escolhidas pelo grupo foram atendidas por inteiro. A plataforma inclui o feedback imediato, padronização visual e textual e prevenção de erros, o que mantém as interfaces claras, previsíveis e menos suscetível a falhas.

<br>

# 15. Explicabilidade

## 15.1 Introdução
&emsp;&emsp;Nesta seção, o grupo mostra a relevância da explicabilidade em modelos de machine learning usados para identificar fraudes em ARTs. Essa característica é muito importante para que usuários, analistas e outros envolvidos entendam os critérios adotados pelo sistema, o que eleva a confiança na ferramenta e ajuda a detectar possíveis vieses ou erros.

## 15.2 Técnicas Utilizadas
Adotamos várias técnicas de interpretabilidade, incluindo:
•⁠  ⁠Análise de Importância de Variáveis: Avaliação do impacto de cada atributo na previsão final.
•⁠  ⁠LIME (Local Interpretable Model-agnostic Explanations): Criação de explicações locais que mostram como cada variável afeta a decisão em casos específicos.
•⁠  ⁠SHAP (SHapley Additive Explanations): Abordagem baseada na teoria dos jogos que mede a contribuição de cada feature para uma predição individual.
•⁠  ⁠Visualizações Interativas: Gráficos e diagramas que mostram a influência dos atributos, tornando os resultados mais acessíveis ao usuário final.

## 15.3 Aplicação no Projeto CREA-SP
No projeto, as técnicas de explicabilidade foram adicionadas na interface de front-end, permitindo que operadores e gestores do CREA-SP possam:
•⁠  ⁠Visualizar de maneira clara o papel de cada variável na classificação de uma ART.
•⁠  ⁠Entender os motivos por trás de um alerta de possível fraude.
•⁠  ⁠Realizar análises comparativas e identificar áreas para aprimorar o modelo, promovendo melhorias contínuas na acurácia e na transparência das predições.

## 15.4 Conclusão
&emsp;&emsp;A adição destes tópicos reforça a imagem e confiabilidade da plataforma, melhorando a comunicação dos resultados e permitindo ajustes no modelo e na estratégia de fiscalização. Essa ajuda na tomada de decisões que ficam mais informadas e eficientes, alinhadas aos objetivos do projeto e do CREA-SP

<br>

# 16. Análise Financeira

## 16.1 Contexto e Objetivo da Análise
&emsp;&emsp;O CREA-SP (Conselho Regional de Engenharia e Agronomia de São Paulo) enfrenta o desafio de fraudes em Anotações de Responsabilidade Técnica (ARTs), registros que atestam a responsabilidade técnica em obras e serviços. Fraudes nesse contexto prejudicam a credibilidade do sistema de fiscalização e podem acarretar riscos à sociedade. Nessse sentido, o projeto de Detecção de Fraudes em ARTs possui como objetivo aplicar técnicas de inteligência artificial na identificação automática de ARTs fraudulentas, a fim de aumentar a integridade e transparência dos registros. 

&emsp;&emsp;Assim sendo, Esta análise financeira tem como fim avaliar de forma abrangente os custos envolvidos, os possíveis ganhos diretos e indiretos, o retorno sobre investimento (ROI), o prazo de payback (retorno do investimento) e os principais riscos do projeto. Em suma, busca-se verificar se o investimento no sistema antifraude se justifica diante dos benefícios esperados e sob quais condições isto ocorre.

## 16.2 Levantamento de Custos
&emsp;&emsp;Os principais custos do projeto foram levantados considerando a fase de desenvolvimento (10 semanas) e a operação contínua, bem como o custo de oportunidade associado. Incluem-se:

### 16.2.1 Custos de implementação técnica
&emsp;&emsp;Foram alocadas aproximadamente 900 horas de desenvolvimento (6 desenvolvedores plenos dedicados 15h/semana cada, ao longo de 10 semanas). Com um custo médio de ~R$80/hora, isso representa cerca de R$72.000 em esforço de desenvolvimento. Além disso, há o custo de infraestrutura em nuvem durante o período de desenvolvimento (aprox. 2,5 meses) estimado em ~R$2.500 (considerando ~R$1.000/mês). Esses valores abrangem atividades de codificação, testes iniciais, reuniões de equipe e implementação do modelo de detecção de fraudes. Recursos computacionais para treinamento do modelo (como instâncias de GPU na nuvem, se necessárias) também estão incluídos nesse montante de infraestrutura. É importante ressaltar que os valores de referência foram estimados com base no contexto das práticas de mercado brasileiras para remuneração de desenvolvedores, bem como nos gastos com infraestrutura vigenentes na realização deste projeto.

### 16.2.2 Custos operacionais (suporte e manutenção)
&emsp;&emsp;Após a entrega, o sistema requer infraestrutura contínua e suporte. A despesa com nuvem para manter o modelo em produção gira em torno de R$1.000 mensais (≈ R$12.000 anuais) - considerando-se o gasto mensal de USD 200,00 com Google Cloud. Além disso, será necessário suporte técnico, correções e retraining periódico do modelo para adaptá-lo a novos padrões de fraude. É recomendável prever custos de manutenção anuais equivalentes a cerca de 10–20% do investimento inicial em desenvolvimento【1. Isso corresponde a aproximadamente R$7.000–14.000 por ano em atividades de manutenção (ajustes no modelo, atualização de dados, atendimento a mudanças no sistema etc.). Esses custos garantem que a solução mantenha acurácia e acompanhe a evolução das táticas de fraude, conforme práticas recomendadas (modelos de IA exigem monitoramento e atualização contínuos para manter desempenho). Também devem ser considerados eventuais custos de suporte ao usuário (equipe do CREA-SP que irá operar/verificar os alertas), treinamento da equipe interna para uso da nova ferramenta e eventuais auditorias de segurança ou conformidade, embora estes sejam de menor impacto financeiro direto.

### 16.2.3 Custo de oportunidade
&emsp;&emsp;Ao priorizar este projeto, o CREA-SP possivelmente deixou de alocar recursos (horas da equipe de TI e orçamento) em outras iniciativas durante as 10 semanas de acompanhamento do desenvolvimento do projeto. Isso pode ter adiado a implementação de funcionalidades ou projetos alternativos que também trariam benefícios à instituição. Embora difícil de quantificar, o custo de oportunidade significa que os ~R$74.500 investidos (desenvolvimento + infraestrutura de dev) e a capacidade de 6 desenvolvedores não puderam ser usados em, por exemplo, melhorias em outros sistemas corporativos, digitalização de processos distintos ou novas features para associados, durante o período. Esse “custo invisível” deve ser reconhecido: se outro projeto poderia gerar valor, houve uma troca em prol do sistema antifraude. No entanto, assumimos que a decisão de focar neste projeto se baseou na maior relevância estratégica de combater fraudes nas ARTs, dado seu impacto potencial em confiança e conformidade.

## 16.3 Estimativa de Impacto Positivo em Métricas de Negócio
&emsp;&emsp;A implementação do sistema de detecção de fraudes traz benefícios diretos nas operações e na qualidade dos serviços do CREA-SP, refletindo-se em métricas de desempenho do negócio. Destacam-se:

### 16.3.1 Maior eficiência e cobertura
&emsp;&emsp;O uso de IA permite analisar as, aproximadamente, 150.000 ARTs recebidas por mês automaticamente, algo inviável manualmente. Cada ART passa a ser verificada pelo modelo em busca de indícios de fraude, ampliando drasticamente o alcance da fiscalização. Isso aumenta a probabilidade de identificar irregularidades em todo o universo de registros, em vez de depender apenas de denúncias ou amostragens manuais esporádicas. Em termos de produtividade, o processo de verificação de fraudes torna-se muito mais ágil – potencialmente em tempo real ou quase imediato, conforme os ARTs são registrados – evitando atrasos e gargalos na detecção.

### 16.3.2 Economia de tempo e recursos humanos
&emsp;&emsp;Com o sistema filtrando os casos suspeitos, a equipe de fiscalização pode concentrar sua atenção em um volume muito menor de ocorrências sinalizadas. Tendo como base o volume de fraudes indicadas frente ao montante de ARTs na base, bem como na acurácia do modelo atualmente utilizado, estima-se que apenas cerca de 0,0067% das ARTs (aproximadamente 10 por mês) seriam marcadas como possivelmente fraudulentas pelo modelo, considerando sua taxa de precisão. Ou seja, de 150 mil registros, apenas uma dezena necessitaria de verificação humana aprofundada, reduzindo drasticamente o esforço manual comparado a revisar documentos aleatoriamente. Isso economiza horas de trabalho dos analistas e inspetores, que podem ser redirecionadas a outras atividades estratégicas. Conforme estudos, a diminuição de falsos positivos (alertas incorretos) alivia as revisões manuais desnecessárias e poupa tempo e dinheiro. Na prática, o modelo apresenta precisão ~62,9%, significando que a maioria dos alertas serão de fato fraudes reais (cerca de 6 acertos em 10 alertas, no cenário atual). Essa taxa de acerto relativamente alta minimiza retrabalho com investigações inválidas, aumentando a eficiência do processo de compliance.

### 16.3.3 Aumento da efetividade na detecção (qualidade da fiscalização)
&emsp;&emsp;A principal métrica de sucesso do projeto é a taxa de detecção de fraudes (recall) que o modelo atinge. Atualmente, o melhor modelo (uma rede neural MLP implementada em Keras) obteve um recall em torno de 19,1%, ou seja, identifica aproximadamente 1 em cada 5 fraudes existentes. Embora esse número ainda indique que muitas fraudes podem passar sem detecção automática, representa uma melhora substancial frente à situação anterior, em que a detecção dependia de métodos tradicionais e possivelmente identificava uma parcela menor (talvez apenas casos flagrantes ou denunciados). Em termos absolutos, com ~30 fraudes reais ocorrendo por mês, o sistema tende a identificar cerca de 5 a 6 fraudes mensais que podem ser imediatamente tratadas. Esse aumento na quantidade de fraudes corretamente identificadas eleva a qualidade da fiscalização do CREA-SP, traduzindo-se em menos infrações impunes. Além disso, ao reduzir erros de omissão (fraudes que antes não seriam percebidas) e fazê-lo de forma consistente, o modelo contribui para métricas de conformidade: mais infratores sendo responsabilizados significa um maior percentual de cumprimento das regras profissionais.

### 16.3.4 Consistência e redução de erros humanos
&emsp;&emsp;O uso de um modelo automatizado traz uniformidade à detecção – as mesmas regras e padrões (derivados dos dados) são aplicados a todos os registros, eliminando vieses ou falhas humanas ocasionais na análise. Isso reduz erros humanos tanto do tipo falso negativo (deixar de punir uma fraude) quanto do tipo falso positivo (suspeitar injustamente de um registro legítimo). Vale ressaltar que, com precisão ~62,9%, haverá alguns falsos alarmes (cerca de 3 a 4 por mês, dado ~9-10 alertas gerados para captar ~6 fraudes reais). Contudo, esse nível de falso positivo é bastante gerenciável – representa apenas ~0,0027% de todos os registros – e é compensado pelos ganhos em detecção. Conforme apontado em estudos, minimizar falsos positivos reduz atritos e retrabalhos, otimizando o fluxo operacional. Assim, o trade-off atual entre recall e precisão foi calibrado para manter a carga de trabalho adicional baixa, o que melhora a razão esforço/resultado para a equipe de analistas do CREA-SP. Em suma, a acurácia do modelo nas métricas atuais (F1-score ~29%) indica espaço para melhorias, mas já proporciona um processo mais confiável e padronizado do que a inspeção manual isolada.

### 16.3.5 Melhoria na conformidade e desempenho institucional
&emsp;&emsp;Detectar fraudes de forma mais assertiva impacta positivamente indicadores institucionais, como o percentual de ARTs regulares no sistema. Cada fraude eliminada do registro contribui para que os dados do CREA-SP reflitam com maior fidelidade a realidade (ou seja, que as ARTs cadastradas correspondam de fato a responsabilidades técnicas legítimas). Isso melhora a conformidade regulatória da instituição e pode ser medido pelo aumento na proporção de registros em conformidade vs. total de registros. Adicionalmente, tempos de resposta menores para identificar e punir fraudes (que antes poderiam demorar meses ou nem ocorrer) elevam a eficácia operacional do Conselho. Internamente, a adoção de IA em um processo-chave é também um indicador de inovação e eficiência no uso de tecnologia pública, algo que pode ser acompanhado em relatórios de gestão.

## 16.4 Projeção de Ganhos Diretos e Indiretos
Com base nas métricas atuais e informações do projeto, é possível estimar os ganhos financeiros diretos advindos da detecção das fraudes, bem como identificar benefícios indiretos e qualitativos importantes para o CREA-SP:

### 16.4.1 Ganho financeiro direto (multas aplicadas) 
&emsp;&emsp;Dado o volume mensal de aproximadamente 150.000 ARTs e uma taxa real de fraudes estimada em 0,0205% (cerca de 30 fraudes por mês), podemos calcular o retorno financeiro em forma de multas. No cenário atual (modelo MLP com ~19% de recall), estima-se que ~6 fraudes por mês sejam detectadas automaticamente. Considerando que cada fraude corretamente identificada resulta numa multa média de ~R$1.650 (variando de R$800 a R$2.500 conforme a gravidade), isso equivale a aproximadamente R$9.900 por mês em multas recolhidas graças ao sistema. Em base anual, esse montante seria da ordem de R$118.000/ano em receitas de multas que, sem o projeto, possivelmente não seriam arrecadadas (pois as fraudes poderiam passar despercebidas). Esse é um benefício financeiro diretamente quantificável: o Conselho converte a eficácia do modelo em aumento de receita por meio das penalidades aos fraudadores. Além disso, ao punir fraudes detectadas, o CREA-SP também previne perdas financeiras indiretas – por exemplo, fraudes podem envolver sonegação de taxas de ART ou outros prejuízos, que agora são em parte recuperados.

### 16.4.2 Benefícios indiretos (eficiência, reputação e impacto social)
Para além do valor monetário das multas, o projeto entrega uma série of ganhos intangíveis, porém altamente relevantes, para o CREA-SP e seus stakeholders:

&emsp;&emsp;**Reputação institucional e confiança:** A capacidade de identificar e atuar sobre fraudes demonstra compromisso do CREA-SP com a ética e a qualidade dos serviços prestados. Isso reforça a imagem da instituição perante os engenheiros, empresas e sociedade, construindo credibilidade e confiança no sistema profissional. Organizações que implementam fortes mecanismos antifraude protegem não apenas seus ativos financeiros, mas também salvaguardam sua reputação e asseguram conformidade com leis e normas 【2】. No longo prazo, um Conselho visto como ativo no combate a fraudes terá maior respeito dos profissionais registrados e do público, fortalecendo o capital institucional.

&emsp;&emsp;**Transparência e prestação de contas:** O projeto aumenta a transparência nos processos do Conselho. Com um relatório de avaliação de modelos e matrizes de risco documentados, bem como detecções de fraude registradas, o CREA-SP passa a dispor de dados concretos sobre a fiscalização das ARTs. Essa transparência facilita a prestação de contas para órgãos de controle e sociedade, mostrando quantas fraudes foram identificadas e tratadas. Cumprir com rigor a função de fiscalizar o exercício profissional atende às expectativas legais e públicas, reduzindo riscos de omissão e possíveis penalidades regulatórias. De fato, melhorar a conformidade regulatória e fortalecer a confiança do público traz benefícios de longo prazo inestimáveis para a posição institucional do Conselho.

&emsp;&emsp;**Impacto social e segurança pública:** A detecção de fraudes em ARTs traz reflexos positivos à sociedade. ARTs fraudulentas podem encobrir obras feitas por pessoas não habilitadas ou sem a devida responsabilidade técnica, gerando riscos à segurança (por exemplo, construções irregulares sujeitas a falhas). Ao eliminar esses registros fraudulentos, o CREA-SP protege a sociedade de potenciais acidentes, garantindo que somente profissionais qualificados assinem projetos e obras. Há, portanto, um ganho social importante: maior garantia de qualidade e segurança nas atividades técnicas, alinhado à missão pública do Conselho. Esse benefício é difícil de mensurar financeiramente, mas envolve evitar custos sociais elevados (colapso de estruturas, vistorias emergenciais, etc.) e preservar vidas e patrimônios.

&emsp;&emsp;**Efeito desestimulativo:** A implementação visível de um sistema inteligente de detecção tem também o efeito de desencorajar novas fraudes. Saber que há um filtro automatizado rigoroso pode inibir profissionais ou terceiros mal-intencionados de tentar burlar o sistema de ARTs, por medo de serem pegos e punidos. Com o tempo, isso pode levar a uma redução na taxa real de fraudes (% de ARTs fraudulentas), aumentando ainda mais a proporção de registros legítimos. Ainda que, paradoxalmente, menos fraudes signifique menos multas (redução de um ganho financeiro), essa é uma evolução positiva pois indica maior adesão espontânea às normas – objetivo fim da ação do CREA. Em outras palavras, o retorno qualitativo de promover uma cultura de integridade profissional supera em valor o montante de multas que deixariam de ser necessárias.

&emsp;&emsp;**Aprendizado organizacional e melhorias de processo:** Os resultados do modelo (tanto as fraudes identificadas quanto eventuais falsos positivos ou negativos) fornecem insights valiosos sobre vulnerabilidades e padrões de fraude. Por exemplo, se muitas fraudes envolvem determinado tipo de projeto ou região, o CREA-SP pode direcionar campanhas educativas ou auditorias focadas nesses pontos. O projeto, portanto, retroalimenta a gestão com informações para aprimorar processos e regulamentações. Internamente, a equipe envolvida pode desenvolver competências em Big Data, Machine Learning e análise de riscos, conhecimentos que podem ser aplicados em outras frentes no futuro – um benefício intangível em capital humano e inovação.

&emsp;&emsp;De maneira resumida, os ganhos diretos do projeto manifestam-se em receita de multas e economia de recursos, enquanto os ganhos indiretos elevam a performance institucional, a confiança dos usuários do sistema CREA-SP e o cumprimento de sua missão pública. Esses últimos, embora não quantificados em reais, são cruciais na avaliação de valor, pois fortalecem a posição do Conselho no longo prazo e contribuem para um ambiente profissional mais ético e seguro.

## 16.5 Cenários de Retorno
&emsp;&emsp;Para projetar o retorno do investimento, consideramos três cenários baseados na efetividade da solução e variáveis de contexto, que são: otimista, conservador (médio) e pessimista. Cada cenário reflete uma combinação de taxa de detecção de fraudes e consequentes ganhos financeiros, permitindo avaliar a sensibilidade do ROI a diferentes desempenhos do modelo e condições de uso:

### 16.5.1 Cenário Otimista (alta efetividade)
&emsp;&emsp;Supõe-se uma melhoria significativa na capacidade de detecção do sistema, seja por aperfeiçoamentos no modelo, maior disponibilidade de dados ou ajustes que aumentem o recall sem comprometer muito a precisão. Por exemplo, o modelo poderia identificar 30–50% das fraudes presentes. Nesse panorama, em vez de ~6 fraudes mensais, teríamos algo em torno de 9 a 15 fraudes detectadas por mês. Em termos financeiros, isso representaria R$14 mil a R$25 mil por mês em multas (tomando R$1.650 como média por fraude), ou ~R$180–300 mil por ano de retorno direto. Esse cenário maximista traria ganhos bastante elevados, acelerando o payback e ampliando o ROI. É plausível esperar, em uma situação assim, um ROI acima de 200% no primeiro ano – algo consistente com resultados observados em sistemas de IA bem-sucedidos em detecção de fraude, que frequentemente superam 200–300% de ROI anual. Além do aspecto financeiro, no cenário otimista o impacto institucional seria marcante: fraudes se tornariam exceção rara e o CREA-SP se consolidaria como referência em uso de IA na gestão pública.

### 16.5.2 Cenário Conservador (desempenho médio esperado)
&emsp;&emsp;Corresponde ao desempenho atual projetado do modelo MLP conforme desenvolvido e avaliado. Mantém-se o recall em torno de 19% e precisão ~63%, próximos aos resultados de teste obtidos. Assim, estima-se a detecção de ~6 fraudes por mês, gerando cerca de R$9.900/mês em multas, ou ~R$120 mil/ano. Esse pode ser considerado o cenário-base do projeto – nem especialmente favorável, nem desastroso, mas de acordo com as expectativas iniciais. Nele, o sistema cumpre seu propósito de identificar uma parcela das fraudes, embora longe do total. Os ganhos financeiros diretos, são significativos e tendem a cobrir o investimento inicial dentro de alguns meses (detalhado adiante na análise de payback). O ROI anual fica positivo, ainda que não tão espetacular quanto no cenário otimista. Além disso, mantêm-se os benefícios intangíveis já discutidos (reputação, etc.), que neste cenário médio já são suficientes para justificar a continuidade e aprimoramento do projeto. Assim, no caso conservador o projeto entrega o valor esperado, com retorno financeiro moderado e melhoria gradual dos indicadores de fraude.

### 16.5.3 Cenário Pessimista (baixa efetividade)
&emsp;&emsp;Considera-se a possibilidade de o modelo ter desempenho aquém do esperado ou enfrentar dificuldades na aplicação em produção. Poderia ocorrer, por exemplo, de o recall real ficar abaixo de 10% (detectando talvez apenas 2 ou 3 fraudes por mês), seja por limitações dos dados, mudança nos padrões de fraude (que tornam o modelo obsoleto) ou restrições na implementação. Nesse caso, os ganhos mensais seriam inferiores a R$5 mil (cerca de R$4.950/mês para 3 fraudes, ou ~R$60 mil/ano). Um retorno tão baixo retardaria muito o payback do investimento e poderia tornar o ROI anual inicial inferior a 100%, exigindo vários anos para recuperar o valor investido. Em termos práticos, esse cenário implicaria que o sistema flagra pouquíssimos casos, possivelmente não justificando plenamente os custos de manutenção e esforço dedicado. É um cenário de retorno mínimo, no qual o principal benefício talvez estivessem mais nos aspectos qualitativos (a mensagem de que o CREA-SP tentou inovar contra fraudes) do que em resultados concretos. Deve-se notar que mesmo nesse panorama pessimático, alguma redução de fraude ocorreria e lições seriam aprendidas, mas a viabilidade financeira ficaria em xeque. Esse cenário ressalta a importância de gerenciar riscos e ter planos de mitigação (como melhorar o modelo ou combinar técnicas) caso a efetividade inicial fique abaixo do necessário.

## 16.6 Indicadores Financeiros
&emsp;&emsp;Com os cenários traçados, podemos calcular os indicadores de retorno financeiro mais objetivos do projeto, em especial o payback e o ROI, em cada circunstância:

Payback (tempo de retorno do investimento): Este indicador estima em quanto tempo o ganho acumulado ultrapassa o custo inicial do projeto. Tendo como investimento inicial aproximado R$74.500 (desenvolvimento + infraestrutura de implantação), e considerando os fluxos de caixa positivos mensais (receita de multas menos custos operacionais):

### 16.6.1 Payback - Cenário Otimista
&emsp;&emsp;O payback ocorreria muito rapidamente, em torno de 3 a 4 meses de operação. Com ~R$15–25 mil mensais de retorno bruto e custos operacionais modestos (~R$1–2 mil/mês), o projeto poderia se pagar em menos de um trimestre. Isso significa recuperar o investimento inicial no mesmo exercício e já gerar excedente financeiro no primeiro ano.

### 16.6.2 Payback - Cenário Conservador
&emsp;&emsp;O payback seria atingido em aproximadamente 7 a 9 meses. Com ~R$10 mil mensais de multas e descontando-se custos mensais, o projeto recuperaria o investimento antes de completar um ano de uso – possivelmente por volta do 8º mês de operação. A partir desse ponto, os ganhos superariam os gastos, indicando sustentabilidade financeira. Este prazo de retorno inferior a 1 ano é um sinal positivo de viabilidade.

### 16.6.3 Payback - Cenário Pessimista
&emsp;&emsp;O payback se alongaria para cerca de 15 a 18 meses, possivelmente excedendo 1 ano. Com retornos mensais baixos (~R$5 mil) mal cobrindo as despesas operacionais, estima-se que seriam necessários mais de um ano e meio para recuperar o investimento inicial. Esse prazo elevado acende um alerta, pois significa imobilização de capital por muito tempo – o projeto somente se pagaria completamente no segundo ano de atividade, o que pode ser indesejável sob a ótica de investimento público.

&emsp;&emsp;ROI (Retorno sobre Investimento): Medido aqui como a razão entre o ganho líquido e o custo do projeto, indica a rentabilidade da iniciativa. Podemos avaliar o ROI aproximado no horizonte de 1 ano após implantação, em cada cenário:

### 16.6.4 Cenário Otimista
&emsp;&emsp;O ROI anual projetado excederia 200%. Ou seja, o retorno seria pelo menos duas vezes o valor investido já no primeiro ano completo. Em termos práticos, para cada R$1 investido, retornariam R$3 ou mais (incluindo o próprio R$1 inicial). Esse nível de ROI (200–300%+) alinha-se ao reportado por empresas que implementaram IA antifraude com sucesso, muitas das quais veem o investimento “se pagar” múltiplas vezes em 12 meses. Um ROI tão alto evidencia um forte sucesso econômico do projeto.

### 16.6.5 Cenário Conservador
&emsp;&emsp;O ROI em um ano ficaria em torno de 130–150%. Significa recuperar o investimento integral (100%) e obter um ganho adicional líquido de ~30–50% sobre ele. Por exemplo, investindo ~R$75 mil, o benefício líquido ao fim de um ano pode ser da ordem de R$20–40 mil além do payback. Em outras palavras, cada R$1 investido retornaria cerca de R$1,3–1,5. Esse ROI, embora mais modesto, ainda é positivo e superior a 1 ( >100% ), indicando que o projeto agrega valor financeiro ao CREA-SP no curto prazo. Vale lembrar que esse cálculo de ROI considera apenas ganhos diretos; se pudéssemos quantificar os ganhos indiretos, a atratividade seria ainda maior.

### 16.6.6 Cenário Pessimista
&emsp;&emsp;O ROI anual estimado seria inferior a 100%, na faixa de 50–80% talvez. Isso significa que após um ano o retorno acumulado não teria compensado todo o investimento – por exemplo, cada R$1 investido retornaria apenas R$0,5–0,8 nesse período inicial. Um ROI de 50% implica que somente metade do investimento foi recuperado em um ano. Embora o ROI pudesse melhorar em anos subsequentes (atingindo 100% em ~2 anos, conforme o payback previsto), esse resultado denota um desempenho abaixo do ideal. O projeto, nesse caso, teria uma rentabilidade baixa e dependeria de continuidade e melhorias para eventualmente justificar o investimento.

&emsp;&emsp;Em suma, pelos indicadores financeiros, o projeto mostra-se viável e atrativo nos cenários otimista e médio, com retorno do capital em menos de um ano e ROI anual expressivo. Mesmo no caso conservador básico, o investimento praticamente se paga no primeiro ano de operação, sugerindo que o risco financeiro é relativamente baixo diante do potencial de ganho. Apenas no cenário pessimista extremo é que o ROI ficaria aquém, ressaltando a importância de se trabalhar para evitar ou corrigir tal situação.

## 16.7 Pontos de Incerteza e Variáveis Críticas
&emsp;&emsp;Apesar das projeções promissoras, há diversas incertezas e fatores críticos que podem influenciar os resultados reais do projeto. É fundamental mapeá-los e acompanhá-los de perto:

### 16.7.1 Volume de ARTs e demanda real
&emsp;&emsp;As projeções assumem ~150.000 ARTs mensais de forma constante. No entanto, esse número pode variar com o tempo, seja por sazonalidade (p.ex., menos obras em certos meses) ou por conjuntura econômica (aquecimento ou retração no setor de engenharia). Menos ARTs significam menos oportunidades de fraudes (reduzindo o ganho potencial), enquanto um volume maior pode elevar tanto fraudes quanto custos de processamento. O modelo de custos deve ser flexível para diferentes volumes de dados

### 16.7.2 Taxa de fraude e comportamento dos fraudadores
&emsp;&emsp;A incidência real de fraudes (0,0205%) pode não ser fixa. Há incerteza se fraudadores continuarão agindo no mesmo ritmo ou padrão após a implantação do sistema. Dois efeitos opostos são possíveis: (a) Efeito desestimulador: a presença do detector pode reduzir as tentativas de fraude, baixando as ocorrências (ótimo para a conformidade, mas reduzindo multas arrecadadas); ou (b) Adaptação maliciosa: fraudadores podem mudar suas táticas para escapar do modelo (e.g., passando a fraudar atributos que o modelo atual não monitora). Este último exigiria ajustes constantes. Assim, o retorno do projeto dependerá de quão dinâmicos forem os fraudadores e de nossa capacidade de resposta. Monitorar novos tipos de fraude emergentes e atualizar o sistema rapidamente se fará de extrema importância.

### 16.7.3 Desempenho do modelo em produção
&emsp;&emsp;Há o risco de que o modelo não mantenha em produção a mesma performance observada nos testes, seja por diferenças nos dados reais, limitações de integração ou falta de atualização. O recall de ~19% pode cair se o modelo enfrentar dados não vistos ou mudança de conceitos ao longo do tempo. Além disso, métricas podem degradar sem manutenção: modelos de IA requerem retraining contínuo para se adaptar a novos padrões e manter acurácia. Se não houver investimento em atualizações (por exemplo, incorporando fraudes recém descobertas ao dataset de treinamento), a efetividade pode cair para níveis pessimistas. Essa variável crítica reforça a necessidade de suporte técnico constante e de uma reserva de recursos para melhorias evolutivas do algoritmo.

### 16.7.4 Qualidade e disponibilidade dos dados
&emsp;&emsp;O projeto depende de dados históricos de ARTs (e das identificadas como fraude) para treinar e refinar os modelos. Caso haja pouca disponibilidade de exemplos de fraude (o que já ocorre na base de dados), o modelo pode ficar limitado. Mudanças nos sistemas de registro de ART (p.ex., novos campos, novos tipos de ARTs ou mudança nas faixas de preço) também podem exigir recalibração. Se por algum motivo ocorrer falha na coleta de dados ou se os dados de entrada tiverem erros, isso afeta diretamente a performance. Dados limpos e atualizados são insumos críticos; a falta deles introduz incerteza nos resultados do modelo.

### 16.7.5 Taxas de falsos positivos e negativos
&emsp;&emsp;O balanço entre precision e recall é delicado. Uma taxa de falsos positivos mais alta que a prevista (precisão menor) poderia sobrecarregar a equipe com investigações desnecessárias e gerar insatisfação (profissionais sendo falsamente acusados, por exemplo). Isso afetaria a eficiência e possivelmente a aceitação do sistema internamente. Por outro lado, falsos negativos (fraudes não detectadas) em excesso reduzem o benefício esperado e podem minar a confiança no sistema (“o modelo não pega nada importante”). Encontrar e manter o ponto ótimo de calibração do modelo é um desafio contínuo. Qualquer alteração nesse equilíbrio impacta diretamente o ROI – mais falsos positivos aumentam custo operacional, mais falsos negativos diminuem receita de multas.

### 16.7.6 Engajamento da equipe e integração no processo
&emsp;&emsp;A eficácia real do projeto não depende só da tecnologia, mas também de como as pessoas e processos se ajustam a ela. Um risco é a resistência dos fiscais ou gestores em confiar nos alertas do modelo ou em ajustar seus workflows. Se os alertas do sistema forem ignorados ou subutilizados pela equipe (por falta de treinamento, preconceito contra IA, etc.), o retorno cai drasticamente. É crítico promover treinamento dos usuários finais, para que os casos sinalizados sejam devidamente investigados e resultem nas ações (multas, punições) esperadas.

&emsp;&emsp;Em face dessas incertezas, é importante que o projeto conte com uma matriz de riscos bem definida, já esboçada na documentação deste projeto, incluindo planos de mitigação (ex: realizar pilotos, ajustar parâmetros gradualmente, ter apoio da liderança do CREA-SP para mudanças de processo, etc.). A flexibilidade e a capacidade de adaptação serão essenciais para navegar por essas variáveis sem comprometer os resultados esperados.

## 16.8 Conclusões e Recomendações
&emsp;&emsp;Com base na análise, o projeto “Detecção de Fraudes em ARTs” do CREA-SP mostra-se, em geral, economicamente viável e estrategicamente válido. Sob expectativas conservadoras, o investimento inicial (~R$75 mil) tende a ser recuperado em menos de um ano de operação, graças às multas provenientes das fraudes detectadas. O ROI projetado é positivo mesmo em cenários medianos, indicando que os benefícios financeiros superam os custos em horizonte relativamente curto. Mais importante, os benefícios intangíveis  agregam um valor difícil de mensurar, mas extremamente relevante. Esses benefícios de longo prazo, ligados à conformidade regulatória e à confiança do público, têm valor inestimável e solidificam a posição do CREA como uma entidade ativa e moderna. Em suma, o investimento se justifica frente aos riscos identificados, pois mesmo considerando as incertezas, os potenciais ganhos (financeiros e não financeiros) fazem deste projeto um passo alinhado com a missão do CREA-SP e com as tendências de digitalização na gestão pública.
Para além dos fatores acima, por fins demonstrativos, abaixo se faz possível visualizar uma tabela que sintetiza os custos e os retornos estimados em cada cenário desta análise.


<div align="center">
<p><b>Tabela 14</b> - Tabela de Custos e Retornos da Análise Financeira</p>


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


<sup><b>Fonte:</b> Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

Assim sendo, para assegurar que o projeto alcance todo seu potencial de retorno e mitigar os pontos críticos, são recomendadas as seguintes ações e aprimoramentos contínuos:

&emsp;&emsp;**Investir na melhoria da performance do modelo:** O recall atual (~19%) embora útil, deixa espaço para evolução. Deve-se considerar novas iterações de modelagem para elevar a taxa de detecção – seja coletando mais dados de fraude (por exemplo, consolidando casos históricos de anos anteriores), seja experimentando algoritmos mais avançados (como ensembles, métodos de anomaly detection ou modelos de aprendizado não supervisionado que possam pegar padrões desconhecidos), ou ajustando o threshold de decisão visando capturar mais fraudes (mesmo que com algum aumento controlado de falsos positivos). A meta em médio prazo poderia ser dobrar o recall (30-40%) mantendo precisão aceitável, o que impulsionaria substancialmente o ROI no futuro. Também é válido acompanhar de perto as métricas de desempenho em produção e implementar um ciclo de melhoria contínua do modelo, alimentado pelos novos exemplos de fraude identificados (ou não identificados) a cada mês.

&emsp;&emsp;**Integração institucional e capacitação:** Para colher os benefícios esperados, é necessário integrar o uso do sistema antifraude aos processos do CREA-SP. Isso inclui treinar a equipe de fiscalização e gestão para interpretar os resultados do modelo e agir rapidamente. Protocolos claros devem ser definidos: o que fazer quando o sistema sinaliza uma ART suspeita? Idealmente, criar um fluxo de trabalho onde a notificação de fraude gera automaticamente um caso para averiguação formal, atribuído a um inspetor, com prazos e procedimentos padrão. A alta direção do Conselho deve apoiar explicitamente a iniciativa, reforçando a mensagem de confiança na tecnologia e exigindo seu uso efetivo. Realizar workshops de treinamento com os funcionários sobre o funcionamento básico da IA (por exemplo, explicando que a precisão não é 100% e como lidar com falsos alarmes) ajudará na adoção cultural da ferramenta. Quanto mais integrada e aceita a solução for, mais ela entregará resultado prático.

&emsp;&emsp;**Comunicação e transparência com stakeholders:** Divulgar, de forma apropriada, os resultados alcançados pelo projeto também é benéfico. Recomenda-se incluir nos relatórios anuais do CREA-SP indicadores de fraudes detectadas e prevenidas após a implementação do sistema, evidenciando a eficácia da medida. Isso presta contas à sociedade e aos profissionais, mostrando que as anuidades e esforços estão revertendo em melhorias concretas (maior lisura nas ARTs). Além disso, compartilhar o sucesso do projeto em fóruns profissionais ou com outros CREAs pelo país pode render troca de experiências e até parcerias (por exemplo, outros regionais adotando soluções semelhantes, aumentando a base de dados de fraudes conhecida nacionalmente). Tal comunicação também reforça a imagem positiva do CREA-SP como órgão inovador e comprometido com a integridade.

Finalizando, a análise indica que o projeto em questão tem um embasamento sólido e alinhado aos objetivos do CREA-SP. A relação custo-benefício tende a ser favorável, especialmente quando se contabiliza o valor intangível de aprimorar a governança e a confiança no conselho profissional. Com os devidos cuidados na implementação e pós-implementação – manutenção técnica, adesão da equipe, mitigação de riscos – o projeto tem tudo para gerar um impacto positivo duradouro, pagando-se financeiramente e deixando um legado de inovação e transparência. Em um mundo onde sistemas de IA antifraude vêm entregando retornos transformadores (ROI de centenas de por cento) e otimização operacional, o CREA-SP posiciona-se na vanguarda ao adotar essa solução. Recomenda-se, portanto, a continuidade e apoio integral a este projeto, complementado pelas melhorias sugeridas, de modo a maximizar o valor entregue à instituição e à sociedade.

# 18. Referências

CREA-SP – Conselho Regional de Engenharia e Agronomia de São Paulo. Disponível em: [link](https://www.creasp.org.br)  

CONFEA – Conselho Federal de Engenharia e Agronomia. Resolução nº 1137/2023. Disponível em: [link](https://normativos.confea.org.br)  

SEADE – Fundação Sistema Estadual de Análise de Dados. Disponível em: [link](https://www.seade.gov.br)  

Bishop, C. M. *Pattern Recognition and Machine Learning*. Springer, 2006.  

Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow*. O’Reilly Media, 2022.  

IBM. **What are large language models (LLMs)?** IBM Think Blog, *s.d.* Disponível em: [link](https://www.ibm.com/think/topics/large-language-models). Acesso em: 17 ago. 2025. ([IBM][1])

STANFORD CENTER FOR RESEARCH ON FOUNDATION MODELS. **On the Opportunities and Risks of Foundation Models.** 2021. Disponível em: [link](https://crfm.stanford.edu/assets/report.pdf). Acesso em: 17 ago. 2025. ([Stanford CRFM][2])

TESSERACT OCR. **Tesseract User Manual.** *tessdoc*, *s.d.* Disponível em: [link](https://tesseract-ocr.github.io/tessdoc/). Acesso em: 17 ago. 2025. ([Tesseract OCR][4])

TESSERACT OCR. **tesseract-ocr/tesseract** (repositório). GitHub, *s.d.* Disponível em: [link](https://github.com/tesseract-ocr/tesseract). Acesso em: 17 ago. 2025. ([GitHub][3])

MDN WEB DOCS. **Regular expressions — JavaScript Guide.** Mozilla, 2025. Disponível em: [link](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions). Acesso em: 17 ago. 2025. ([MDN Web Docs][5])

GOOGLE CLOUD. **BigQuery overview.** Documentação, 2025. Disponível em: [link](https://cloud.google.com/bigquery/docs/introduction). Acesso em: 17 ago. 2025. ([Google Cloud][7])

GOOGLE CLOUD. **BigQuery explained: overview of BigQuery’s architecture.** Blog, *s.d.* Disponível em: [link](https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview). Acesso em: 17 ago. 2025. ([Google Cloud][9])

GOOGLE CLOUD. **Google Cloud overview.** Documentação, 2025. Disponível em: [link](https://cloud.google.com/docs/overview/). Acesso em: 17 ago. 2025. ([Google Cloud][10])

GOOGLE CLOUD. **Vertex AI documentation.** Documentação, 2025. Disponível em: [link](https://cloud.google.com/vertex-ai/docs). Acesso em: 17 ago. 2025. ([Google Cloud][8])

GOOGLE CLOUD. **Overview of Generative AI on Vertex AI (Gemini).** Documentação, 2025. Disponível em: [link](https://cloud.google.com/vertex-ai/generative-ai/docs). Acesso em: 17 ago. 2025. ([Google Cloud][11])

INVESTOPEDIA. **PEST Analysis: Its Applications and Uses in Business.** Disponível em: [link](https://www.investopedia.com/terms/p/pest-analysis.asp). Acesso em: 9 set. 2025.
