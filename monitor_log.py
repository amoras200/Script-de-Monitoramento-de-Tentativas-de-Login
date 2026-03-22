#!/usr/bin/env python3
import argparse
import re
import sys

def monitorar(log_file, limite=3):
    tentativas_falhas = {}
    with open(log_file, 'r') as f:
        for linha in f:
            if "Failed password" in linha:
                # Extrair IP
                match = re.search(r'from (\d+\.\d+\.\d+\.\d+)', linha)
                if match:
                    ip = match.group(1)
                    tentativas_falhas[ip] = tentativas_falhas.get(ip, 0) + 1
                    if tentativas_falhas[ip] >= limite:
                        print(f"ALERTA: IP {ip} excedeu {limite} tentativas de login falhas!")
                        # Aqui você poderia enviar e-mail, logar, etc.
    return tentativas_falhas

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Monitora tentativas de login falhas")
    parser.add_argument("-f", "--file", default="/var/log/auth.log", help="Arquivo de log")
    parser.add_argument("-l", "--limit", type=int, default=3, help="Limite de tentativas")
    args = parser.parse_args()
    
    resultados = monitorar(args.file, args.limit)
    print("Resumo:", resultados)