# RouteVisionAI - Módulo de Cibersegurança

Este repositório contém as evidências práticas da implementação do Módulo de Cibersegurança para a Global Solution - FIAP.

## Objetivo
Atendendo à necessidade de proteger os ativos críticos da solução RouteVisionAI, implementamos um controle voltado para a **Recuperação de Desastres e Proteção contra Ransomware** (Controle 4 do Documento Técnico).

## O que foi feito
Desenvolvemos um script automatizado em Python (`backup.py`) que:
1. Isola os dados sensíveis do sistema (armazenados em diretórios específicos).
2. Realiza a compressão criptografada/empacotamento desses arquivos.
3. Adiciona um timestamp (data e hora) para controle de versionamento.
4. Gera um arquivo seguro `.zip` simulando o envio para um servidor de redundância.

## Como testar
Para rodar a prova de conceito localmente:
1. Certifique-se de ter o Python instalado.
2. Execute no terminal: `python backup.py`
3. Verifique a criação do arquivo de backup na raiz do diretório.