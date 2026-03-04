# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    calculadora.py                                     :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gustaoli <gustaoli@student.42sp.org.br>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/04 16:02:48 by gustaoli          #+#    #+#              #
#    Updated: 2026/03/04 16:03:22 by gustaoli         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

num1 = int(input("Primeiro número: "))
num2 = int(input("Segundo número: "))

op = input("Operação (+, -, *, /): ")

if op == "+" :
    print(f"Resultado: {num1 + num2}")
elif op == "-" :
    print(f"Resultado: {num1 - num2}")
elif op == "*" :
    print(f"Resultado: {num1 * num2}")
elif op == "/" :
    if num2 == 0:
        print("Erro: divisão por zero não é permitida.")
    else :
        print(f"Resultado: {(num1 / num2):.1f}")
else :
    print("Operação inválida.")

