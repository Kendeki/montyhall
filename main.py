import matplotlib.pyplot as plt
from random import choice
from numpy import array
from time import sleep 
from utils import *

TOTAL_INTERACTIONS = 1000


nc_wins = 0
c_wins = 0

fig = plt.figure(figsize=(8,4))
ax = fig.add_axes([0.2, 0.2, 0.7, 0.7])
color = ["red", "green"]

plt.ion()
ax.set_title("Vizualização do problema de Monty Hall")
ax.set_xlabel("Comparação de vitórias")
ax.set_ylabel("Quantidade de vitórias")

for _ in range(TOTAL_INTERACTIONS):
    doors = array([1, 2, 3])
    correct_door = choice(doors)

    if not_change(doors, correct_door):
        nc_wins += 1
    if change(doors, correct_door):
        c_wins += 1

    ax.bar(["Sem trocar", "Após trocar"], [nc_wins, c_wins], width=0.5, color=color)
    ax.set_ylim(0, max(nc_wins, c_wins) + 10, emit=False)
    fig.canvas.draw()
    plt.pause(0.05)


    

# escolher porta aleatoria
# mudar porta
# checar se ganhou ou nao
# retorna true se sim e false se nao