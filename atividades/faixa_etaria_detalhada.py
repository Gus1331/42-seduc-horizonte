# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    faixa_etaria_detalhada.py                          :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gustaoli <gustaoli@student.42sp.org.br>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/04 16:05:17 by gustaoli          #+#    #+#              #
#    Updated: 2026/03/04 16:05:20 by gustaoli         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

idade = int(input("Digite a idade: "))

if idade < 0:
    print("Idade inválida.")
elif idade <= 11 :
    print("Criança")
elif idade <= 17 :
    print("Adolescente")
elif idade <= 59 :
    print("Adulto")
else :
    print("Idoso")
