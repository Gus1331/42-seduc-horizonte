# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    faixa_etaria.py                                    :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gustaoli <gustaoli@student.42sp.org.br>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/04 16:05:25 by gustaoli          #+#    #+#              #
#    Updated: 2026/03/04 16:05:26 by gustaoli         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

idade = int(input("Digite a idade: "))

if idade >= 18 and idade <= 65 :
    print("Em idade economicamente ativa.")
else :
    print("Fora da faixa economicamente ativa.")
