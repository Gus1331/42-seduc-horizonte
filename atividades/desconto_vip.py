# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    desconto_vip.py                                    :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gustaoli <gustaoli@student.42sp.org.br>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/04 16:04:47 by gustaoli          #+#    #+#              #
#    Updated: 2026/03/04 16:04:51 by gustaoli         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

tipoCliente = input("Tipo de cliente (vip/regular): ").lower()
valorCompra = float(input("Valor da compra: "))

if tipoCliente == "vip" :
    if valorCompra <= 200 :
        print(f"Desconto de 10% aplicado\nValor final: R$ {valorCompra * 0.9}")
    else :
        print(f"Desconto de 20% aplicado\nValor final: R$ {valorCompra * 0.8}")
else :
    if valorCompra <= 200 :
        print(f"Sem desconto\nValor final: R$ {valorCompra}")
    else :
        print(f"Desconto de 10% aplicado\nValor final: R$ {valorCompra * 0.9}")
