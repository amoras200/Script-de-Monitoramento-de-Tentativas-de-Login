#!/usr/bin/env python3
import argparse
import re
import sys
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

# ============================================================
# CONFIGURAÇÕES DE E-MAIL
# ============================================================
EMAIL_REMETENTE = "monitorlogsauth@gmail.com"
EMAIL_SENHA = "hcouvnqpzmiwbswj"
EMAIL_DESTINATARIO = "monitorlogsauth@gmail.com"  # altere para o e-mail que deseja receber os alertas
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
# ============================================================

def enviar_email(ip, tentativas, limite):
    """Envia e-mail de alerta"""
    assunto = f"🚨 ALERTA DE SEGURANÇA - IP {ip}"
    corpo = f"""
    <html>
    <body>
        <h2>🔔 Alerta de Tentativas de Login Falhas</h2>
        <p><strong>IP suspeito:</strong> {ip}</p>
        <p><strong>Tentativas falhas:</strong> {tentativas}</p>
        <p><strong>Limite configurado:</strong> {limite}</p>
        <p><strong>Data/Hora:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        <hr>
        <p>⚠️ Este IP pode estar tentando um ataque de força bruta.</p>
        <p>Recomendação: Bloquear este IP no firewall ou investigar.</p>
    </body>
    </html>
    """
    
    msg = MIMEMultipart()
    msg['From'] = EMAIL_REMETENTE
    msg['To'] = EMAIL_DESTINATARIO
    msg['Subject'] = assunto
    msg.attach(MIMEText(corpo, 'html'))
    
    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAIL_REMETENTE, EMAIL_SENHA)
        server.send_message(msg)
        server.quit()
        print(f"📧 E-mail enviado para {EMAIL_DESTINATARIO} sobre IP {ip}")
        return True
    except Exception as e:
        print(f"❌ Erro ao enviar e-mail: {e}")
        return False

def monitorar(log_file, limite=3):
    """Analisa o log e envia alertas"""
    tentativas_falhas = {}
    alertas_enviados = set()  # Para não enviar múltiplos alertas para o mesmo IP
    
    try:
        with open(log_file, 'r') as f:
            for linha in f:
                if "Failed password" in linha:
                    match = re.search(r'from (\d+\.\d+\.\d+\.\d+)', linha)
                    if match:
                        ip = match.group(1)
                        tentativas_falhas[ip] = tentativas_falhas.get(ip, 0) + 1
                        
                        if tentativas_falhas[ip] >= limite and ip not in alertas_enviados:
                            print(f"⚠️ ALERTA: IP {ip} excedeu {limite} tentativas!")
                            enviar_email(ip, tentativas_falhas[ip], limite)
                            alertas_enviados.add(ip)
        
        return tentativas_falhas
    except FileNotFoundError:
        print(f"❌ Arquivo não encontrado: {log_file}")
        return {}
    except PermissionError:
        print(f"❌ Permissão negada para ler: {log_file}")
        print("   Tente: sudo python3 monitor_log.py -f /var/log/auth.log")
        return {}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Monitora tentativas de login falhas")
    parser.add_argument("-f", "--file", default="/var/log/auth.log", help="Arquivo de log")
    parser.add_argument("-l", "--limit", type=int, default=3, help="Limite de tentativas")
    args = parser.parse_args()
    
    resultados = monitorar(args.file, args.limit)
    print("\n Resumo:", resultados)
