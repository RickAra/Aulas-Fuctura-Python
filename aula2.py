#Uma concessionária de motos revende uma moto acrescidos 26% referidos a 
# impostos, 2% referente ao seguro, 8% do lucro da revendedora e 1% da comissão 
# do vendedor. Sabendo-se que estas porcentagens são calculadas com relação ao 
# preço de fábrica (preço que a revendedora compra a moto), desenvolva um 
# programa que calcule o preço de venda desta moto na concessionária. 

#ENTRADA

# 

#VERDADEIRO OU FALSO?

# cupom = input('Digite o cupom: ')

# if cupom == 'Fuctura1':
#     print(f'você ganhou 15% de desconto ')
# elif cupom == 'fuctura2':
#     print(f'você ganhou 20% de desconto')
# else:
#     print('Seu cumpom não valido ')

# 

idade = int(input("Digite sua idade: "))

if idade == 18:
    print('Você tem 18 anos ')
elif idade <= 17:
    print('Você é menor de idade ')
elif 17 <=  idade <= 70:
    print('Você é um idoso')
else:
    print('Você é o velhinho muito forte!!!')

