# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    consumo.py                                         :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gustaoli <gustaoli@student.42sp.org.br>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/04 16:04:33 by gustaoli          #+#    #+#              #
#    Updated: 2026/03/04 16:04:36 by gustaoli         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

distancia = float(input("Distância percorrida (km): "))
combustivel = float(input("Combustível consumido (L): "))

consumo = distancia / combustivel

print(f"Consumo: {consumo:.2f} km/L")

if consumo < 8 :
    print("Classificação: Alto Consumo")
elif consumo < 12 :
    print("Classificação: Moderado")
elif consumo < 16 :
    print("Classificação: Econômico")
else :
    print("Classificação: Muito econômico")
