# Relatório Técnico — Markdown 2 PDF

**Autores:** Turma 1 Grupo 05

Tomás Veleirinho    126089
Pedro Silva         131524
Ângelo Portela      140162

---

## 1. Introdução

O projeto **Markdown 2 PDF** consiste no desenvolvimento de uma aplicação web que permite converter documentos escritos em Markdown para ficheiros PDF.

A aplicação disponibiliza um editor de texto onde o utilizador pode escrever diretamente o conteúdo ou carregar um ficheiro Markdown existente. Depois de introduzir o conteúdo, pode visualizar uma pré-visualização e escolher o formato de conversão.

A conversão é realizada através do Pandoc e do XeLaTeX, permitindo gerar documentos convencionais ou apresentações em formato Beamer.

O principal objetivo deste projeto é desenvolver uma solução simples e acessível para transformar documentos Markdown em PDF, utilizando uma arquitetura baseada em contentores Docker.

## 2. Objetivos do projeto

Os principais objetivos definidos para o desenvolvimento foram:

- Criar uma interface web simples e intuitiva.
- Permitir a edição de documentos Markdown.
- Disponibilizar uma pré-visualização do conteúdo.
- Permitir o carregamento de ficheiros `.md`.
- Converter documentos Markdown para PDF.
- Disponibilizar a conversão para o formato Beamer.
- Guardar os documentos gerados.
- Disponibilizar um histórico dos documentos convertidos.
- Permitir o descarregamento dos PDFs.
- Utilizar Docker Compose para facilitar a instalação e execução da aplicação.

## 3. Arquitetura da aplicação

A aplicação foi desenvolvida com uma arquitetura dividida em dois serviços principais: frontend e backend.

Cada serviço é executado num contentor Docker independente, permitindo separar a interface gráfica da lógica responsável pelo processamento dos documentos.

### 3.1. Frontend

O frontend é responsável pela interação com o utilizador e pela apresentação da aplicação.

Foi desenvolvido utilizando:

- HTML5, para estruturar a interface.
- CSS3, para definir a apresentação visual.
- JavaScript, para implementar a interatividade e comunicação com o backend.
- Marked.js, para interpretar o conteúdo Markdown na pré-visualização.
- DOMPurify, para sanitizar o HTML apresentado.
- MathJax, caso configurado, para apresentar expressões matemáticas.

O frontend é servido através de um servidor Nginx.

### 3.2. Backend

O backend foi desenvolvido em Python utilizando o framework FastAPI.

É responsável por receber os documentos, validar os dados enviados, executar a conversão e disponibilizar os ficheiros PDF.

As principais tecnologias utilizadas são:

- Python, como linguagem de programação.
- FastAPI, para disponibilizar os endpoints da API.
- Pandoc, para converter os documentos Markdown.
- XeLaTeX, para processar e compor os documentos PDF.

### 3.3. Comunicação entre os serviços

A comunicação entre frontend e backend é realizada através de pedidos HTTP.

Quando o utilizador solicita uma conversão, o frontend envia o conteúdo Markdown para o endpoint `/api/convert`.

O backend recebe os dados, prepara um ficheiro Markdown temporário e executa o Pandoc com o XeLaTeX.

Depois de concluída a conversão, o PDF é disponibilizado ao utilizador através de uma resposta HTTP.

Os documentos PDF gerados são guardados numa pasta definida pela variável de ambiente `PDF_DIR`.

### 3.4. Esquema da arquitetura

```text
              UTILIZADOR
                   |
                   v
             NAVEGADOR WEB
                   |
                   v
       +-------------------------+
       |     FRONTEND            |
       |                         |
       | HTML / CSS / JavaScript |
       | Nginx                   |
       +-------------------------+
                   |
                   | Pedidos HTTP
                   v
       +-------------------------+
       |       BACKEND           |
       |                         |
       | Python / FastAPI        |
       | Pandoc / XeLaTeX        |
       +-------------------------+
                   |
                   v
       +-------------------------+
       |     ARMAZENAMENTO       |
       |                         |
       | Documentos PDF          |
       +-------------------------+
```

O Docker Compose é utilizado para gerir os dois serviços e configurar a comunicação entre os contentores.

## 4. Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| HTML5 | Estrutura da interface |
| CSS3 | Estilos da aplicação |
| JavaScript | Interatividade e comunicação |
| Marked.js | Interpretação de Markdown |
| DOMPurify | Sanitização do HTML |
| MathJax | Renderização matemática, se configurado |
| Python | Desenvolvimento do backend |
| FastAPI | Criação da API REST |
| Pandoc | Conversão de documentos |
| XeLaTeX | Composição dos PDFs |
| Nginx | Servidor web do frontend |
| Docker | Execução em contentores |
| Docker Compose | Gestão dos serviços |

## 5. Implementação

### 5.1. Editor Markdown

A interface permite escrever diretamente no editor ou carregar um ficheiro com extensão `.md`.

Durante a edição, o conteúdo é apresentado numa área de pré-visualização, permitindo ao utilizador acompanhar o resultado antes de iniciar a conversão.

### 5.2. Conversão para PDF

A conversão é efetuada no backend através do endpoint:

`POST /api/convert`

Este endpoint permite receber:

- Um ficheiro Markdown.
- Texto Markdown introduzido diretamente no editor.
- O formato pretendido para o documento.

Antes de iniciar a conversão, são realizadas algumas validações:

- Verificação do formato escolhido.
- Verificação da extensão do ficheiro.
- Limitação do tamanho máximo a 2 MB.
- Verificação da codificação UTF-8.

Depois das validações, o backend cria um identificador único para o documento e prepara os ficheiros necessários.

O Pandoc é executado através de `subprocess.run()`, utilizando o XeLaTeX como motor de geração do PDF.

É também definido um tempo máximo de execução de 120 segundos, para evitar que uma conversão fique bloqueada indefinidamente.

### 5.3. Formato Report

O formato Report permite gerar documentos PDF convencionais.

São definidas opções de formatação, nomeadamente:

- Margens de 2,5 cm.
- Tamanho de letra de 11 pontos.
- Ligações com cores.

### 5.4. Formato Beamer

O formato Beamer permite transformar o conteúdo Markdown em apresentações PDF.

Para este formato, o Pandoc utiliza o tipo de documento Beamer e o tema Madrid.

### 5.5. Histórico de documentos

A aplicação disponibiliza o endpoint:

`GET /api/history`

Este endpoint consulta os documentos PDF existentes na pasta de armazenamento e devolve informações como:

- Nome do ficheiro.
- Tamanho do ficheiro.
- Data de criação ou última modificação, obtida através da data de modificação do sistema de ficheiros.

Os documentos são apresentados do mais recente para o mais antigo.

### 5.6. Descarregamento de documentos

Para descarregar um documento existente, é disponibilizado o endpoint:

`GET /api/download/{filename}`

O backend verifica se o nome corresponde a um ficheiro PDF válido e se o documento existe antes de o disponibilizar.

Os ficheiros gerados utilizam o prefixo `documento-`, seguido de um identificador único, permitindo manter vários documentos sem substituir os anteriores.

### 5.7. Endpoints disponíveis

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/` | Informação geral da API |
| GET | `/api/health` | Verificação do estado da API |
| POST | `/api/convert` | Conversão de Markdown para PDF |
| GET | `/api/history` | Consulta do histórico |
| GET | `/api/download/{filename}` | Descarregamento de um PDF |

## 6. Docker e execução da aplicação

A aplicação utiliza Docker Compose para executar o frontend e o backend em contentores separados.

Esta abordagem permite manter as dependências de cada serviço isoladas e simplificar a instalação.

Para construir as imagens:

```bash
docker compose build
```

Para iniciar a aplicação:

```bash
docker compose up -d
```

Para verificar o estado dos contentores:

```bash
docker compose ps
```

Para consultar os registos:

```bash
docker compose logs
```

Para parar a aplicação:

```bash
docker compose down
```

Os documentos PDF são guardados na pasta configurada através da variável `PDF_DIR`. A persistência dos documentos entre reinícios depende da configuração do volume no ficheiro `docker-compose.yml`.

## 7. Testes e resultados

Foram definidos testes para verificar o funcionamento dos principais componentes da aplicação.

Os testes devem permitir confirmar a comunicação entre frontend e backend, a conversão dos documentos, a validação dos ficheiros e o funcionamento do histórico.

### 7.1. Plano de testes

| Nº | Teste | Resultado esperado |
|---|---|---|
| 1 | Aceder à aplicação | Interface disponível no navegador |
| 2 | Consultar `/api/health` | Resposta com estado `ok` |
| 3 | Introduzir texto Markdown | Conteúdo apresentado na pré-visualização |
| 4 | Converter no formato Report | PDF gerado corretamente |
| 5 | Converter no formato Beamer | Apresentação PDF gerada |
| 6 | Carregar ficheiro `.md` | Ficheiro aceite e convertido |
| 7 | Carregar ficheiro inválido | Mensagem de erro apresentada |
| 8 | Enviar conteúdo superior a 2 MB | Pedido rejeitado com erro 413 |
| 9 | Consultar histórico | Documentos existentes apresentados |
| 10 | Descarregar documento | PDF disponibilizado ao utilizador |

### 7.2. Registo dos resultados

A tabela seguinte deve ser preenchida depois da execução dos testes.

| Nº | Resultado obtido | Estado |
|---|---|---|
| 1 | [Preencher após testar] | [Pendente] |
| 2 | [Preencher após testar] | [Pendente] |
| 3 | [Preencher após testar] | [Pendente] |
| 4 | [Preencher após testar] | [Pendente] |
| 5 | [Preencher após testar] | [Pendente] |
| 6 | [Preencher após testar] | [Pendente] |
| 7 | [Preencher após testar] | [Pendente] |
| 8 | [Preencher após testar] | [Pendente] |
| 9 | [Preencher após testar] | [Pendente] |
| 10 | [Preencher após testar] | [Pendente] |

### 7.3. Evidências dos testes

Para documentar os resultados, devem ser incluídas capturas de ecrã que demonstrem:

1. A aplicação em funcionamento.
2. O editor e a pré-visualização Markdown.
3. Uma conversão concluída no formato Report.
4. Uma conversão concluída no formato Beamer.
5. O histórico de documentos.
6. O descarregamento de um PDF.
7. A resposta da API ao pedido de verificação de estado.

As imagens devem ser identificadas e acompanhadas de uma pequena legenda.

## 8. Conclusão

O desenvolvimento do projeto Markdown 2 PDF permitiu implementar uma aplicação web capaz de converter documentos Markdown em ficheiros PDF, incluindo a possibilidade de gerar apresentações através do formato Beamer.

A separação entre frontend e backend permitiu organizar a aplicação em componentes independentes, enquanto a utilização do Docker Compose simplificou a configuração e execução dos serviços.

A integração do FastAPI, Pandoc e XeLaTeX permitiu implementar o processo de conversão e disponibilizar os documentos gerados através de uma API REST.

Com este projeto foram aplicados conhecimentos de desenvolvimento web, programação em Python, comunicação entre serviços, processamento de documentos e virtualização através de contentores.

## 9. Referências

- FastAPI — https://fastapi.tiangolo.com/
- Pandoc — https://pandoc.org/
- Docker — https://www.docker.com/
- Docker Compose — https://docs.docker.com/compose/
- Nginx — https://nginx.org/
- XeTeX — https://tug.org/xetex/
- Marked.js — https://marked.js.org/
- DOMPurify — https://github.com/cure53/DOMPurify/
