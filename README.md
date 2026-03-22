# Monitor de Tentativas de Login Falhas com Notificação por E-mail

## Objetivo
Script em Python que analisa logs de autenticação (`auth.log`) e **envia alertas por e-mail** quando um IP excede um número configurável de tentativas de login falhas.

## Funcionalidades
- 📊 Analisa logs de autenticação em busca de tentativas falhas
- 📧 Envia alertas por e-mail (formato HTML) quando o limite é atingido
- 🚫 Evita enviar múltiplos e-mails para o mesmo IP
- ⚙️ Limite configurável via linha de comando
- 🛡️ Tratamento de erros (arquivo não encontrado, permissão negada)

## Tecnologias
- Python 3
- `argparse` - argumentos de linha de comando
- `re` - expressões regulares para extrair IPs
- `smtplib` - envio de e-mails via SMTP
- `email.mime` - formatação de e-mails em HTML

## Configuração

### 1. Configurar conta de e-mail
- Crie uma conta Gmail para testes (ex: `monitorlogsauth@gmail.com`)
- Ative a **Verificação em duas etapas** (2FA)
- Gere uma **Senha de App** em: https://myaccount.google.com/apppasswords
- Copie a senha de 16 caracteres

### 2. Editar o script
No arquivo `monitor_log.py`, configure suas credenciais:

```python
EMAIL_REMETENTE = "seuemail@gmail.com"
EMAIL_SENHA = "sua_senha_app"  # sem espaços
EMAIL_DESTINATARIO = "email_para_receber_alerta@gmail.com"
```

## Como usar
``` bash
# Uso único.
python3 monitor_log.py -f /var/log/auth.log -l 3

# No arquivo de teste
python3 monitor_log.py -f test-auth.log -l 3
```

<img src="printterminal.png" alt="Description" width="600"/>
<img src="printemail.png" alt="Description" width="600"/>