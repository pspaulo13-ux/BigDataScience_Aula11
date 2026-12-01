print('\nMédia de produção por funcionários')
print(40*'-')

try:
    total_de_produtos= float(input('Vendidos: '))
    vendecores= int(input('Qtd de Vendedores: '))

    media= total_de_produtos / vendecores    

except Exception as e: # Captura qualquer exceção que não seja tratada pelos blocos anteriores.
    print(f'\nErro inesperado: {e}') # Exibe a mensagem de erro da exceção capturada.

else:
    print(f'Média de produtos vendidos por funcionário: {media:.2f}')

finally:
    print('\nOperação finalizada.') # Esse bloco é executado independentemente de ocorrer ou não uma exceção.

print('\nFim do programa.')

 