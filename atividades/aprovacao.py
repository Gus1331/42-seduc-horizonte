# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    aprovacao.py                                       :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gustaoli <gustaoli@student.42sp.org.br>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/04 16:03:11 by gustaoli          #+#    #+#              #
#    Updated: 2026/03/04 16:03:15 by gustaoli         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

nota = input("Digite a nota: ")
freq = input("Digite a frequência (%): ")

if float(nota) >= 6 and float(freq) >= 75 :
    print("Aprovado")
else :
    print("Reprovado")
