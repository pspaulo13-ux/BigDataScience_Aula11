saldo_inicial = 1000
print(f'Saldo inicial: R$ {saldo_inicial:.2f}')

try:
    saque = float(input('O valor minimo para saque é de R$ 10.00. \nDigite o valor do saque: '))
    operacao = saldo_inicial - saque
    
    if saque < 10:
       operacao = saldo_inicial
       print('O valor do saque é menor que o permitido.')
       

    elif saque > saldo_inicial:
        operacao = saldo_inicial
        print('O valor do saque é maior que o saldo disponível.')    

  
    else:
        print(f'Saque realizado com sucesso!\nSaldo atual: R$ {operacao:.2f}')

except ValueError:
    print('\nErro: Digite um valor numérico válido.')


finally:
    print('\nOperação finalizada.')
