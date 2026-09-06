# � Estudos de Programação - Hugo

Este diretório reúne os principais aprendizados em Python, JavaScript e MySQL, com exercícios práticos, mini projetos e exemplos de lógica de programação. Ele foi organizado para servir como material de revisão, consulta rápida e base para estudos futuros.

## 🎯 Objetivo da pasta

A pasta Estudos funciona como um caderno de aprendizagem, contendo:

- exercícios básicos e intermediários;
- exemplos de lógica de programação;
- criação de sistemas simples com entrada de dados do usuário;
- manipulação de dados em estruturas como listas, dicionários e variáveis;
- integração com banco de dados relacional;
- prática com validação, condicionais, loops, funções e controle de fluxo.

---

## 1. Python

### Conceitos praticados

A área de Python desta pasta focou em fundamentos essenciais para programação e automação. Os principais temas abordados foram:

- variáveis e tipos de dados;
- entrada e saída de dados com input() e print();
- condicionais com if, elif e else;
- operadores lógicos e comparativos;
- loops com while;
- funções com def;
- uso de return para devolver valores;
- validação de dados;
- listas e processamento de elementos;
- dicionários para armazenar dados estruturados;
- manipulação de arquivos e diretórios com os e listdir();
- estruturas para criar menus e sistemas interativos.

### Arquivos principais

#### validacao_senha.py

Exemplo de validação de senha com regra simples:

- senha deve ter no mínimo 8 caracteres;
- a senha não pode ser 12345678;
- o usuário repete a tentativa até inserir uma senha válida.

Esse exercício trabalha:

- funções;
- condicionais;
- repetição com while;
- validação de entrada.

#### return.py

Demonstrou o uso de funções que retornam valores booleanos para validar login.

Exemplo de lógica:

- verificar se o login contém @ e .com;
- confirmar se a senha é igual a 1234;
- retornar True ou False;
- usar essa resposta em um if para permitir ou negar o acesso.

Esse arquivo é importante para entender:

- declaração de função;
- uso de return;
- comparação e lógica booleana;
- validação de credenciais.

#### while_funcao.py

Mostra a estrutura do loop while com validação de entrada. A ideia principal é repetir a pergunta até que o usuário informe um valor válido.

Esse exemplo reforça:

- repetição controlada;
- uso do break para encerrar o loop;
- tratamento de erro em entrada numérica.

#### listas_funcao_repeticao.py

Este arquivo é um excelente exemplo de organização de lógica em sistema bancário simplificado.

Ele explora:

- função para processar valores de depósito e saque;
- while True para manter o programa em execução;
- lista historico para guardar transações;
- função sum() para calcular saldo acumulado;
- estrutura de menu interativo.

Esse tipo de script é muito útil para aprender como separar responsabilidades em código.

#### consulta_os.py

Exercício de automação de visão de arquivos com a biblioteca os.

A lógica foi:

- escolher uma pasta;
- usar os.listdir() para listar todos os itens dentro dela;
- percorrer a lista com for;
- imprimir cada nome encontrado.

Esse exemplo introduz:

- manipulação de diretórios;
- iteração com for;
- uso de bibliotecas padrão do Python.

#### busca_clientes.py

Este arquivo simula um sistema de consulta de clientes de uma clínica.

Ele trabalha com:

- autenticação básica de login e senha;
- lista de clientes em formato de dicionários;
- função search_clients() para buscar por nome;
- menu com opções de consulta;
- comparação de strings ignorando espaços e letras maiúsculas/minúsculas.

Estruturas importantes aqui:

- dicionários;
- listas;
- loops;
- funções;
- normalização de texto.

#### Sistema_banco_GPT.py

Este é o exemplo mais completo de sistema bancário em Python da pasta.

Ele inclui:

- validação de nome do usuário;
- autenticação por número de acesso e senha;
- menu com opções: saldo, depósito, saque, sair e transferência;
- variável saldo fixa inicial;
- uso de while para manter o sistema em execução;
- validações de valor e saldo insuficiente;
- lógica de transferências.

Esse arquivo é uma referência importante para quem quer estudar:

- menus interativos;
- controle de fluxo;
- validação de entrada do usuário;
- lógica financeira básica;
- organização de código em um ambiente de terminal.

### Conceitos centrais de Python aprendidos

Ao longo dos exercícios, foram praticados os seguintes pilares:

1. Entrada e saída
   - input() para receber dados;
   - print() para exibir mensagens e resultados.

2. Condicionais
   - if, elif, else para decisões com base em condições.

3. Repetição
   - while para repetir blocos até a condição mudar;
   - for para percorrer listas e coleções.

4. Funções
   - reutilização de código;
   - encapsulamento de regras e validações;
   - uso de parâmetros e return.

5. Estruturas de dados
   - listas: armazenar sequência de itens;
   - dicionários: armazenar pares chave-valor;
   - variáveis numéricas e textuais.

6. Validação de dados
   - verificar senha;
   - confirmar saldo;
   - impedir valores negativos e inválidos.

---

## 2. JavaScript

### Conceitos praticados

A pasta de JavaScript contém um exemplo básico, mas importante, de lógica de programação orientada a objetos e funções.

#### sistemaBanco.js

Este arquivo implementa um pequeno sistema bancário em JavaScript com:

- objeto conta;
- propriedade titular;
- propriedade saldo;
- função depositar(conta, valor);
- função saque(conta, valor);
- validação para evitar saldo negativo;
- uso de template literals para montar mensagens dinâmicas.

A lógica do arquivo mostra como:

- criar objetos com propriedades;
- alterar valores internos do objeto;
- criar funções reutilizáveis;
- usar condicionais para controlar ações;
- apresentar mensagens com o valor atualizado do saldo.

### Exemplo prático do JavaScript estudado

```javascript
let conta = {
    titular: "Ana",
    saldo: 150
};

function depositar(conta, valor) {
    conta.saldo = conta.saldo + valor;
    console.log(`Depósito de ${valor} realizado. Novo saldo: ${conta.saldo}`);
}

function saque(conta, valor) {
    if (conta.saldo >= valor) {
        conta.saldo -= valor;
        console.log(`Saque de ${valor} realizado com sucesso! Novo saldo: ${conta.saldo}`);
    } else {
        console.log("Saldo insuficiente!");
    }
}
```

Esse exemplo é essencial para compreender:

- objetos em JavaScript;
- operadores aritméticos;
- funções;
- estruturas condicionais;
- atualização de estado interno.

---

## 3. MySQL Workbench

### Conceitos praticados

A pasta de banco de dados aborda a criação e manipulação de estruturas de dados em MySQL, com foco em modelos de uma clínica estética.

Os principais tópicos estudados foram:

- criação de banco de dados;
- uso do comando USE;
- criação de tabelas;
- definição de colunas e tipos;
- chaves primárias (PRIMARY KEY);
- auto incremento (AUTO_INCREMENT);
- NOT NULL e UNIQUE;
- DEFAULT e CURRENT_TIMESTAMP;
- inserção de registros com INSERT INTO;
- leitura de dados com SELECT;
- filtros com WHERE;
- alteração de tabela com ALTER TABLE;
- relacionamentos entre tabelas com FOREIGN KEY;
- uso de enumeração com ENUM;
- estrutura de dados com datas e horários.

### Arquivos principais

#### criacao_banco_e_lista.sql

Cria o banco clinica_estetica e mostra os bancos disponíveis com SHOW DATABASES.

É um exemplo importante para entender:

- criação de banco;
- seleção de banco atual;
- visualização do ambiente do servidor.

#### table.sql

Exemplo simples de criação da tabela clientes.

A tabela inclui:

- id como chave primária;
- nome obrigatória;
- telefone obrigatório;
- criado_em com data e hora automáticas.

Esse arquivo ensina como estruturar uma tabela básica em SQL.

#### clientes_inserts_e_consultas.sql

Mostra como inserir clientes e consultar informações.

Exemplos de comandos aprendidos:

- INSERT INTO clientes (nome, telefone) VALUES (...);
- SELECT * FROM clientes;
- SELECT nome, telefone FROM clientes;
- SELECT * FROM clientes WHERE id = 2;

Esses comandos são fundamentais para consultas em banco de dados.

#### clientes_add_cpf.sql

Exercício de alteração de estrutura da tabela.

A instrução ALTER TABLE foi usada para adicionar a coluna cpf, com:

- VARCHAR(14);
- NOT NULL;
- UNIQUE.

Esse arquivo demonstra como evoluir o esquema de um banco sem destruir os registros existentes.

#### alteracao_tabela.sql

Versão complementar da alteração da tabela, com foco em ajustar esquema e validar a estrutura com DESCRIBE.

#### INSER_SELECT.sql

Exercício complementar para inserir registros e consultar resultados com filtros simples.

#### FOREING_KEY.sql

Mostra a criação da tabela agendamentos, que faz relacionamento com clientes e servicos.

A lógica de chaves estrangeiras foi aplicada em:

- cliente_id referenciando clientes(id);
- servico_id referenciando servicos(id);
- garantia de integridade referencial.

Esse arquivo é importante para quem está aprendendo como conectar tabelas relacionadas.

#### agendamento_servicos_modelo.sql

Este é um dos exemplos mais completos da pasta.

Ele cria:

- tabela administrador;
- tabela servicos;
- tabela agendamentos;

A tabela agendamentos inclui:

- data_agendamento;
- hora_inicio;
- hora_fim;
- status com enumeração;
- criado_em automático;
- relacionamento com clientes e serviços.

Além disso, insere exemplos de procedimentos e um usuário administrador.

Esse arquivo é excelente para revisar:

- modelagem de banco;
- relações entre tabelas;
- enumerações;
- boas práticas de organização em SQL.

---

## 4. Banco de dados: conceitos importantes revisados

### Estrutura básica

```sql
CREATE TABLE clientes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    telefone VARCHAR(20) NOT NULL,
    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

Esse trecho resume vários conceitos importantes:

- CREATE TABLE: cria a tabela;
- INT: número inteiro;
- AUTO_INCREMENT: gera valor automático;
- PRIMARY KEY: identifica o registro;
- VARCHAR: texto com tamanho máximo;
- NOT NULL: campo obrigatório;
- DATETIME: guarda data e hora;
- DEFAULT CURRENT_TIMESTAMP: preenche automaticamente a data e hora.

### Relacionamentos

```sql
FOREIGN KEY (cliente_id) REFERENCES clientes(id)
```

Esse comando estabelece uma relação entre tabelas, garantindo que o valor da chave estrangeira corresponda a um registro existente na tabela referenciada.

### Inserção de dados

```sql
INSERT INTO clientes (nome, telefone) VALUES
('Maria Silva', '(31) 99999-1111');
```

### Consulta simples

```sql
SELECT * FROM clientes WHERE id = 2;
```

Esse tipo de comando é usado para:

- buscar registros com filtro;
- verificar dados cadastrados;
- validar o conteúdo do banco.

---

## 5. Caminho de aprendizagem observado

Os exercícios desta pasta mostram uma progressão natural de estudo:

1. Lógica de programação básica
   - variáveis;
   - condicionais;
   - loops;
   - funções.

2. Estruturas e organização de código
   - listas;
   - dicionários;
   - menus;
   - validações.

3. Aplicações práticas
   - sistema financeiro;
   - consulta de clientes;
   - automação de diretórios.

4. Banco de dados
   - criação de tabelas;
   - relações;
   - consulta de registros;
   - organização de dados.

Essa sequência é muito importante porque forma uma base sólida para evoluir para projetos mais complexos e para desenvolvimento web, APIs e sistemas completos.

---

## 6. Dicas de revisão

Para estudar novamente com eficiência, vale revisar nesta ordem:

- Python básico: input, print, if, while, def, return;
- estruturas de dados: listas e dicionários;
- JavaScript: objetos, funções e condicionais;
- SQL: CREATE TABLE, INSERT, SELECT, WHERE, ALTER TABLE, FOREIGN KEY;
- reforçar a lógica de menus e validações;
- praticar pequenos projetos com autenticação e dados em memória;
- depois evoluir para banco de dados real e sistemas mais completos.

---

## 7. Conclusão

A pasta Estudos representa a base inicial de aprendizado em programação e banco de dados. Ela reúne exercícios simples, porém fundamentais, que ajudam a consolidar:

- lógica de programação;
- organização de código;
- resolução de problemas;
- manipulação de dados;
- modelagem de sistemas básicos;
- compreensão de banco de dados relacionais.

É um material valioso para futuras consultas, revisões e aprofundamento em desenvolvimento de software.

---

## 🔎 Referência rápida

Se quiser revisar em ordem prática, comece por:

- Python: validacao_senha.py, return.py, while_funcao.py, listas_funcao_repeticao.py, Sistema_banco_GPT.py
- JavaScript: sistemaBanco.js
- MySQL: table.sql, clientes_inserts_e_consultas.sql, agendamento_servicos_modelo.sql, FOREING_KEY.sql

Esse conjunto de arquivos funciona como um guia de estudo e base de referência para projetos futuros.

