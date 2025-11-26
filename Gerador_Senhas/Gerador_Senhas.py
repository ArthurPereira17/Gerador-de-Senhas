import random
import string

def gerar_senha(comprimento=12):
    """Gera uma senha aleatória segura"""
    caracteres = string.ascii_letters + string.digits + string.punctuation
    senha = ''.join(random.choice(caracteres) for _ in range(comprimento))
    return senha

def main():
    print("=== GERADOR DE SENHAS ===")
    try:
        comprimento = int(input("Digite o comprimento da senha: "))
        quantidade = int(input("Quantas senhas gerar? "))
        
        print("\nSenhas geradas:")
        for i in range(quantidade):
            senha = gerar_senha(comprimento)
            print(f"{i+1}. {senha}")
            
    except ValueError:
        print("Por favor, digite números válidos!")

if __name__ == "__main__":
    main()