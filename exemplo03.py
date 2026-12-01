
for i in range(3):
    print(f'Número {i}')
    print('\nMédia de produção por funcionários')
    print(40*'-')

    try:
        total_de_produtos= float(input('Vendidos: '))
        vendecores= int(input('Qtd de Vendedores: '))

        media= total_de_produtos / vendecores
        print(f'Média de produtos vendidos por funcionário: {media:.2f}')

    except (ValueError, ZeroDivisionError):
        print('\nErro: Digite apenas números e não divida por zero.') # Trata letras, símbolos e divisão por zero.

    except KeyboardInterrupt:
        print('\nErro: O usuário interrompeu a execução do programa.') # esse erro ocorre quando o usuário interrompe a execução do programa com Ctrl + C.  