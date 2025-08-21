def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Erro: Divisão por zero não é permitida."
    return a / b

def calculator():
    print("Bem-vindo à Calculadora!")
    
    while True:
        print("\nEscolha uma operação:")
        print("1. Adição")
        print("2. Subtração")
        print("3. Multiplicação")
        print("4. Divisão")
        
        try:
            choice = int(input("Digite o número da operação (1/2/3/4): "))
            if choice not in [1, 2, 3, 4]:
                print("Escolha inválida. Tente novamente.")
                continue
        except ValueError:
            print("Entrada inválida. Por favor, insira um número.")
            continue
        
        try:
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
            
            if choice == 1:
                result = add(num1, num2)
            elif choice == 2:
                result = subtract(num1, num2)
            elif choice == 3:
                result = multiply(num1, num2)
            elif choice == 4:
                result = divide(num1, num2)
            
            print(f"Resultado: {result}")
        except ValueError:
            print("Entrada inválida. Por favor, insira números válidos.")
            continue
        
        while True:
            another_operation = input("Deseja realizar outra operação? (s/n): ").lower()
            if another_operation == 's':
                break
            elif another_operation == 'n':
                print("Obrigado por usar a calculadora!")
                return
            else:
                print("Entrada inválida. Por favor, responda com 's' ou 'n'.")

if __name__ == "__main__":
    calculator()
