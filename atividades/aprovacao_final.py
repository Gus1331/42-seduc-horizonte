# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    aprovacao_final.py                                 :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gustaoli <gustaoli@student.42sp.org.br>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/04 16:02:31 by gustaoli          #+#    #+#              #
#    Updated: 2026/03/04 17:31:17 by gustaoli         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

nota1 = int(input("Nota de Matemática: "))
nota2 = int(input("Nota de Português: "))
nota3 = int(input("Nota de Ciências: "))
frequencia = int(input("Frequência (%): "))

media = (nota1 + nota2 + nota3) / 3

print(f"Média final: {media:.1f}")

if media < 6 and frequencia < 75 :
    print("Situação: Reprovado por nota e frequência insuficientes.")
elif media < 6 :
    print("Situação: Reprovado por nota insuficiente.")
elif frequencia < 75 :
    print("Situação: Reprovado por frequência insuficiente.")
else :
    print("Situação: Aprovado")
