# Monitor de Tentativas de Login Falhas

## Objetivo
Script em Python que analisa logs de autenticação (auth.log) e alerta quando um IP excede um número configurável de tentativas de login falhas.

## Tecnologias
- Python 3
- argparse
- Expressões regulares (re)

## Como usar
```bash
python3 monitor_log.py -f caminho/para/auth.log -l 5

