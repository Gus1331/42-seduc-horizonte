# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    comparador.py                                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gustaoli <gustaoli@student.42sp.org.br>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/04 16:04:26 by gustaoli          #+#    #+#              #
#    Updated: 2026/03/04 16:04:27 by gustaoli         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

lojaA = input("Preço na Loja A: ")
lojaB = input("Preço na Loja B: ")

if float(lojaA) < float(lojaB):
    print("Loja A é mais barata.")
else :
    print("Loja B é mais barata ou tem o mesmo preço.")
