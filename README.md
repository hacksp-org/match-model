# match-model

Um modelinho para descobrir quem tem a ver com você, a partir de tags. Feito em Python com NumPy.

## Rodando

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Estrutura

```
data/tags.json       tags por categoria
data/profiles.json   perfis inventados, para testar
match/data.py        carrega e valida os dados
match/model.py       o modelo (é aqui que se programa)
main.py              roda o match
tests/               testes dos dados (`python -m unittest`)
```

## O desafio

Implemente as três funções de `match/model.py`:

1. `vectorize`: transforma as tags de uma pessoa em um vetor.
2. `similarity`: compara dois vetores.
3. `best_matches`: ordena os perfis do mais parecido para o menos parecido.

## Tags e perfis

Para criar uma tag, adicione em uma categoria de `data/tags.json`, sem acento e sem repetir.
Para criar um perfil, adicione em `data/profiles.json` usando só tags que existem.

## Privacidade

Este repositório é público. Não coloque dados de pessoas reais nele. Para testar com
amigos, use um arquivo `data/*.local.json` (ignorado pelo git) e peça permissão a eles.
