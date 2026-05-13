# Jogo de Adivinhação em Python

Este projeto é um jogo simples de adivinhação desenvolvido em **Python**.

O programa gera um número aleatório entre 0 e 5, e o jogador precisa tentar descobrir qual foi o número escolhido pelo computador. A cada tentativa, o sistema informa se o número secreto é maior ou menor que o palpite digitado.

## Funcionalidades

- Gera um número aleatório entre 0 e 5
- Permite que o jogador tente até acertar
- Valida se o valor digitado é um número inteiro
- Valida se o número está dentro do intervalo permitido
- Informa se o número secreto é maior ou menor
- Conta a quantidade de tentativas
- Pergunta se o jogador deseja jogar novamente
- Exibe mensagens coloridas no terminal

## Tecnologias utilizadas

- Python

## Regras do jogo

- O computador escolhe um número aleatório entre 0 e 5
- O jogador digita um palpite
- Se o palpite for menor que o número secreto, o jogo informa que o número é maior
- Se o palpite for maior que o número secreto, o jogo informa que o número é menor
- O jogo continua até o jogador acertar
- Ao final, o programa mostra a quantidade de tentativas usadas

## Como executar o projeto

1. Clone este repositório:

```bash
git clone https://github.com/reelmalaquias/jogo-adivinhacao-python.git
```

2. Acesse a pasta do projeto:

```bash
cd jogo-adivinhacao-python
```

3. Execute o arquivo principal:

```bash
python main.py
```

## Exemplo de uso

```text
-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=
Vou pensar em um número entre 0 e 5
-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

Qual número eu pensei entre 0 e 5? 2
PROCESSANDO...
Você errou! O número secreto é maior.

Qual número eu pensei entre 0 e 5? 4
PROCESSANDO...
Parabéns! Você acertou!
Você precisou de 2 tentativa(s).

Deseja jogar novamente? [S/N]: N

Obrigado por jogar! Até a próxima.
```

## Conceitos praticados

Neste projeto foram praticados os seguintes conceitos:

- Importação de bibliotecas
- Geração de números aleatórios com `randint`
- Entrada de dados com `input`
- Conversão de valores com `int`
- Estruturas condicionais `if`, `elif` e `else`
- Laços de repetição com `while`
- Criação e uso de funções
- Validação de dados
- Tratamento de erros com `try` e `except`
- Uso de constantes
- Contador de tentativas
- Formatação de mensagens no terminal
- Uso de cores ANSI no terminal

## Estrutura do projeto

```text
jogo-adivinhacao-python/
│
├── main.py
├── README.md
└── .gitignore
```

## Objetivo de aprendizado

Este projeto faz parte dos meus estudos iniciais em programação com Python.

O objetivo é praticar lógica de programação, validação de dados, estruturas de repetição e organização de código, criando projetos simples para meu portfólio no GitHub.

## Autor

Desenvolvido por **Rafael Alves Malaquias**.

- GitHub: [reelmalaquias](https://github.com/reelmalaquias)
- LinkedIn: [Rafael Malaquias](https://www.linkedin.com/in/rafael-malaquias-7a819214b/)