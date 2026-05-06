import platform
import subprocess

def nome():
    return platform.system()

def ping():
    so = nome()

    if so == 'Windows':
        comando = ["ping", "-4", "-n", "10", "www.google.com.br"]
        terminal = 'cp850'
    elif so == 'Linux':
        comando = ["ping", "-4", "-c", "10", "www.google.com.br"]
        terminal = 'utf-8'
    else: 
        print("Não sei onde estou")
        return

    processo = subprocess.run(comando, capture_output=True, text=True, encoding=terminal)
    saida = processo.stdout
    linhas = saida.strip().split('\n')
    ultima = linhas [-1]

    if so == 'Windows':
        media = ultima.split('=') [-1].split('ms') [0].strip()
        print(f'Média de Ping no Windows: {media} ms')

    elif so == 'Linux':
        valor = ultima.split('=') [1]
        avg = valor.split('/') [1].strip()
        print(f'Média de Ping no Linux: {avg} ms')
    
def main():
    ping()

if __name__ == '__main__':
    main()
