# Utilities — Centralização e reutilização de funções auxiliares

Chegando aqui, temos o `utilities`, que é o diretório das utilidades. É aqui que eu concentro qualquer função que está sendo útil no projeto ou que poderá se tornar útil em algum momento.

## 1. Print on Screen — Centralização do output

No `print_on_screen`, eu tenho a minha `show_data()`, e ela é quem vai centralizar o output dos dados do meu programa.

**Por qual motivo?**

Fica mais fácil gerenciar como tudo vai funcionar em apenas um arquivo.

Se a saída for uma lista, tupla ou conjunto, eu quero printar os três campos que são:

- `complaint_id`;
- `subject`;
- `created_at`.

São esses os campos que as funções de consulta retornam.

Se eu quiser adicionar mais campos na minha tabela, utilizando um `DEFAULT` quando necessário, posso usar o:

```sql
ALTER TABLE
ADD COLUMN
```

O novo dado não será mostrado automaticamente, o que considero um ponto positivo da `show_data()`, já que os programadores podem selecionar o que desejam printar, exibir para o usuário.

Dessa forma, posso alterar a estrutura do banco de dados sem necessariamente alterar a forma como os dados são apresentados ao usuário.

## 2. Check Items — Validação de dados

No meu `check_items`, é onde eu deixo a minha:

```python
ensure_is_number()
```

Que garante que algo contém apenas os algarismos permitidos por meio da consulta aos valores ASCII.

### 2.1. O problema do isdigit()

O problema do `isdigit()` é que ele checa além do que eu preciso, como analisando se o `²` é número e retornando `True`.

```python
"²".isdigit()  # True
```

Logo, não sendo adequado para a garantia do intervalo específico de algarismos ASCII em uma string.

### 2.2. Validação por meio do ASCII

Analiso usando a função `ord()`, passando caractere por caractere, garantindo que estejam no intervalo de `49` a `57`.

| Caractere | Valor ASCII |
|---|---:|
| `0` | 48 |
| `1` | 49 |
| `2` | 50 |
| `3` | 51 |
| `4` | 52 |
| `5` | 53 |
| `6` | 54 |
| `7` | 55 |
| `8` | 56 |
| `9` | 57 |

Dessa forma, consigo ter uma restrição mais precisa sobre quais caracteres desejo aceitar durante a validação.

## 3. Get Target — Reutilização da obtenção de alvos

O `get_target()` é apenas uma função simples que pergunta ao usuário por um alvo de pesquisa.

Criei a mesma para evitar várias vezes ter que digitar manualmente a mesma lógica.

Portanto, criei uma função para ser reutilizada nesses casos.

Assim, funcionalidades como o `search`, `delete` e `update` podem utilizar a mesma função quando precisarem obter um `target` do usuário, evitando a repetição de código e facilitando sua manutenção.
