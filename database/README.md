# Database — O coração das funcionalidades do programa

Aqui está o **coração das funcionalidades do programa**. Cada arquivo no `database` corresponde à execução de uma funcionalidade.

## 1. Show — Consulta e exibição de dados

No `show`, o meu objetivo é realizar uma consulta no banco de dados, pegar todos os dados e exibir ao usuário.

Obviamente, isso seria péssimo em grandes empresas, exibir tudo, mas, como nós estamos em um objetivo acadêmico aqui, é totalmente justificável não colocar um `LIMIT` no retorno desses dados.

## 2. Padronização das assinaturas das funções

Como eu já havia explicado anteriormente, principalmente devido à lógica que uso do **mapa de funções**, todas elas seguem a mesma assinatura, regra de negócio, que é receber o `cursor` e a `connection`.

Normalmente, as funcionalidades que eu permito terem a `connection` ativa são aquelas que irão realizar escrita real, oficial, com `commit`, no banco de dados.

As demais que não realizarão essa operação têm o seu campo `connection` descartado, e uso, inclusive, a convenção do underline (`_`) para indicar aos demais programadores que esse campo não será utilizado e, por isso, ele está sendo zerado, não apagando o objeto original, apenas fazendo a variável apontar para o nada (`None`), impossibilitando o uso da `connection` em uma função que não a necessite.

## 3. Verificação prévia do banco de dados

O `show`, como todas as demais funções, sempre consulta primeiramente se o banco contém ou não dados para serem trabalhados.

Se o banco está vazio, cancela imediatamente a operação, assim como tivemos que fazer na **Fase 1**.

## 4. Flexibilização da obtenção do target

Anteriormente, nas funções que precisam de um `target`, eu acabava chamando a minha utility `get_target()` para obter o mesmo e passar para a função.

Depois, eu flexibilizei isso, permitindo tanto passar quanto não.

- Quem precisava receber o `target` e não recebeu, chama a utility `get_target()`;
- Se recebeu, não a chama novamente e trabalha com o que lhe foi informado.

## 5. Consumo dos resultados do cursor

Um ponto importante para ser dito aqui é que toda chamada ao `cursor` que retorna dados precisa ter os seus dados retornados consumidos, senão um erro é lançado, que é o:

```text
InternalError: Unread result found
```

### 5.1. Utilização do fetchone()

Quando eu lanço uma query e sei que o resultado será único, como com:

```sql
SELECT COUNT(*);
```

Ou:

```sql
SELECT VERSION();
```

Eu posso colocar:

```python
cursor.fetchone()[0]
```

Para obter esse resultado.

**Por qual motivo o `0`?**

Por conta de que esses dados são recebidos como uma tupla de um único elemento, como:

```python
(5,)
```

E, para acessar o primeiro elemento dessa tupla, usamos o índice `0`, que, na computação, é o primeiro elemento.

### 5.2. Utilização do fetchall()

Quando uma consulta pode retornar um ou mais dados, faz sentido usarmos:

```python
cursor.fetchall()
```

Com a intenção de receber um ou mais elementos a serem analisados por um loop, como `while` ou `for`.

## 6. Garantia de qualidade nas operações de escrita

Para funções como o `delete` e o `update`, eu faço uma checagem para garantir que:

- Estou realmente deletando o item esperado;
- Teve apenas uma única linha afetada;
- Se atualizei, os dados eram o que eu tinha pedido;
- O mesmo se aplica à adição de um novo item.

Na adição, eu mostro o novo `complaint_id` ao usuário para ele saber, por meio do atributo:

```python
cursor.lastrowid
```

E, se algo não estava como esperado, uso:

```python
cursor.rollback()
```

Para desfazer a operação.

### 6.1. DELETE FROM versus TRUNCATE TABLE

Isso funciona, por exemplo, com o:

```sql
DELETE FROM
```

Por conta de que ele não é automaticamente commitável, como o `TRUNCATE`, considerando uma tabela transacional e o autocommit desativado.

Se eu estivesse usando:

```sql
TRUNCATE TABLE
```

Aí eu já não teria mais como fazer um `rollback`.

Por isso, **é de responsabilidade do programador saber desses detalhes que podem fazer uma grande diferença no final**.

## 7. Reutilização de funções e centralização do output

Como também havia mencionado anteriormente, gosto de reutilizar funções, e o retorno delas cai sempre na `show_data`, mesmo para quem retorna `None`.

A `utilities.show_data()` apenas ignora se não vê algo útil para printar.

Foi minha forma de **centralizar o output em um único lugar**.

## 8. Validação das entradas do usuário

Quando o usuário insere um índice, eu pego o resultado da consulta e analiso se a opção, confirmando se era numérica realmente, é igual a um dos índices listados.

- Se for, a consulta procede;
- Se não for, lanço opção inválida imediatamente.

É assim que decidi fazer essa operação de tratamento enquanto estava codando o projeto.

## 9. Controle de transações — Commit e Rollback

O `commit()` somente é realizado após a confirmação dos dados, por uma garantia de qualidade.

Cenários como mais de uma linha afetada ou nenhuma afetada são propriamente tratados na análise, assegurando que o:

```python
connection.commit()
```

E o:

```python
cursor.rollback()
```

Sejam chamados apenas quando necessário.
