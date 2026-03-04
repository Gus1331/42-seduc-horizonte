# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    semaforo.py                                        :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gustaoli <gustaoli@student.42sp.org.br>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/04 16:06:23 by gustaoli          #+#    #+#              #
#    Updated: 2026/03/04 16:06:26 by gustaoli         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

cor = input("Digite a cor do semáforo: ").lower()

if cor == "verde" :
    print("Siga ")
elif cor == "amarelo" :
    print("Atenção")
elif cor == "vermelho" :
    print("Pare")
else :
    print("Cor inválida")
