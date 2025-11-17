# Documentação da Sprint 1

## Sumário
- [1 Introdução Geral](#1-introdução)
- [2 Personas e Anti-Personas](#2-personas-e-anti-personas)
  - [2.1 Introdução](#21-introdução)
  - [2.X Conclusão](#22-conclusão)
- [3 Análise e Preparação de Dados](#3-análise-e-preparação-de-dados)
  - [3.1 Introdução](#31-introdução)
  - [3.X Conclusão](#32-conclusão)
- [4 Canvas de Proposta de Valor e Matriz de Risco](#4-canvas-de-proposta-de-valor-e-matriz-de-risco)
  - [4.1 Introdução](#41-introdução)
  - [4.X Conclusão](#42-conclusão)


## 1 Introdução

Nosso projeto busca criar uma solução que usa inteligência artificial e *deep learning* para ajudar o CREA-SP a identificar de forma automática possíveis fraudes, irregularidades ou comportamentos estranhos na emissão das Anotações de Responsabilidade Técnica (ARTs).  
A ideia é desenvolver uma ferramenta preditiva que facilite o trabalho do conselho, tornando a análise mais rápida e precisa.

Na Sprint 1, nosso foco foi entender o problema e organizar as bases do projeto para as próximas fases. Produzimos três entregas principais:

#### Personas e Anti-Personas
Criamos perfis que representam os usuários típicos da ferramenta e também os perfis de risco, como possíveis fraudadores. Isso foi feito com base em dados iniciais e algumas hipóteses, para guiar as escolhas de design, segurança e usabilidade do sistema.

#### Análise e Preparação de Dados
Fizemos uma análise inicial das bases de dados fornecidas, limpando inconsistências, padronizando informações e deixando tudo pronto para a etapa de modelagem preditiva.

#### Canvas de Proposta de Valor e Matriz de Risco
Estruturamos a proposta de valor do projeto, ou seja, como ele vai agregar valor ao CREA-SP.  
Também mapeamos os principais riscos envolvidos e pensamos em estratégias para evitá-los ou minimizá-los.

Essas entregas ajudaram a alinhar o time, unindo as visões das áreas de negócios, tecnologia e design.  
Agora, temos uma base sólida para avançar com clareza sobre o problema, quem vamos atender e os desafios técnicos que podem surgir.


## 2 Personas e Anti-Personas

### 2.1 Introdução
Personas são representações do cliente ideal de um projeto, criadas a partir de dados e pesquisas reais sobre seus comportamentos, necessidades, objetivos e frustrações. Funcionam como um arquétipo do público-alvo, conferindo um rosto e uma história aos dados demográficos, o que permite que as equipes de desenvolvimento, marketing e design tomem decisões mais empáticas e centradas no usuário. Em contrapartida, as antipersonas representam o perfil de usuário que o projeto não deve focar, ou seja, aquele para quem o produto ou serviço não se destina ou cujo comportamento pode ser prejudicial ao negócio. O impacto do uso combinado dessas ferramentas é profundo: elas proporcionam um foco claro, alinham a visão de toda a equipe e otimizam a alocação de recursos. Ao definir para quem o projeto se destina (persona) e para quem não se destina (antipersona), as empresas conseguem desenvolver soluções mais assertivas, personalizar a comunicação de forma eficaz e evitar desperdícios de tempo e investimento com públicos que não trarão retorno, resultando em um produto final mais coeso e com maiores chances de sucesso no mercado.

### 2.2 Personas

#### 2.2.1 Fiscal Sr.

<div align="center">
  <p><b>Figura 01 - Persona 1</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1755266829/persona_1_ras0k8.png" alt="Persona 1">
  <p>Autoria própria.</p>
</div>

##### Persona 1: Fiscal de ARTs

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

#### Persona 2: Gestora de Inovação e Estratégia

<div align="center">
  <p><b>Figura 02 - Persona 2</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1755265981/persona_2_hgnpfe.png" alt="Persona 2">
  <p>Autoria própria.</p>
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

#### Persona 3: Analista de Dados

<div align="center">
  <p><b>Figura 03 - Persona 3</b></p>
  <img src="https://res.cloudinary.com/dajxsyf98/image/upload/v1755265981/persona_3_tzazzn.png" alt="Persona 3">
  <p>Autoria própria.</p>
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

### 2.3 Antipersonas 

#### 2.3.1. Antipersona 1: A aposentada que empresta o nome

<div align="center">
  <p><b>Figura 04</b> - Márcia Laranjeiras Torres (Antipersona 1)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1755389286/Captura_de_tela_2025-08-16_203817_dtuka6.png" alt="Antipersona 1">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

&emsp;&emsp;Márcia é engenheira civil aposentada que, em busca de complementar sua renda, cede suas credenciais do CREA-SP a terceiros para emissão de ARTs. Não participa da execução das obras, tampouco verifica o conteúdo técnico dos documentos que assina digitalmente.  

Seu comportamento configura apropriação de atividade técnica, enquadrando-se nas irregularidades das Categorias **1** e **4** do CREA-SP.  

---

#### 2.3.2. Antipersona 2: A especialista fora de área

<div align="center">
  <p><b>Figura 05</b> - Patrícia Camaleão Souza (Antipersona 2)</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1755389295/Captura_de_tela_2025-08-16_203831_sm5n5r.png" alt="Antipersona 2">
  <sup>Fonte: Material produzido pelo Grupo T-Friends(2025)</sup>
</div>

<br>

&emsp;&emsp;Patrícia é engenheira de produção que aceita demandas de áreas fora de sua atribuição técnica, especialmente em construção civil, emitindo ARTs para agradar clientes e aumentar sua renda. Para contornar detecções, utiliza descrições genéricas e dados superficiais que mascaram a incompatibilidade. 

Enquadra-se nas Categorias **1** e **2**, explorando a ausência de validação cruzada entre o tipo de obra e a especialidade registrada do profissional.

---

#### 2.3.3. Antipersona 3: O gerador de ruído

<div align="center">
  <p><b>Figura 06</b> - Carlos Distratto Prado Antipersona 3</p>
  <img src="https://res.cloudinary.com/ds6aq9roo/image/upload/v1755389294/Captura_de_tela_2025-08-16_203914_hfgavl.png" alt="Antipersona 3">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

<br>

&emsp;&emsp;Carlos é engenheiro elétrico autônomo que não tem intenção de cometer fraude, mas cujos hábitos descuidados criam inconsistências e alarmes falsos. Acessa o sistema de múltiplos dispositivos, reaproveita arquivos antigos sem atenção a detalhes e, por distração, insere datas incorretas ou esquece de dar baixa em ARTs concluídas.  

Enquadra-se nas Categorias **3** e **4**, explorando involuntariamente a falta de validação automática de dados e a ausência de mecanismos preventivos para evitar falsos positivos.

---

#### 2.3.4 Matriz: Antipersona × Fragilidade × Categoria CREA × Solução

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

#### 2.3.5 Matriz: Antipersonas – Fragilidades e Ações Corretivas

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

### 2.X Conclusão
*(Espaço para preenchimento pelo responsável)*


## 3 Análise e Preparação de Dados

### Artefato de Análise e Preparação de Dados (EDA + Pré-processamento)

&emsp;Este artefato documenta, de forma objetiva, a etapa de Análise Exploratória de Dados (EDA) e o pré-processamento aplicados ao conjunto de ARTs e Processos (Autos de Infração) do projeto CREA. O objetivo é: (i) compreender a estrutura e a qualidade dos dados (estatísticas descritivas e visualizações); (ii) registrar problemas observados (dados não estruturados, formatos irregulares, valores ausentes, duplicidades); e (iii) descrever o pipeline de limpeza/normalização que produz um dataset pronto para modelagem (tabelas/views no BigQuery com deduplicação, normalização de chaves, datas/valores convertidos e categorias derivadas).

&emsp;Em alto nível, os PDFs são convertidos em texto (nativo ou via OCR), estruturados (via LLMs com fallback em regex), versionados no Google Cloud Storage e consolidados no BigQuery. A análise se apoia em consultas SQL e gráficos (séries temporais, composição por status, ABC por cidade, cobertura ART×Processo e motivos textuais frequentes), direcionando ajustes futuros (taxonomias, segunda passada de extração nos casos “desconhecidos”, e dashboards). Todo o trabalho desta sprint foi conduzido por **uma única pessoa**, o que acelera a entrega, mas pode introduzir vieses; a próxima sprint prevê revisão e refinamento.

### LLMs (Large Language Models)

&emsp;Modelos de linguagem de grande porte (**LLMs**) são modelos de IA treinados em grandes corpora textuais que compreendem e geram linguagem natural, geralmente baseados em arquiteturas do tipo *transformer*. Em cenários com PDFs heterogêneos, eles agilizam a  estruturação do texto bruto em JSON (campos-alvo) com mais robustez que um conjunto grande de regras fixas. No projeto, usamos LLMs para extrair de forma consistente números de autos/ARTs, leis, valores e campos semânticos, com temperatura 0 e resposta em JSON — e *fallback* para regex quando necessário. ([IBM][1], [Stanford CRFM][2])

### OCR com Tesseract

&emsp;OCR (Reconhecimento Óptico de Caracteres) converte imagens/PDFs scanneados em texto pesquisável. **Tesseract** é um motor OCR aberto, com suporte a dezenas de idiomas (incluindo PT-BR) e boa integração via API. No pipeline: PDFs nativos vão por `pdfminer.six`; PDFs imagem são rasterizados (`pdf2image`), pré-processados (binarização/denoising com OpenCV) e lidos pelo Tesseract (por+eng). Sem essa etapa, parte substantiva dos documentos permaneceria inacessível às consultas/LLMs. ([GitHub][3], [Tesseract OCR][4])

### Regex (expressões regulares) 

&emsp;Expressões regulares são padrões textuais para localizar/validar trechos (datas, CEPs, CPF, números de ART). Usamos regex como complemento/fallback: (i) validar campos que seguem formato estável; (ii) extrair informações em casos onde o LLM é desnecessário (custo) ou falhou; (iii) criar verificações rápidas de consistência. ([MDN Web Docs][5])

### Google Cloud (GCP)

&emsp;Google Cloud Platform é o ecossistema de nuvem do Google que reúne computação, armazenamento, dados e IA num mesmo perímetro de segurança e governança. Mantivemos notebooks (Vertex AI Workbench), arquivos (Cloud Storage), data warehouse (BigQuery) e IA (Vertex/Gemini) na mesma região (us-central1) para reduzir latência, simplificar IAM e concentrar custos — além de facilitar auditoria e reprocessamento. ([Google Cloud][6])

### BigQuery 

&emsp;O BigQuery é o data warehouse serverless do Google Cloud, otimizado para SQL em larga escala e integração nativa com GCS/BI. Ele centraliza as tabelas de ARTs (Parquet) e Processos (linhas extraídas), além de *views* canônicas (`vw_arts_norm`, `vw_processos_status`, `vw_art_processo`). Isso viabiliza EDA rápida (contagens, séries, ABC), materialização de datasets de modelagem e *dashboards* sem orquestrar infraestrutura. ([Google Cloud][7])

### Vertex AI / Gemini

&emsp;O Vertex AI é a plataforma unificada de ML do Google Cloud; nela consumimos modelos generativos (Gemini) e gerimos *endpoints* com faturamento/segurança do projeto. Usamos Gemini como fallback quando provedores GPT-compatíveis ficaram indisponíveis por créditos, preservando continuidade e governança (dados permanecem no perímetro GCP). ([Google Cloud][8])

## Problemas observados na extração e na análise (sintetizado)

* **Dados não estruturados/irregulares**: múltiplos layouts de PDF, carimbos, e trechos escaneados (OCR obrigatório).
* **Chaves não normalizadas**: números de ART com pontuação/máscara → criamos `numero_art_norm` (apenas dígitos) para *join*.
* **Datas/valores heterogêneos**: `dd/MM/yyyy`, `yyyy-MM-dd`, `yyyyMMdd`; valores `1.234,56` → `SAFE.PARSE_DATE` com múltiplos formatos e `SAFE_CAST` após normalizar pontuação.
* **Valores ausentes**: `DT_BAIXA` nula (ART aberta), `tipo_nulidade` vazio (status **Desconhecido** no processo).
* **Cobertura ART×Processo baixa**: milhões de ARTs vs. \~centenas de processos; é crucial distinguir “todas as ARTs” de “ARTs com processo” nas métricas.
* **Custo/estabilidade**: limites de créditos em provedores LLM → fallback Gemini; *notebook kernel* sob memória → processamento em lotes e flush periódico para BQ.

---

&emsp;Usamos LLMs porque os PDFs são irregulares e precisamos transformar texto livre em JSON robusto; quando o provedor GPT-compatível bateu no limite, Vertex/Gemini garantiu continuidade ao projeto. O BigQuery centralizou os dados e viabilizou as análises iniciais. A extração foi concluída; a análise está em andamento e seguirá na próxima sprint (normalização de atividades/status, cobertura e dashboards). Novamente, todo o trabalho foi conduzido por uma pessoa, portanto sujeito a vieses.

<br>

## 4 Canvas de Proposta de Valor e Matriz de Risco

### 4.1 Matriz de Riscos

&emsp;O objetivo da Matriz de riscos é identificar, avaliar e classificar as principais ameaças e oportunidades do projeto. No contexto do projeto com o CREA-SP, ela permite que o grupo dê atenção aos fatores que podem comprometer o desenvolvimento do projeto, ao mesmo tempo em que destaca situações que fortalecem a aprendizagem e aumentam o impacto positivo da iniciativa.  

&emsp;A matriz é estruturada em dois eixos: Probabilidade (ariando entre 10% e 90%) e Impacto (nível de consequência sobre o projeto e grupo, indo de Muito Baixo a Muito Alto). O cálculo de Probabilidade × Impacto (Risco Esperado – RE) ajuda o grupo a definir planos de ação para cada tópico.

### 4.1.1 Sprint 1

<div style="text-align: center;">
    <p>Imagem 2: Matriz de riscos</p>
    <img src="https://res.cloudinary.com/ddyjqty9s/image/upload/v1755384473/image_2025-08-16_195131899_xxbco5.png" alt="Matriz de risco">
    <p>Produzida pelos autores, 2025</p>
</div>

---

#### 4.1.2 Ameaças

##### 4.1.2.1 Falta de Conhecimento Técnico
- Descrição: A ausência de domínio completo sobre técnicas de *Deep Learning* e tratamento de dados, especialmente pela extração de informação a partir de documentos estruturados e não estruturados (como PDFs e textos livres), pode gerar atrasos e comprometer a eficiência da solução.  
- Plano de Ação: Realizar autoestudos, revisões com profesorres e fazer uso de constantes revisões.  
- Cálculo:  
  - Probabilidade: 70%  
  - Impacto: 4 (Alto)  
  - RE: 2.8  

##### 4.1.2.2 Inconsistências nos Dados
- Descrição: A heterogeneidade e o volume de informações, incluindo documentos não estruturados como citado anteriormente, podem prejudicar a confiabilidade do modelo, e gerar atrasos em tentativas de padronizações.  
- Plano de Ação: Implementar processos de limpeza, padronização e validação das bases de dados.  
- Cálculo:  
  - Probabilidade: 70%  
  - Impacto: 5 (Muito Alto)  
  - RE: 3.5  

##### 4.1.2.3 Problemas com Alinhamento Interno do Grupo
- Descrição: Conflitos de visão ou dificuldades de consenso podem comprometer o ritmo das entregas e a harmonia do grupo.  
- Plano de Ação: Seguir os combinados do grupo, e manter as reuniões de alinhamento diárias.
  
- Cálculo:  
  - Probabilidade: 50%  
  - Impacto: 4 (Alto)  
  - RE: 2.0  

##### 4.1.2.4 Grupo e Integrantes Sobrecarregados
- Descrição: Distribuição desigual de atividades pode sobrecarregar alguns membros, afetando a qualidade do trabalho e prazos de entrega.
- Plano de Ação: Balancear responsabilidades e acompanhar entregas ao longo das sprints, para entender disponibilidade de cada membro.  
- Cálculo:  
  - Probabilidade: 30%  
  - Impacto: 5 (Muito Alto)  
  - RE: 1.5  

##### 4.1.2.5 Necessidade de Reajustes e Retrabalho
- Descrição: Mudanças constantes de escopo ou falhas de definição, tanto por parte do cliente quanto do grupo, podem gerar retrabalho e perda de tempo.  
- Plano de Ação: Manter reuniões de atualizações diárias, para evitar desentendimentos, e realizar validações com o parceiro sempre que possível.  
- Cálculo:  
  - Probabilidade: 30%  
  - Impacto: 3 (Moderado)  
  - RE: 0.9  

##### 4.1.2.6 Dificuldade na Comunicação com o Parceiro
- Descrição: Falhas na interação com o CREA-SP podem atrasar a liberação de dados e gerar problemas com as entregas.  
- Plano de Ação: Se direcionar diretamente ao corpo docente do Inteli, para que estes facilitem a comunicação.  
- Cálculo:  
  - Probabilidade: 10%  
  - Impacto: 5 (Muito Alto)  
  - RE: 0.5  

---

#### 4.1.3 Oportunidades

##### 4.1.3.1 Melhoria na Gestão do Grupo e Tarefas
- Descrição: O projeto melhora a experiência em organização de tarefas e análise de riscos, aumentando a maturidade do grupo.  
- Probabilidade: 90%  
- Impacto: 2 (Baixo)  
- Classificação: Médio  

##### 4.1.3.2 Melhoria em Conhecimento Técnico
- Descrição: A utilização de técnicas avançadas e novas para os membros do grupo consolidam o aprendizado prático e amplia a capacidade de atuação em projetos futuros.  
- Probabilidade: 50%  
- Impacto: 3 (Moderado)  
- Classificação: Médio  

#### 4.1.3.3 Colaboração entre Grupos
- Descrição: A cooperação com outros grupos gera troca de aprendizado, acelera e melhora a qualidade das entregas.  
- Probabilidade: 30%  
- Impacto: 4 (Alto)  
- Classificação: Alto  

### 4..1.4 Conclusão
&emsp;Essa matriz apresenta de forma clara os principais riscos que exigem  monitoramento, como as inconsistências nos dados e a falta de conhecimento técnico, ao mesmo tempo em que mostra oportunidades estratégicas de aprendizado e colaboração. Assim, ela se consolida como um recurso de apoio para o grupo no gerenciamento do projeto junto ao CREA-SP.  

---
### 4.2 Canvas da Proposta de Valor

<div align="justify"> &emsp;&emsp;O Canvas da Proposta de Valor é um framework estratégico utilizado para alinhar as necessidades do cliente e a oferta de valor de um produto ou um serviço. Originado no contexto do Business Model Canvas, este modelo auxilia na estruturação visual e objetiva de dores, expectativas, soluções e ganhos, permitindo que equipes de desenvolvimento trabalhem tendo como foco o cliente, bem como suas dores, tarefas e ganhos esperados. No âmbito de metodologias ágeis, este canvas facilita a priorização de entregas, a comunicação entre áreas e a validação contínua das hipóteses do projeto, reduzindo riscos e aumentando a assertividade nas decisões. 

<div align="center">
  <p><b>Figura 07</b> - Framework Canvas da Proposta de Valor 3</p>
  <img src="https://res.cloudinary.com/dukgpgxwc/image/upload/v1755467535/VPC-Geral_k9s3xj.png" alt="Canvas da Proposta de Valor">
  <sup>Fonte: Material produzido pelo Grupo T-Friends (2025)</sup>
</div>

&emsp;&emsp;Sendo assim, nesta seção apresenta-se a cima o framework da proposta de valor do modelo que utiliza redes neurais. Este será desenvolvido para o Conselho Regional de Engenharia e Agronomia do Estado de São Paulo (CREA-SP), integrando as perspectivas do cliente (Customer Side) e do produto (Product Side). Desta forma, o objetivo é demonstrar de forma estruturada como a solução atende aos desafios identificados e gera benefícios concretos para as áreas de fiscalização e inovação da instituição. Nas seções subsequentes é possível analisar em detalhes como o framework foi construído.

</div>

#### 4.2.1 Customer Side

#### 4.2.1.1 Pains – Problemas Identificados
<div align="justify"> &emsp;&emsp;Como dor, o CREA-SP vivencia a ausência de metodologias ou ferramentas estruturadas de apoio que permitam analisar o alto volume de ARTs recebidas e identificar, de forma sistemática, aquelas com alto potencial de irregularidade. Entre os principais pontos críticos destacam-se:
 - Volume elevado de ARTs processadas mensalmente, aproximadamente 150 mil, inviabilizando uma análise manual efetiva;
 - Dificuldade na regionalização das ARTs, o que compromete a priorização de áreas de fiscalização; 
- Carência de análises históricas capazes de revelar padrões recorrentes em ARTs problemáticas; 
- Dependência de critérios empíricos e experiência individual dos fiscais, gerando variação na qualidade e na precisão da triagem. </div>


#### 4.2.1.2 Tasks – Atividades Atuais
<div align="justify"> &emsp;&emsp;Tendo em vista os fatores supracitados, a triagem das ARTs é conduzida de forma predominantemente empírica, sem respaldo estatístico ou uso de inteligência artificial. Deste modo, a sequência de trabalho dos colaboradores do CREA-SP responsáveis pela análise destes documentos, inclui;
1. Seleção manual de ARTs com base em indícios pontuais. 
2. Análise detalhada para verificação de irregularidades;
3. Encaminhamento de uma ART para um processo com base na experiência do analista, sem suporte sistemático que maximize a efetividade da seleção;
4. Auditoria do processo para averiguação das irregularidades, podendo resultar em suspensão da ART ou anulação do caso.

Essa abordagem, além de consumir recursos humanos intensivamente, não garante que os casos mais críticos sejam priorizados, o que distancia a instuição da otimização de seus recursos bem como da produção eficiente. </div>

#### 4.2.1.3 Gains – Resultados Esperados pelo Cliente
<div align="justify"> &emsp;&emsp; O maior resultado esperado é a adoção de um método padronizado para seleção de ARTs problemáticas, o qual permitirá:
- Maior assertividade e coerência na triagem;
- Direcionamento dos esforços de fiscalização para regiões e casos prioritários;
- Uso otimizado dos recursos com aumento da abrangência e impacto das ações; 
- Redução da dependência de análises subjetivas.

Os fatores elencados acima, quando em conjunto, contribuem para o desenvolvimento e manutenção do CREA-SP visto que fortalecem a capacidade preventiva desta autarquia. </div>

#### 4.2.2 Product Side

#### 4.2.2.1 Pain Relievers – Soluções para os Problemas
<div align="justify"> &emsp;&emsp;O modelo proposto atua como mitigador das principais dores do cliente, oferecendo seleção uniforme e padronizada de ARTs problemáticas por meio de um modelo de redes neurais, agilidade no processamento de grandes volumes de dados, clusterização geográfica de ARTs para apoio na definição de áreas estratégicas de fiscalização e integração de dados históricos e não estruturados, garantindo uma visão ampla e consistente. </div>

#### 4.2.2.2 Gain Creators – Geração de Valor
<div align="justify"> &emsp;&emsp;A solução possibilita a indicação de ARTs críticas - com alta probabilidade de fraude -, análise de padrões históricos para detecção de comportamentos recorrentes, relatórios e insights sobre ARTs emitidas por região e especialidade para apoiar o planejamento estratégico, além de ferramentas que ampliam a capacidade analítica e fortalecem o trabalho proativo de fiscalização. </div>

#### 4.2.2.3 Products & Services – Oferta da Solução
<div align="justify"> &emsp;&emsp;O produto é um modelo de machine learning baseado em redes neurais, treinado com dados históricos e atributos derivados. Suas funcionalidades principais incluem estimativa da probabilidade de uma ART ser problemática, interface simplificada para carregamento ou preenchimento das informações da ART, retorno rápido e interpretável da análise com indicação dos fatores que influenciaram a classificação e base estruturada de dados para evoluções futuras e integração com sistemas internos do CREA-SP. </div>

#### 4.2.3 Conexão entre Customer Side e Product Side
<div align="justify"> &emsp;&emsp;O projeto alinha-se diretamente às necessidades do CREA-SP ao impulsiornar a eficiência de um processo manual, fragmentado e empírico por uma solução automatizada, padronizada e baseada em evidências quantitativas. Cada dor identificada no lado do cliente é endereçada por um analgésico correspondente, enquanto os ganhos esperados são potencializados pelos criadores de ganho do produto. Assim, a proposta de valor desenvolvida acima garante relevância prática, escalabilidade e aplicabilidade imediata no contexto de fiscalização e inovação da instituição. </div>


<br>


# Referências (ABNT)

IBM. **What are large language models (LLMs)?** IBM Think Blog, *s.d.* Disponível em: [https://www.ibm.com/think/topics/large-language-models](https://www.ibm.com/think/topics/large-language-models). Acesso em: 17 ago. 2025. ([IBM][1])

STANFORD CENTER FOR RESEARCH ON FOUNDATION MODELS. **On the Opportunities and Risks of Foundation Models.** 2021. Disponível em: [https://crfm.stanford.edu/assets/report.pdf](https://crfm.stanford.edu/assets/report.pdf). Acesso em: 17 ago. 2025. ([Stanford CRFM][2])

TESSERACT OCR. **Tesseract User Manual.** *tessdoc*, *s.d.* Disponível em: [https://tesseract-ocr.github.io/tessdoc/](https://tesseract-ocr.github.io/tessdoc/). Acesso em: 17 ago. 2025. ([Tesseract OCR][4])

TESSERACT OCR. **tesseract-ocr/tesseract** (repositório). GitHub, *s.d.* Disponível em: [https://github.com/tesseract-ocr/tesseract](https://github.com/tesseract-ocr/tesseract). Acesso em: 17 ago. 2025. ([GitHub][3])

MDN WEB DOCS. **Regular expressions — JavaScript Guide.** Mozilla, 2025. Disponível em: [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular\_expressions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions). Acesso em: 17 ago. 2025. ([MDN Web Docs][5])

GOOGLE CLOUD. **BigQuery overview.** Documentação, 2025. Disponível em: [https://cloud.google.com/bigquery/docs/introduction](https://cloud.google.com/bigquery/docs/introduction). Acesso em: 17 ago. 2025. ([Google Cloud][7])

GOOGLE CLOUD. **BigQuery explained: overview of BigQuery’s architecture.** Blog, *s.d.* Disponível em: [https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview](https://cloud.google.com/blog/products/data-analytics/new-blog-series-bigquery-explained-overview). Acesso em: 17 ago. 2025. ([Google Cloud][9])

GOOGLE CLOUD. **Google Cloud overview.** Documentação, 2025. Disponível em: [https://cloud.google.com/docs/overview/](https://cloud.google.com/docs/overview/). Acesso em: 17 ago. 2025. ([Google Cloud][10])

GOOGLE CLOUD. **Vertex AI documentation.** Documentação, 2025. Disponível em: [https://cloud.google.com/vertex-ai/docs](https://cloud.google.com/vertex-ai/docs). Acesso em: 17 ago. 2025. ([Google Cloud][8])

GOOGLE CLOUD. **Overview of Generative AI on Vertex AI (Gemini).** Documentação, 2025. Disponível em: [https://cloud.google.com/vertex-ai/generative-ai/docs](https://cloud.google.com/vertex-ai/generative-ai/docs). Acesso em: 17 ago. 2025. ([Google Cloud][11])
