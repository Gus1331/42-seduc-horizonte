# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    aprovado.py                                        :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gustaoli <gustaoli@student.42sp.org.br>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/04 16:02:39 by gustaoli          #+#    #+#              #
#    Updated: 2026/03/04 16:02:40 by gustaoli         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

num1 = input("Digite a nota: ")

if float(num1) < 6:
    print("Reprovado")
else:
    print("Aprovado")
