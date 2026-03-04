# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    classificador.py                                   :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gustaoli <gustaoli@student.42sp.org.br>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/04 16:02:56 by gustaoli          #+#    #+#              #
#    Updated: 2026/03/04 16:03:01 by gustaoli         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

nota = int(input("Digite a nota (0 a 10): "))

if nota < 4 :
    print("Reprovado")
elif nota < 6 :
    print("Recuperação")
elif nota < 8:
    print("Aprovado")
else :
    print ("Aprovado com distinção")

