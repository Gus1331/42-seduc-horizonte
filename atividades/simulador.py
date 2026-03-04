# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    simulador.py                                       :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gustaoli <gustaoli@student.42sp.org.br>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/04 16:06:36 by gustaoli          #+#    #+#              #
#    Updated: 2026/03/04 16:06:37 by gustaoli         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

tipoCliente = input("Tipo de cliente (vip/regular): ").lower()
quantidadeItems = int(input("Quantidade de itens: "))
precoUnitario = float(input("Preço unitário: "))
tipoFrete = input("Tipo de frete (padrao/expresso): ").lower()

total = quantidadeItems * precoUnitario

print(f"\n--- Resumo da Compra ---\nSubtotal: R$ {total:.1f}")

if tipoCliente == "vip" :
    print(f"Desconto VIP (10%): - R$ {total * 0.1}")
    total *= 0.9
    print(f"Valor após desconto VIP: R${total}")

if quantidadeItems > 5 :
    print(f"Desconto por volume (5%): - R$ {total * 0.05}")
    total *= 0.95
    print(f"Valor após descontos: R$ {total}")

if total > 300 :
    print("Frete: grátis (compra acima de R$ 300)")
elif tipoFrete == "expresso" :
    print("Frete expresso: R$ 30.0")
    total += 30
else :
    print("Frete padrão: R$ 15.0")
    total += 15

print(f"Total final: R$ {total}")
