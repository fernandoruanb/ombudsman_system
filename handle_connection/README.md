# Handle Connection — Gerenciamento da conexão com o banco de dados

No `handle_connection`, tenho duas funções que são responsáveis pelo gerenciamento da conexão com o banco de dados:

- `create()` — Criação da conexão e obtenção do cursor;
- `destroy()` — Encerramento da conexão e do cursor.

## 1. Create — Criação da conexão

A função `create()` cria a conexão e obtém o cursor junto, retornando ambos em uma tupla.

Como quero retornar algo cuja estrutura não deve ser editada, precisa ser imutável, uma **tupla** é uma estrutura de dados mais funcional para esse sentido do que usar uma lista, por exemplo, que é mutável e cujos elementos podem ser mexidos.

Após garantir que me conectei, peço o `cursor` e informo ao usuário que ele conseguiu se conectar.

Caso negativo, informo, pela saída de erro, própria para erros, normalmente associada ao **file descriptor 2 (`stderr`)**, que a conexão falhou.

## 2. Destroy — Encerramento da conexão

No `destroy()`, começo a lidar com mais possibilidades de erro.

### 2.1. Garantia dos tipos de dados recebidos

**Como garantir que o `cursor` e a `connection` são realmente instâncias de `MySQLCursor` e `MySQLConnection`?**

A mesma lógica eu uso em cada parte do meu projeto, que é sempre garantir que estou recebendo os dados corretamente para o propósito que preciso.

Só tentarei fechar um cursor se eu souber que ele realmente é desse tipo.

Para isso, verificamos se os objetos são instâncias dos tipos esperados, utilizando a função:

```python
isinstance()
```

Os tipos de `MySQLCursor` e `MySQLConnection` podem ser encontrados nos módulos `mysql.connector.cursor` e `mysql.connector.connection`, por onde podemos importar:

```python
from mysql.connector.cursor import MySQLCursorAbstract
from mysql.connector.connection import MySQLConnectionAbstract
```

Tratam-se dos dois moldes que podemos usar para identificar cada um.

### 2.2. Por que utilizar classes abstratas?

**E por qual motivo abstrato?**

Por conta de que podem existir diversos tipos de `cursor` e `connection`, e não uma única classe pura `MySQLCursor` ou `MySQLConnection`.

Ao compararmos com o seu modelo mais base, tenho uma garantia muito maior de identificação, mesmo frente à grande quantidade de variações do `cursor` e da `connection`.

Dessa forma, não preciso limitar a minha verificação a uma única implementação específica dessas classes.

### 2.3. Verificação do estado da conexão

Além disso, mesmo garantindo que seja, por exemplo, uma conexão, eu preciso garantir que ela está conectada, por conta de que a mesma pode ter sido cortada.

Para isso, utilizo o método:

```python
connection.is_connected()
```

Caso contrário, mesmo tendo a certeza de que estou trabalhando com uma conexão, estaria tentando fechar aquilo que já está fechado.

Assim, antes de realizar a operação de encerramento, procuro garantir tanto a validade do tipo de objeto recebido quanto o estado da conexão.
