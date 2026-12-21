# Markdown 2 PDF

Turma 1 Grupo 05

Tomás Veleirinho    126089
Pedro Silva         131524
Ângelo Portela      140162

## 1. Descrição do projeto

O **Markdown 2 PDF** é uma aplicação web que permite converter documentos escritos em Markdown para ficheiros PDF.

A aplicação disponibiliza um editor de texto onde o utilizador pode escrever Markdown diretamente ou carregar um ficheiro `.md`. O conteúdo pode ser visualizado através de uma pré-visualização e posteriormente convertido para PDF.

A conversão é realizada no backend através do Pandoc e do XeLaTeX, permitindo gerar documentos normais ou apresentações em formato Beamer.

O projeto foi desenvolvido com uma arquitetura de dois contentores Docker, facilitando a instalação e execução em diferentes ambientes.

## 2. Funcionalidades

A aplicação disponibiliza as seguintes funcionalidades:

- Escrever e editar documentos Markdown.
- Pré-visualizar o conteúdo durante a edição.
- Carregar ficheiros com extensão `.md`.
- Converter texto Markdown para PDF.
- Gerar documentos PDF no formato Report.
- Gerar apresentações PDF no formato Beamer.
- Descarregar os documentos convertidos.
- Consultar o histórico dos PDFs gerados.
- Descarregar novamente documentos existentes.
- Validar os ficheiros enviados e limitar o tamanho máximo a 2 MB.
- Disponibilizar endpoints para verificar o estado da API.

## 3. Arquitetura

A aplicação está dividida em dois serviços principais:

### Frontend

Responsável pela interface gráfica e pela interação com o utilizador.

Utiliza HTML, CSS e JavaScript e é servido através de um servidor Nginx.

Principais responsabilidades:
- Apresentar o editor Markdown.
- Atualizar a pré-visualização.
- Enviar o conteúdo para o backend.
- Apresentar os resultados da conversão.
- Consultar e apresentar o histórico de documentos.

### Backend

Responsável pelo processamento dos documentos e pela conversão para PDF.

Foi desenvolvido em Python com FastAPI e utiliza Pandoc e XeLaTeX para gerar os documentos.

Principais responsabilidades:
- Receber texto Markdown ou ficheiros `.md`.
- Validar os dados recebidos.
- Executar a conversão para PDF.
- Guardar os documentos gerados.
- Disponibilizar o histórico.
- Permitir o descarregamento dos PDFs.

### Comunicação entre serviços

Os dois serviços comunicam através de pedidos HTTP à API REST disponibilizada pelo backend.

O Docker Compose permite iniciar e gerir os dois contentores em conjunto. A pasta dos PDFs deve ser mantida através de um volume Docker, garantindo que os documentos continuam disponíveis enquanto o serviço for reiniciado.

## 4. Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| HTML5 | Estrutura da interface |
| CSS3 | Estilos e apresentação |
| JavaScript | Interatividade e comunicação com a API |
| Marked.js | Conversão de Markdown para HTML na pré-visualização |
| DOMPurify | Sanitização do HTML apresentado |
| Python | Linguagem utilizada no backend |
| FastAPI | Desenvolvimento da API REST |
| Pandoc | Conversão de Markdown para PDF |
| XeLaTeX | Processamento e composição dos documentos PDF |
| Nginx | Servidor web do frontend |
| Docker | Criação e execução dos contentores |
| Docker Compose | Gestão dos serviços da aplicação |

## 5. Pré-requisitos

Antes de executar o projeto, é necessário ter instalado:

- Docker Desktop ou Docker Engine.
- Docker Compose (integrado no Docker Desktop ou disponível através do comando `docker compose`).
- Git.

Não é necessário instalar Python, FastAPI, Pandoc, XeLaTeX ou Nginx diretamente no computador, uma vez que estes componentes são disponibilizados nos respetivos contentores.

## 6. Instalação

### 6.1. Obter o projeto

Clonar o repositório:

```bash
git clone https://github.com/pmlsilva/iei-2026-p2-tp01-g05
```

Entrar na pasta do projeto:

```bash
cd iei-2026-p2-tp01-g05
```

### 6.2. Construir os contentores

Na pasta onde se encontra o ficheiro `docker-compose.yml`, executar:

```bash
docker compose build
```

Este comando constrói as imagens necessárias para o frontend e para o backend.

### 6.3. Iniciar a aplicação

Executar:

```bash
docker compose up -d
```

O Docker Compose inicia os dois serviços em segundo plano.

## 7. Comandos para iniciar e parar

Todos os comandos seguintes devem ser executados na pasta principal do projeto.

**Iniciar a aplicação:**

```bash
docker compose up -d
```

**Iniciar e reconstruir as imagens:**

```bash
docker compose up -d --build
```

**Parar a aplicação:**

```bash
docker compose down
```

**Consultar o estado dos contentores:**

```bash
docker compose ps
```

**Consultar os registos dos serviços:**

```bash
docker compose logs
```

**Consultar apenas os registos do backend:**

```bash
docker compose logs backend
```

**Consultar apenas os registos do frontend:**

```bash
docker compose logs frontend
```

## 8. Endereços de acesso

Depois de iniciar a aplicação, os serviços podem ser acedidos através dos seguintes endereços, considerando a configuração habitual das portas:

| Serviço | Endereço |
|---|---|
| Aplicação web (frontend) | http://localhost |
| API (backend) | http://localhost:8000 |
| Documentação automática da API | http://localhost:8000/docs |
| Verificação do estado da API | http://localhost:8000/api/health |
| Histórico de documentos | http://localhost:8000/api/history |


## 9. Testes

Depois de iniciar a aplicação, podem ser realizados os seguintes testes para verificar o seu funcionamento.

### 9.1. Verificar se os serviços estão ativos

Executar:

```bash
docker compose ps
```

Os serviços frontend e backend deverão apresentar o estado `Up` ou `running`.

### 9.2. Testar a API

Abrir no navegador:

```text
http://localhost:8000/api/health
```

A resposta esperada é:

```json
{
  "status": "ok"
}
```

### 9.3. Testar a conversão

1. Abrir a aplicação no navegador.
2. Escrever algum conteúdo no editor Markdown.
3. Verificar se a pré-visualização apresenta o conteúdo corretamente.
4. Selecionar o formato Report.
5. Iniciar a conversão.
6. Confirmar que o PDF é gerado e descarregado.

### 9.4. Testar o formato Beamer

1. Introduzir conteúdo Markdown.
2. Selecionar o formato Beamer.
3. Iniciar a conversão.
4. Confirmar que é gerado um PDF no formato de apresentação.

### 9.5. Testar o histórico

1. Gerar pelo menos um documento PDF.
2. Consultar a secção do histórico na aplicação.
3. Confirmar que o documento aparece na lista.
4. Clicar no nome do ficheiro para testar o descarregamento.

### 9.6. Testar a validação de ficheiros

Verificar os seguintes casos:

- Enviar um ficheiro que não tenha a extensão `.md`.
- Tentar enviar um ficheiro superior a 2 MB.
- Enviar um ficheiro com codificação diferente de UTF-8.
- Tentar converter sem introduzir texto ou selecionar um ficheiro.

A aplicação deverá apresentar mensagens de erro adequadas.

## 10. Estrutura das pastas

A organização geral do projeto é a seguinte:

```text
markdown-2-pdf/
│
├── backend/
│   ├── main.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── styles.css
│   ├── app.js
│   ├── Dockerfile
│   └── nginx.conf
│
├── docker-compose.yml
├── Video-Demontração.mp4
├── apresentação_iei_2.odp
├── LICENSE
│
└── README.md
```

**Descrição dos principais ficheiros:**

| Ficheiro | Descrição |
|---|---|
| `backend/main.py` | Implementação da API e lógica de conversão |
| `backend/Dockerfile` | Configuração da imagem Docker do backend |
| `backend/requirements.txt` | Dependências Python |
| `frontend/index.html` | Interface da aplicação |
| `frontend/styles.css` | Estilos visuais e organização da interface|
| `frontend/app.js` | Lógica JavaScript, pré-visualização Markdown e comunicação com a API
| `frontend/Dockerfile` | Configuração da imagem Docker do frontend |
| `frontend/nginx.conf` | Configuração do servidor Nginx |
| `docker-compose.yml` | Configuração e comunicação dos serviços |
| `README.md` | Documentação e instruções de utilização |

Os ficheiros PDF gerados são guardados na pasta configurada através da variável de ambiente `PDF_DIR` no backend. Esta pasta deve estar associada a um volume persistente no Docker Compose.

## 11. Considerações finais

O projeto Markdown 2 PDF demonstra a integração de tecnologias de desenvolvimento web, processamento de documentos e virtualização através de contentores Docker.

A utilização do Docker Compose simplifica a instalação e execução da aplicação, enquanto a separação entre frontend e backend permite organizar as responsabilidades de cada componente.

A aplicação permite transformar documentos Markdown em ficheiros PDF de forma simples, disponibilizando também a possibilidade de criar apresentações através do formato Beamer.
