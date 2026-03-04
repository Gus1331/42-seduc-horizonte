# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    desconto.py                                        :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gustaoli <gustaoli@student.42sp.org.br>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/04 16:04:58 by gustaoli          #+#    #+#              #
#    Updated: 2026/03/04 16:04:59 by gustaoli         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

valorCompra = input("Valor da compra: ")

valorDesconto = float(valorCompra) * 0.9

if float(valorCompra) > 100:
    print(f"Desconto de 10% aplicado\nValor final: R$ {valorDesconto}")
else :
    print(f"Sem desconto.\nValor final: R$ {float(valorCompra)}")
