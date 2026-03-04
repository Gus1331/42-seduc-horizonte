# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    dobro.py                                           :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gustaoli <gustaoli@student.42sp.org.br>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/04 16:05:06 by gustaoli          #+#    #+#              #
#    Updated: 2026/03/04 16:05:09 by gustaoli         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

num = input("Digite um número: ")

print(f"O tipo de dado antes da conversão é: {type(num)}")
print(f"O tipo de dado antes da conversão é: {type(float(num))}")

print(f"O dobro de {float(num)} é {float(num) * 2}")
