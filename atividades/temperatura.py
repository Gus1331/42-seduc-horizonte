# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    temperatura.py                                     :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gustaoli <gustaoli@student.42sp.org.br>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/04 16:06:40 by gustaoli          #+#    #+#              #
#    Updated: 2026/03/04 16:06:44 by gustaoli         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

temperatura = int(input("Digite a temperatura (°C): "))

if temperatura < 0 or temperatura > 40:
    print("Temperatura extrema! Tome cuidado.")
else :
    print("Temperatura dentro do normal.")
