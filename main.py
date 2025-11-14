import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from random import choice
from utils import *

# Global variables

TOTAL_ITERACTIONS = 3
nc_wins           = 0
c_wins            = 0

# Defining figures, axes and respective proportions

fig  = plt.figure(figsize=(12, 8))

ax1  = fig.add_axes(rect_proportions(left_percentage=0.1, 
                                     bottom_percentage=0.25, 
                                     width=0.3,
                                     height=0.5))

ax2  = fig.add_axes(rect_proportions(left_percentage=0.6,
                                     bottom_percentage=0.5,
                                     width=0.3,
                                     height=0.3))

ax3  = fig.add_axes(rect_proportions(left_percentage=0.6,
                                     bottom_percentage=0.07,
                                     width=0.3,
                                     height=0.3))

bars = ax1.bar(x=["Sem trocar", "Após trocar"], height=[nc_wins, c_wins], width=0.5, color=["red", "green"])

# Changing figure and axes properties

plt.ion()
ax1.set_title("Visualização do problema de Monty Hall")
ax1.set_xlabel("Comparação de vitórias")
ax1.set_ylabel("Quantidade de vitórias")

ax2.set_title("Simulação caso não troque de porta")
ax3.set_title("Simulação caso troque de porta")
ax2.set_axis_off()
ax3.set_axis_off()

# x-spaces equally spacing the rectangles.

patches_for_ax2        = [ax2.add_patch(create_rect(coords=(x, 0.5), width=0.2, height=0.4)) for x in [0, 0.4, 0.8]]
patches_for_ax3        = [ax3.add_patch(create_rect(coords=(x, 0.5), width=0.2, height=0.4)) for x in [0, 0.4, 0.8]]
ax2_choice, ax3_choice = [mpatches.Circle(xy=(0, 0), radius=0.05, color="yellow") for _ in range(2)]

ax2.add_patch(ax2_choice)
ax3.add_patch(ax3_choice)

# TODO
# CLEAN YOUR MF CODE GNG
# TOO MUCH SHI GOING ON

for i in range(TOTAL_ITERACTIONS):
    doors        = [1, 2, 3]
    correct_door = choice(doors)
    door_index   = doors.index(correct_door)

    not_change_result, not_change_choice = not_change(doors, correct_door)
    change_result, change_choice         = change(doors, correct_door)

    [(patchax2.set_color("blue"), patchax3.set_color("blue")) 
     for patchax2,patchax3 in zip(patches_for_ax2, patches_for_ax3)]
    ax2_choice.set_visible(False)
    ax3_choice.set_visible(False)
    
    fig.canvas.draw()
    plt.pause(0.5)

    # 0.1 sets the circle exactly between the bar, since they have
    # 0.2 width. 0.4 since every bar is separated by 0.4 units.
    # 0.8 for y axis just because it looks good

    ax2_choice.set_visible(True)
    ax3_choice.set_visible(True)
    ax2_choice.set_center((0.1 + 0.4*doors.index(not_change_choice), 0.8))
    ax3_choice.set_center((0.1 + 0.4*doors.index(change_choice), 0.8))

    fig.canvas.draw()
    plt.pause(1)

    if not_change_result:
        nc_wins += 1
    if change_result:
        c_wins  += 1

    for j in range(len(patches_for_ax2)):
        if j == door_index:
            patches_for_ax2[j].set_color("green")
            patches_for_ax3[j].set_color("green")
        else:
            patches_for_ax2[j].set_color("red")
            patches_for_ax3[j].set_color("red")

    bars[0].set_height(nc_wins)
    bars[1].set_height(c_wins)

    ax1.legend(handles = [mpatches.Patch(color="black")],
              labels=[f"Quantidade de iterações: {i+1}/{TOTAL_ITERACTIONS}"])
    ax1.set_ylim(0, max(nc_wins, c_wins) + 20)

    fig.canvas.draw()
    plt.pause(1)

ax1.bar_label(bars, 
             labels=[f"{nc_wins} vitórias", f"{c_wins} vitórias"], )

plt.pause(10)