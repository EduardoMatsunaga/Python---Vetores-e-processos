import platform
import subprocess

def so():
    return platform.system()

def filhos(comando):
    subprocess.run(comando, shell=True)

def main():
    sistema  = so() 
    while True:
        print(f'\n Gerenciador de Processos ({sistema}) "')
        print('1 para listar processos')
        print('2 para matar por PID')
        print('3 para matar por nome')
        print('9 para encerrar a aplicação')
        opcao = input('Escolha uma opção: ')

        if opcao == '1':
            if sistema == 'Windows':
                cmd = 'TASKLIST /FO TABLE' 
            else: 
                cmd = 'ps - ef'
            filhos (cmd)
        
        elif opcao == '2':
            pid = input('Digite o PID do processo: ')
            if sistema == 'Windows':
                cmd = f"TASKKILL /PID {pid}"
            else: 
                cmd = f"kill -9 {pid}"
            filhos(cmd)
        
        elif opcao == '3':
            nome = input("Digite o nome do processo: ")
            if sistema == 'Windows':
                cmd = f"TASKKILL /IM {nome}"
            else: 
                cmd = f"pkill -f {nome}"
            filhos(cmd)
        
        elif opcao == '9':
            print("Encerrando aplicação...")
            break
        else: 
            print('Numero invalido!')
        
if __name__ == '__main__':
    main()
