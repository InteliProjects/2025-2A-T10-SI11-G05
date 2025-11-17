# Inteli – Instituto de Tecnologia e Liderança  
<p align="center">
  <a href="https://www.inteli.edu.br/">
    <img src="https://res.cloudinary.com/de8ca4say/image/upload/v1733257415/inteli_igd6f6.png"
         alt="Inteli - Instituto de Tecnologia e Liderança">
  </a>
</p>

<br>

# Detecção de Inconformidades em ARTs – CREA-SP  
**Grupo 5 - T-Friendz**

| LinkedIn dos Integrantes |
|----------------------|
| [Davi Motta](https://www.linkedin.com/in/davi-motta/) |
| [Enzo Boccia](https://www.linkedin.com/in/enzoboccia/) |
| [Keylla Oliveira](https://www.linkedin.com/in/keylla-oliveira1206/) |
| [Lucas Barbosa](https://www.linkedin.com/in/lucasdasilvabarbosa/) |
| [Luiza Santana](https://www.linkedin.com/in/luizarsantana/) |
| [Otto Lima](https://www.linkedin.com/in/otto-bernardo-coutinho-lima/) |

## 📖 Sobre o Projeto
O projeto tem como objetivo desenvolver uma solução preditiva, baseada em **inteligência artificial** e **Machine Learning**, para apoiar o **CREA-SP** na identificação automática de possíveis fraudes, irregularidades e comportamentos incompatíveis na emissão de **Anotações de Responsabilidade Técnica (ARTs)**.  
A proposta é criar uma ferramenta que torne o processo de fiscalização mais ágil, preciso e eficiente, reduzindo a dependência de processos manuais e denúncias externas.


## 📁 Estrutura do repositório

```text
├── .github/                     
│   └── PULL_REQUEST_TEMPLATE.md
├── assets/                      
│   └── readme.md
├── document/                    
│   ├── Apresentacoes/
│   │   ├── Apresentação Final/
│   │   ├── Apresentacao_sprint1_T-Friends.pdf
│   │   ├── Apresentacao_sprint2_T-Friends.pdf
│   │   ├── Apresentacao_sprint3_T-Friends.pdf
│   │   └── Apresentacao_sprint4_T-Friends.pdf
│   ├── Sprint 1/
│   ├── Sprint 2/
│   ├── Sprint 3/
│   ├── Sprint 4/
│   └── Sprint 5/
├── Notebooks/
│   ├── Extração ARTS – Sprint 1.ipynb
│   ├── Extração e Análise Processos – Sprint 1.ipynb
│   ├── Modelo – Sprint 2(ARTs e Processos).ipynb
│   ├── Modelo – Sprint 4.ipynb
│   ├── Modelo ARTS – Sprint 3.ipynb
│   └── Modelos Processos.ipynb
├── schemas/
│   ├── art_em_comum.bqschema.json
│   ├── arts_parquet.bqschema.json
│   └── dprocessos_merged.bqschema.json
├── sql/
│   ├── vw_arts_norm.sql
│   └── vw_processos_norm.sql
├── src/                                         
│   └── .gitkeep
├── .gitignore
├── LICENSE.md
├── README.md
└── requirements.txt
```               

## 🔧 Instalação e configuração

Para instruções de uso do projeto, veja o arquivo README.md na pasta Sprint 5


## 🚀 Entregas por sprint

| Sprint           | Artefatos                                                                                                                               |
| ---------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| **1 (ago/2025)** | Personas e Anti-Personas, Análise e Preparação de Dados, Canvas de Proposta de Valor e Matriz de Risco                                  |
| **2 (ago/2025)** | Modelo de Rede Neural, User Stories (Privacy by Design), Apresentação                                                                   |
| **3 (set/2025)** | Avaliação das Métricas (Otimização Primeira Rodada), Protótipo de Alta Fidelidade, Análise PESTEL e Business Model Canvas, Apresentação |
| **4 (set/2025)** | Front-End Funcional, Análise Financeira, Apresentação                                                                                   |
| **5 (out/2025)** | Disponibilização do Modelo, Front-End (versão final), Documentação Final, Apresentação Final                                            |

## 🗃 Histórico de versões

| Versão | Data     | Destaques                                                                                                                      |
| ------ | -------- | ------------------------------------------------------------------------------------------------------------------------------ |
| 0.1    | ago/2025 | Entrega da Sprint 1 com artefatos de entendimento e preparação do projeto                                                      |
| 0.2    | ago/2025 | Entrega da Sprint 2 com modelo inicial de rede neural, user stories e apresentação                                             |
| 0.3    | set/2025 | Entrega da Sprint 3 com avaliação de métricas, protótipo de alta fidelidade, análise estratégica (PESTEL e BMC) e apresentação |
| 0.4    | set/2025 | Entrega da Sprint 4 com front-end funcional, análise financeira e apresentação                                                 |
| 1.0    | out/2025 | Entrega do projeto: modelo disponibilizado, front-end finalizado, documentação completa e apresentação final              |

## 📄 Licença
*Desenvolvimento de Modelo Preditivo para identificar inconformidades e possíveis fraudes na emissão de ARTs para o CREA-SP by [Inteli](https://www.inteli.edu.br/), Projeto CREA-SP: [Davi Motta](https://www.linkedin.com/in/davi-motta/), [Enzo Boccia](https://www.linkedin.com/in/enzoboccia/), [Keylla Oliveira](https://www.linkedin.com/in/keylla-oliveira1206/), [Lucas Barbosa](https://www.linkedin.com/in/lucasdasilvabarbosa/), [Luiza Santana](https://www.linkedin.com/in/luizarsantana/), [Otto Lima](https://www.linkedin.com/in/otto-bernardo-coutinho-lima/) is licensed under* [Attribution 4.0 International (CC BY 4.0)](http://creativecommons.org/licenses/by/4.0/).

Distribuído sob a [LICENÇA MIT](./LICENSE.md).  
Projeto acadêmico – uso livre para fins educacionais, com atribuição obrigatória.

<br>

## 📚 Referências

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
