import matplotlib
matplotlib.use('TkAgg')  # Use a safer backend to avoid the warning

import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Knight's tour path
knights_path = [
    (0, 0), (2, 1), (4, 0), (6, 1), (7, 3), (6, 5), (7, 7), (5, 6),
    (7, 5), (6, 7), (4, 6), (2, 7), (0, 6), (1, 4), (0, 2), (1, 0),
    (3, 1), (5, 0), (7, 1), (6, 3), (7, 0), (5, 1), (7, 2), (6, 0),
    (4, 1), (2, 0), (0, 1), (1, 3), (0, 5), (2, 6), (4, 7), (6, 6),
    (7, 4), (5, 5), (3, 6), (1, 7), (0, 4), (1, 6), (3, 7), (5, 7),
    (7, 6), (6, 4), (4, 5), (2, 4), (0, 3), (1, 1), (3, 0), (5, 2),
    (4, 3), (2, 2), (0, 3), (1, 5), (0, 7), (2, 5), (4, 4), (3, 2),
    (1, 2), (0, 0), (2, 3), (4, 2), (6, 2), (5, 3), (3, 4), (1, 5)
]

fig, ax = plt.subplots(figsize=(6, 6))

def draw_board():
    for x in range(8):
        for y in range(8):
            color = 'white' if (x + y) % 2 == 0 else 'gray'
            rect = plt.Rectangle((y, 7 - x), 1, 1, facecolor=color)
            ax.add_patch(rect)

def update(frame):
    ax.clear()
    draw_board()
    for idx in range(frame + 1):
        x, y = knights_path[idx]
        ax.text(y + 0.5, 7 - x + 0.5, str(idx + 1), color='red',
                ha='center', va='center', fontsize=8)
    if frame > 0:
        for i in range(frame):
            x1, y1 = knights_path[i]
            x2, y2 = knights_path[i + 1]
            ax.plot([y1 + 0.5, y2 + 0.5], [7 - x1 + 0.5, 7 - x2 + 0.5], 'blue')

    ax.set_xlim(0, 8)
    ax.set_ylim(0, 8)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title("Knight's Tour Animation")
    ax.set_aspect('equal')

ani = animation.FuncAnimation(fig, update, frames=len(knights_path), interval=300, repeat=False)
plt.show()
