![Ombudsman Demo](assets/ombudsman-demo.gif)

# Sistema de Ouvidoria — Python e MySQL

## Apresentação

Olá, meu nome é **Fernando Ruan** e sou aluno do curso de **Sistemas de Informação da Unifacisa**, cursando o 1º período.

Nesse README, o principal, irei explicar como está a organização do projeto, o que cada pasta se propõe a fazer e também irei explicar a ideia central que está por trás de tudo, além de viabilizar meios de testar o código e realizar a montagem do ambiente por meio do Docker.

As explicações mais técnicas serão encontradas no `README.md` de cada pasta, explicando o funcionamento de cada função.

Desde já, agradeço a todos por estarem usando esse programa e espero que esse projeto possa ser útil tanto para outros estudantes quanto para pessoas que desejem se aprofundar nos conhecimentos de Python e sua conexão com o SGBD (Sistema de Gerenciamento de Banco de Dados) MySQL.

Para meus testes, eu usei um substituto altamente compatível com o MySQL, chamado de **MariaDB**, desenvolvido por integrantes da equipe original que desenvolveu o MySQL, sendo um fork do projeto original.

---

## Sumário

- [1. Criando o ambiente](#1-criando-o-ambiente)
  - [1.5. Configuração do ambiente — Utilização do python-dotenv](#15-configuração-do-ambiente--utilização-do-python-dotenv)
- [2. Montando o ambiente Docker](#2-montando-o-ambiente-docker)
- [3. Organização do projeto](#3-organização-do-projeto)
- [4. Explicação geral do código](#4-explicação-geral-do-código)
- [5. Organização dos módulos com __init__.py](#5-organização-dos-módulos-com-__init__py)
- [6. Como foi a preparação e o uso de IA no projeto?](#6-como-foi-a-preparação-e-o-uso-de-ia-no-projeto)

---

## 1. Criando o ambiente

O primeiro passo para viabilizar a execução desse projeto é a instalação do pacote `mysql-connector-python` em um ambiente virtual Python com o `venv` (Virtual Environment).

Nos testes realizados com Linux, a não criação do ambiente virtual produziu erros e impossibilitou a instalação do pacote.

## Clonando o projeto

Para obter uma cópia do projeto em sua máquina, é necessário ter o Git instalado.

O código-fonte está disponível no repositório oficial do projeto no GitHub:

[Ombudsman System](https://github.com/fernandoruanb/ombudsman-system)

### Clonando o repositório

Abra o terminal e execute o seguinte comando:

```bash
git clone https://github.com/fernandoruanb/ombudsman-system.git
```

O `git clone` irá baixar uma cópia do repositório, incluindo todos os arquivos, diretórios e o histórico de commits do projeto.

### Acessando o diretório do projeto

Após a clonagem, acesse o diretório criado utilizando o comando:

```bash
cd ombudsman-system
```

Para visualizar a organização dos arquivos e diretórios do projeto, podemos utilizar:

```bash
tree
```

Ou, caso não tenha o `tree` instalado:

```bash
ls -la
```

Com isso, já temos uma cópia local do projeto e podemos prosseguir com a criação do ambiente virtual Python, a instalação das dependências e a configuração do banco de dados por meio do Docker, seguindo as instruções disponibilizadas neste README.

### 1.1. Criação do ambiente virtual

```bash
python -m venv .venv
```

Pode ser qualquer nome. O `.` no início serve para indicar um diretório oculto no Linux.

### 1.2. Ativação do ambiente virtual

No shell Bash, podemos rodar o comando builtin (pertence ao próprio shell) chamado de `source`, ou podemos usar sua forma equivalente, o `.`.

```bash
source .venv/bin/activate
```

Ou:

```bash
. .venv/bin/activate
```

Para desativação do ambiente virtual, utilizamos:

```bash
deactivate
```

### 1.3. Instalação do MySQL Connector

Com o ambiente virtual ativado, podemos instalar o pacote:

```bash
pip install mysql-connector-python
```

### 1.4. Verificação da instalação

E, para visualizar se está tudo certo:

```bash
pip show mysql-connector-python
```

Assim, podemos ter o ambiente virtual e o conector do MySQL para que possamos continuar corretamente.

### 1.5. Configuração do ambiente — Utilização do python-dotenv

Visando facilitar a configuração de usuário, porta, host e senha, tomei a liberdade da instalação do pacote `python-dotenv`, por onde posso importar o `load_dotenv()` e carregar variáveis de ambiente por meio do arquivo oculto `.env`, localizado na raiz do meu projeto.

#### 1.5.1. Instalação do pacote

Para instalar o pacote, com o ambiente virtual devidamente ativado, basta executar:

```bash
pip install python-dotenv
```

#### 1.5.2. Configuração do arquivo .env

Assim, criando o arquivo `.env` e passando as variáveis `DB_HOST`, `DB_PORT`, `DB_PASS` e `DB_USER`, posso configurar tudo automaticamente.

O arquivo deve seguir a seguinte estrutura:

```dotenv
DB_HOST=localhost
DB_PORT=3306
DB_PASS=password
DB_USER=root
```

Obviamente, por questões de segurança, eu não irei enviar o arquivo `.env` junto à entrega do projeto.

Isso evita a necessidade de precisar mexer no código para alterar alguma configuração, além de permitir a separação entre as configurações do ambiente e a implementação do programa.

Tomei essa liberdade de instalação do pacote extra devido ao fato de que o professor deu essa liberdade, informando que temos que entregar algo pronto e robusto no final.

#### 1.5.3. Utilização das variáveis de ambiente no código

O uso do `python-dotenv` está na tentativa de conexão que eu faço, onde carrego as variáveis de ambiente por meio do:

```python
from dotenv import load_dotenv

load_dotenv()
```

Após isso, pego os valores por meio da consulta com o `getenv`, extraído do:

```python
from os import getenv
```

Para ser mais específico, ao invés de utilizar o `import os`, prefiro importar diretamente a função de que preciso, evitando disponibilizar todo o módulo `os` no namespace do meu código e deixando mais explícito o que pretendo utilizar.

#### 1.5.4. Utilização do operador or e do conceito de falsy

Para prevenir entradas inválidas, como uma string vazia, estou usando o operador `or` e o conceito de **falsy** do Python.

Por exemplo:

```python
db_host = getenv("DB_HOST") or "localhost"
```

Se o `DB_HOST` não estiver definido ou estiver preenchido com uma string vazia, ele será substituído pelo valor padrão `localhost`.

**Por qual motivo isso funciona?**

Por conta de que tanto o `None` quanto uma string vazia (`""`) são considerados valores *falsy* pelo Python.

O operador `or` avalia o primeiro valor e, caso ele seja considerado *falsy*, retorna o segundo valor.

| Valor retornado pelo `getenv()` | Valor atribuído ao `db_host` |
|---|---|
| `None` | `"localhost"` |
| `""` | `"localhost"` |
| `"127.0.0.1"` | `"127.0.0.1"` |
| `"localhost"` | `"localhost"` |

Dessa forma, consigo garantir que a ausência de uma variável de ambiente ou o seu preenchimento com uma string vazia não impeça imediatamente o funcionamento do programa, tendo valores padrões para essas situações.

#### 1.5.5. Tratamento e validação da porta

Seguindo essa mesma lógica, utilizo o operador `or` junto à função `int()` para obter a porta já convertida para o tipo que espero.

```python
db_port = int(getenv("DB_PORT") or 3306)
```

Caso a variável de ambiente `DB_PORT` não esteja definida ou contenha uma string vazia, utilizo como valor default a porta `3306`, que é a porta padrão do MySQL e do MariaDB.

Se o valor do `DB_PORT` não puder ser convertido para um inteiro, por padrão, o Python lança a exceção:

```python
ValueError
```

Que é tratada na minha `main`, informando ao usuário que ele deve informar valores válidos ao sistema de ouvidoria e exemplificando que ele não deve passar letras por onde é esperado um número.

Dessa forma, consigo utilizar tanto o conceito de *falsy* quanto a própria exceção do Python para tratar configurações ausentes, vazias ou inválidas, sem precisar implementar uma lógica adicional para verificar cada caractere.

---

## 2. Montando o ambiente Docker

**E quanto ao ambiente Docker?**

Tendo instalado o Docker seguindo a [documentação oficial](https://docs.docker.com/engine/install/), a criação do ambiente se procede com:

```bash
docker run -d --name my_bank -p 3306:3306 -v my_bank:/var/lib/mysql -e MARIADB_ROOT_PASSWORD="password" --restart=unless-stopped mariadb:13.0.2
```

### 2.1. Entendendo cada parte do comando

#### docker run

```bash
docker run
```

O `run` cria e roda imediatamente o contêiner a partir da imagem informada, baixando a imagem caso ela ainda não esteja disponível localmente.

#### -d — Detached mode

```bash
-d
```

O `-d` vem de *detach*. Podes continuar usando o terminal depois, enquanto o contêiner permanece em execução em segundo plano.

#### --name — Nome do contêiner

```bash
--name my_bank
```

O `--name` dá o nome ao contêiner.

Nesse caso, estou chamando o meu contêiner de `my_bank`.

#### -p — Mapeamento de portas

```bash
-p 3306:3306
```

O primeiro valor é a porta da máquina e o segundo é o do contêiner.

```text
Máquina real                 Contêiner
     3306  ──────────────────►  3306
```

Ou seja, toda conexão direcionada à porta `3306` da sua máquina real, por meio desse mapeamento, é redirecionada para a porta `3306` do contêiner.

#### -v — Persistência de dados

```bash
-v my_bank:/var/lib/mysql
```

O `-v` é utilizado aqui para criar ou utilizar um volume para persistência de dados.

Contêineres, por natureza, são efêmeros. Sem um mecanismo de persistência de dados, podemos perder os dados armazenados ao remover e recriar um contêiner.

**O que estou salvando?**

O diretório onde ficam salvos os dados do MariaDB:

```text
/var/lib/mysql
```

Dessa forma, os dados ficam armazenados no volume `my_bank`, independentemente do ciclo de vida do contêiner.

#### -e — Variáveis de ambiente

```bash
-e MARIADB_ROOT_PASSWORD="password"
```

O `-e` vem de *environment*, que são variáveis de ambiente, como:

- `SHELL`;
- `PATH`;
- `USERNAME`.

Ao colocar o `MARIADB_ROOT_PASSWORD`, estamos definindo uma senha inicial para o usuário `root` do banco de dados.

A mesma que inseri foi:

```text
password
```

> **Atenção:** essa senha está sendo utilizada para fins acadêmicos e de testes locais. Em um ambiente de produção, devemos utilizar credenciais seguras e evitar a utilização direta do usuário `root` pela aplicação.

#### --restart — Política de reinicialização

```bash
--restart=unless-stopped
```

O `--restart=unless-stopped` instrui o contêiner a reiniciar automaticamente caso ele tenha sido derrubado e não tenha sido explicitamente solicitada a sua parada.

#### mariadb:13.0.2 — Imagem e versionamento

```bash
mariadb:13.0.2
```

Informa que a imagem que desejo baixar do Docker é a do SGBD MariaDB, usado nos testes, substituto altamente compatível com o MySQL, inclusive criado como um fork por integrantes da equipe original criadora do MySQL.

Poderíamos utilizar:

```bash
mariadb:latest
```

O `latest` indica a tag padrão disponibilizada pelos mantenedores da imagem, que pode mudar conforme novas versões são publicadas.

Entretanto, estou prendendo a versão usada nos testes, que foi a `13.0.2`, como uma forma de reduzir o risco de que novas versões impactem o que eu já tinha testado e evitar que diferenças no ambiente sejam um fator de empecilho.

### 2.2. Verificando se o contêiner está em execução

Com isso informado, a imagem será baixada, caso ainda não esteja disponível localmente, e o contêiner será iniciado.

Podemos digitar:

```bash
docker ps
```

Para saber se o contêiner está em execução.

### 2.3. Acessando o MariaDB

Para acessar o mesmo, faça:

```bash
docker exec -it my_bank mariadb -u root -p
```

Insira sua senha e voilà!

| Argumento | Finalidade |
|---|---|
| `docker exec` | Executa um comando em um contêiner em execução. |
| `-i` | Mantém a entrada padrão aberta. |
| `-t` | Disponibiliza um pseudo-terminal. |
| `my_bank` | Nome do contêiner. |
| `mariadb` | Cliente do banco de dados. |
| `-u root` | Usuário utilizado para acessar o SGBD. |
| `-p` | Solicita a senha do usuário. |

### 2.4. Saindo do MariaDB

Para sair do cliente do banco de dados, utilize:

```sql
quit
```

### 2.5. Desligando o contêiner

Para desligar o contêiner, faça:

```bash
docker stop my_bank
```

Caso queira iniciar novamente o mesmo contêiner, não precisa executar todo o comando de criação novamente.

Basta utilizar:

```bash
docker start my_bank
```

---

## 3. Organização do projeto

O projeto, na versão atual, consta com **4 diretórios e 20 arquivos**, conferidos usando o comando `tree`, no shell Bash.

```bash
tree
```

O diretório atual é representado pelo `.`.

Os diretórios são:

```text
.
├── database/
├── handle_connection/
├── runtime/
└── utilities/
```

### 3.1. database

É nele onde concentro todos os arquivos, módulos Python, responsáveis por cada funcionalidade que o sistema de ouvidoria fará.

Por exemplo, se queres visualizar o conteúdo da tabela, tenho o módulo `show.py`, que lida com essa parte. Se quero deletar algo, o módulo `delete.py` é quem lida com isso.

É aqui que concentro o coração das funcionalidades do programa.

**Documentação técnica:** [database/README.md](database/README.md)

### 3.2. handle_connection

É nesse diretório que concentro os arquivos responsáveis pela criação da conexão e também pela destruição correta dos recursos utilizados.

Ou seja, a parte do projeto que lida com a conexão com o banco de dados, criação do cursor e retorno de ambos é aqui, além do fechamento devido de cada um deles.

**Documentação técnica:** [handle_connection/README.md](handle_connection/README.md)

### 3.3. runtime

Após garantir a conexão, chegou o momento de checar se o database existe, selecionar o mesmo e garantir que a tabela `complains`, por onde irei registrar as reclamações, exista.

Após isso, tenho o `mainloop`, por onde o loop principal do meu projeto irá funcionar.

**Documentação técnica:** [runtime/README.md](runtime/README.md)

### 3.4. utilities

No `utilities`, eu coloquei qualquer função que acredito que possa ser importante, visando a reutilização de código e evitando recodar um monte de vezes a mesma coisa.

Tudo que eu via que poderia ser resumido em uma função de uso geral no projeto, eu codo aqui para simplificar cada tarefa.

**Documentação técnica:** [utilities/README.md](utilities/README.md)

---

## 4. Explicação geral do código

### 4.1. Main — Ponto de entrada do programa

Primeiro ponto, começamos com a `main`.

O módulo principal é executado e o primeiro passo é estabelecer a conexão com o SGBD e garantir a existência do banco de dados `ombudsman` (ouvidor, para indicar a ouvidoria). Se não existir, criamos.

Após isso, o selecionamos, já que, quando acessamos um SGBD sem informar com qual banco de dados queremos nos comunicar, precisamos usar o `USE` para selecionar o mesmo.

```sql
USE ombudsman;
```

Assim, podemos iniciar a operação de criar a tabela `complains` (utilizada para armazenar as reclamações) e, finalmente, podemos ir para o loop principal.

### 4.2. Inicialização segura das variáveis

Como procedimento de segurança, o `cursor` e a `connection` sempre são iniciados com `None` (nenhum, representando a ausência de um valor em Python).

```python
cursor = connection = None
```

Para que, caso a `handle_connection.create()` falhe, ambos estejam como `None` e, com as devidas verificações na função `destroy()`, o código não tente fechar o nada.

Também, tendo dado tudo certo, ao final, eu fecho e seto como `None` ambas as variáveis para evitar uma dupla tentativa de fechamento por meio dessas referências.

### 4.3. Garantia de encerramento com finally

Para garantir que a minha `destroy()` vai ser chamada tanto com o sucesso quanto com o erro, ela é posta no `finally`, que é a parte do `try/except` que é chamada não importando se o código deu bom ou não, durante o fluxo normal de execução e tratamento de exceções.

```python
try:
    ...
except Exception:
    ...
finally:
    ...
```

É uma forma de garantia de que a `destroy()` seja chamada mesmo em situações de erro.

### 4.4. Inicialização do banco de dados e do loop principal

Com isso pronto, temos o `runtime.initializer()`, que garante que o database e a tabela estejam prontos.

Após isso, chamo o meu `runtime.mainloop()`, que inicia o loop principal.

O fluxo geral do programa pode ser representado da seguinte forma:

```text
main
  │
  ├── handle_connection.create()
  │
  ├── runtime.initializer()
  │
  ├── runtime.mainloop()
  │
  └── handle_connection.destroy()
```

### 4.5. Tratamento do encerramento do programa

O usuário pedindo para sair ou dando um `Ctrl + C` (SIGINT) ou um `Ctrl + D` (End Of File), meu programa trata essas situações e fecha com uma mensagem de despedida.

| Forma de encerramento | Exceção tratada em Python |
|---|---|
| Opção de saída do programa | `SystemExit` |
| `Ctrl + C` | `KeyboardInterrupt` |
| `Ctrl + D` | `EOFError`, ao encontrar o fim da entrada durante um `input()`. |

Independentemente dessas formas de encerramento, procuro garantir que o programa seja fechado corretamente e que a conexão e o cursor sejam devidamente tratados.

---

## 5. Organização dos módulos com __init__.py

A propósito, dentro de cada diretório, existe um arquivo chamado:

```text
__init__.py
```

E ele existe para cumprir um propósito importante, que é identificar o diretório como um pacote Python regular e, no meu projeto, informar quais funções serão importadas e disponibilizadas diretamente quando importamos o pacote.

Por exemplo:

```python
import database
import handle_connection
import runtime
import utilities
```

Isso é muito útil por conta de que posso desenvolver uma nova função e ela estar bugada, sem necessariamente impactar no projeto geral, já que somente aquelas que foram selecionadas para importação e utilização irão para o projeto principal, desde que o módulo em desenvolvimento não seja importado direta ou indiretamente.

Além disso, essa organização permite que eu acesse as funções de maneira mais limpa:

```python
database.show()
handle_connection.create()
runtime.initializer()
utilities.show_data()
```

*Os exemplos acima representam a forma de acesso às funções, omitindo os argumentos necessários para sua execução.*

---

## 6. Como foi a preparação e o uso de IA no projeto?

### 6.1. Minha preparação para o desenvolvimento

Primeiramente, a minha preparação foi mais de **80% por meio de densos exercícios** encontrados no site [w3resource](https://www.w3resource.com/python-exercises/), que disponibiliza milhares de exercícios de Python.

Usando a IA para organizar em grandes listas de exercícios e adaptar os exercícios do `sqlite3` para o `mysql-connector-python`, pude aumentar rapidamente minhas habilidades nos mais diversos campos da linguagem.

Além disso, o curso de [Python do Zero ao Avançado, do professor Luiz Otávio Miranda, na Udemy](https://www.udemy.com/course/python-3-do-zero-ao-avancado/), foi de grande contribuição para o entendimento geral da linguagem, professor que, na minha opinião, está entre os melhores nacionalmente para o ensino de Python.

### 6.2. O uso da Inteligência Artificial no projeto

**E quanto ao uso da IA no projeto?**

A IA foi usada principalmente como tira-dúvidas.

#### Organização e importação de módulos

Por exemplo, eu preciso saber como importar um arquivo, módulo Python, para meu programa.

**Como fazer isso?**

Aprendi sobre os diretórios, pacotes e o arquivo `__init__.py` para cada um deles.

#### Validação dos tipos de objetos

Como garantir que o `cursor` e a `connection` são realmente instâncias válidas?

A IA ajudou a entender a análise com o:

```python
MySQLCursorAbstract
MySQLConnectionAbstract
```

Que usei no meu código, fazendo um controle mais rígido e evitando chamar um `execute()` em uma string ou em um inteiro, por exemplo, deixando mais seguro meu código.

#### Controle de transações no banco de dados

A IA também ajudou a entender o funcionamento do autocommit e dos commits implícitos, em que comandos como:

```sql
CREATE
TRUNCATE
```

Nas operações utilizadas no projeto, provocam commits implicitamente, e não temos como dar um `rollback()` para desfazer essas operações, além de não termos a necessidade de fazer um `commit()` explícito.

Isso me ajudou a entender melhor as diferenças entre operações que exigem a confirmação de uma transação e operações que já provocam mudanças por si próprias.

#### Padronização das assinaturas das funções

Ou seja, o uso de IA foi feito para tirar dúvidas e obter sugestões, como na minha assinatura de funções.

**Como posso cancelar o uso da `connection` quando eu não preciso da mesma?**

A IA deu a sugestão do underline (`_`) e de setar como `None` para que a variável não referencie mais a conexão e não possa ser utilizada por meio daquele parâmetro naquela parte do código.

Colocando, inclusive, o `None` como valor default caso nada seja passado, mostrando que estou recebendo apenas para cumprir a assinatura da função.

### 6.3. Uso da IA na documentação

A IA também foi usada para o design desse Markdown.

**O texto original foi escrito por mim e foi pedido para a IA o colocar em Markdown para uma melhor legibilidade do mesmo.**

---

## Autor

**Fernando Ruan**

Estudante de Sistemas de Informação — Unifacisa

1º período
