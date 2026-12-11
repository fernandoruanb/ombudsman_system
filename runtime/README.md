# Runtime — Inicialização e controle do programa

## 1. Initializer — Preparação do banco de dados

Começando a explicar essa parte, eu gostaria de começar pelo `initializer`, pelo motivo de que ele é quem garante que o banco de dados, nossa estrutura que guarda nossas tabelas, exista, seja selecionado e que seja criada a nossa tabela de reclamações, que será por onde iremos registrar e guardar todos os nossos dados.

### 1.1. Entendendo a necessidade do commit()

Muito importante mencionar que, assim como temos o:

```bash
git add
git commit
git push
```

O `mysql-connector-python` bebe de um raciocínio semelhante.

**Por qual motivo?**

Toda vez que damos um `execute()`, dependendo de qual comando SQL estamos dando, podemos ter a exigência de dar um `commit()`, oficializar no banco de dados, ou o comando já provoca essa mudança por si próprio.

### 1.2. DELETE FROM versus TRUNCATE TABLE

Como assim? Temos o exemplo do `DELETE FROM` e do `TRUNCATE TABLE`.

Se quero deletar algo e analisar se eu fiz com exatidão, o `DELETE FROM` é ótimo para isso, por conta de que, se eu tiver algum erro, posso chamar:

```python
connection.rollback()
```

Que retorna, desfazendo o `DELETE` efetuado, desde que a tabela seja transacional e o autocommit esteja desativado.

Agora, se eu usar:

```sql
TRUNCATE TABLE complains;
```

Eu apago os registros que tinha na tabela, com ou sem ter dado um `connection.commit()` para oficializar mudanças no banco de dados.

Nesse caso, não conseguiria utilizar o `rollback()` para desfazer essa operação.

### 1.3. Comandos que não exigem commit()

Comandos como o `CREATE` e o `USE`, utilizados no meu `initializer`, são comandos que não precisam de um `commit()` explícito.

- O `CREATE` provoca um commit implícito nas operações utilizadas no projeto.
- O `USE` apenas seleciona o banco de dados com o qual iremos trabalhar, não necessitando de um commit.

Por isso, você não verá um:

```python
connection.commit()
```

Logo abaixo.

---

## 2. Mainloop — Controle do fluxo principal do programa

Agora, mencionando o `mainloop`, faço as devidas proteções para os tipos e começo usando uma abordagem diferente para exibir cada opção ao usuário.

### 2.1. Utilização de tuplas para exibição do menu

Visando evitar um monte de `prints` consecutivos, eu criei uma tupla por onde, apenas iterando usando um loop `for`, posso printar cada opção.

Isso deixa o código bem mais legível e claro, além de facilitar muito a adição de novo conteúdo.

**Por qual motivo uma tupla?**

Preciso adicionar uma nova funcionalidade enquanto o sistema de ouvidoria estiver em funcionamento? **Não!**

Então, uma tupla é mais indicada a essa situação, por conta de que uma nova funcionalidade só será colocada quando o sistema estiver desligado, dentro da proposta atual do meu projeto.

### 2.2. Mapa de funções — Alternativa ao if/elif/else

Somando a essa prática, ao invés de usar o clássico:

```python
if
elif
else
```

Procurei por uma nova abordagem que fosse mais suave, legível e inteligente.

Para resolver de forma mais limpa, eu montei um **dicionário onde cada chave é uma opção válida que o usuário pode escolher e o valor é uma referência à função, sem que ela seja executada**.

Para que eu possa ter uma regra clara para todas as funções e, com isso, facilitar essa comunicação, todas recebem:

- `cursor`;
- `connection`.

Mesmo que não precisem de um deles, como a minha `database.show`, que não precisa da `connection` por conta de que não irá fazer nenhum `commit()`, só precisando que o `cursor` seja válido.

### 2.3. Convenção para parâmetros não utilizados

**O que faço nessas situações?**

Temos uma convenção em Python que é utilizar o underline (`_`) para o que não queremos usar, informando a outros programadores que não utilizaremos aquilo.

Então, dentro do código, eu já coloco como default o `None`, se eu não receber e, se receber, já seto como `None` logo no início.

Não preciso me preocupar em estar perdendo a conexão, por conta de que a variável é que agora não aponta mais para aquele objeto, mas o objeto ainda continua existindo, enquanto houver outras referências a ele.

---

## 3. Reutilização de código e flexibilização do target

Além disso, visando a reutilização do meu código, funções como o `delete`, `search` e o `update` podem receber o `target` ou não, que irão funcionar.

**Por qual motivo essa estratégia?**

Para que eu as possa reutilizar.

O `delete` chama o `search` para que o usuário possa ver o que ele quis consultar e poder escolher um ID válido para atualização, deleção etc.

Foi visando isso que criei essa funcionalidade de tornar o `target` flexível.

Se a função precisa e não tenho, chamo a utility:

```python
get_target()
```

Que resolve essa chamada e evita consultar linhas vazias, como aquelas que só têm espaços ou tabs.

Dessa forma, não preciso repetir a mesma lógica de obtenção e tratamento do `target` em cada funcionalidade.

---

## 4. Validação das opções do usuário

### 4.1. Limitações do método isdigit()

Outro ponto é que a chamada que eu faço com a checagem da `option` no `mainloop` evita ao máximo o uso do método:

```python
isdigit()
```

Por conta de que ele aceita caracteres como `²`, retornando verdadeiro.

Por exemplo:

```python
"²".isdigit()  # True
```

Para evitar esse tipo de situação, fiz uma análise mais rígida, restringindo o intervalo ASCII dos números, informação consultada pelo comando:

```bash
ascii
```

No Linux Ubuntu.

O intervalo ASCII dos algarismos decimais vai de `48` a `57`, sendo de `49` a `57` para os algarismos de `1` a `9`.

### 4.2. Utilização da função ord()

**Como obtemos o ASCII?**

Usamos a função `ord()`, passando um único caractere como argumento.

Por exemplo:

```python
ord('0')  # 48
ord('1')  # 49
ord('5')  # 53
ord('9')  # 57
```

Por conta disso, a análise em loop, de caractere por caractere, na minha utility:

```python
ensure_is_number()
```

Essa foi minha forma de abordar esse problema e conseguir uma restrição mais precisa, visando ter uma resposta em caso de o usuário passar uma letra, por exemplo.

### 4.3. Eliminando validações desnecessárias

Só que, para resolver esse problema definitivamente, o que eu fiz foi anular a chamada da função `ensure_is_number()`, deixando ela no `utilities`, caso eu precise dela futuramente.

Essa é a função do `utilities`: **fornecer funções para caso precise delas em algum momento.**

Como eu tenho um mapa de funções e uso o método:

```python
get()
```

Para obter uma função para ser executada, se eu não tenho uma função válida retornada, imediatamente isso indica que uma opção inválida foi passada.

### 4.4. Por que não converter a opção para inteiro?

**Ah, mas por qual motivo não colocaste um conversor para inteiro?**

Aí eu pergunto: **preciso disso?**

Aí é o ponto!

Se eu precisasse para acessar um índice, tudo bem, mas, para uma `option`, ela pode ser uma string, e isso torna, inclusive, meu código menos custoso e com menos operações desnecessárias, otimizando o processo.

Não faz sentido adicionar uma operação de conversão se posso trabalhar diretamente com o tipo de dado que já recebi e que atende ao meu propósito.

---

## 5. Encerramento controlado do programa

Está vendo que eu tenho o `database.exit`?

Como não estou dando um `break` para encerrar o loop, eu consigo enviar uma solicitação de encerramento por meio do lançamento de uma exceção própria para isso, que é o:

```python
SystemExit
```

Ao receber a mesma, eu a capturo no primeiro `except` e prossigo com o encerramento limpo do meu programa, saindo do `mainloop` e chamando a minha:

```python
destroy()
```

Que realizará a limpeza do `cursor` e da `connection`.

Dessa forma, consigo solicitar o encerramento do programa a partir de uma funcionalidade que está separada do meu `mainloop`, mantendo o mapa de funções e garantindo a liberação dos recursos utilizados.

---

## 6. Tratamento de erros do MySQL Connector

Ah, sobre os códigos de erro do:

```python
mysql.connector.Error
```

Eu fui descobrindo eles conforme criava situações inusitadas, como tentar se conectar com o SGBD desligado, desligar o SGBD com o programa em execução ou apagar uma tabela no meio da execução.

### 6.1. Situações testadas

| Código de erro | Situação provocada durante os testes |
|---|---|
| `2003` | Tentar se conectar com o SGBD desligado. |
| `2013` | Desligar o SGBD com o programa em execução, tendo conseguido a conexão anteriormente. |
| `1146` | Apagar uma tabela no meio da execução, resultando em uma consulta a uma tabela não existente. |

Assim, consigo dar algumas respostas mais precisas sobre do que se tratava o problema em questão ao usuário.

Ao invés de simplesmente informar que ocorreu um erro, consigo analisar o código retornado pelo `mysql.connector.Error` e fornecer uma mensagem mais apropriada para aquela situação.
