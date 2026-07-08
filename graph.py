"""
graph.py

포물선 그래프 출력
"""

import matplotlib.pyplot as plt

from settings import *
from physics import generate_points, get_goal, get_vertex


def show_graph(trajectory):

    # 포물선 좌표 생성
    points = generate_points(trajectory)

    xs = [p[0] for p in points]
    ys = [p[1] for p in points]

    # 시작점
    start_x = 0
    start_y = trajectory["c"]

    # 골대
    goal_x, goal_y = get_goal()

    # 꼭짓점
    vertex_x, vertex_y = get_vertex(trajectory)

    plt.figure(
        num="3점슛 포물선 그래프",
        figsize=(10, 6)
    )

    # 포물선
    plt.plot(
        xs,
        ys,
        color=GRAPH_COLOR,
        linewidth=3,
        label="Trajectory"
    )

    # 시작점
    plt.scatter(
        start_x,
        start_y,
        color="green",
        s=80,
        label="Release Point"
    )

    # 골대
    plt.scatter(
        goal_x,
        goal_y,
        color="red",
        s=80,
        label="Hoop"
    )

    # 최고점
    plt.scatter(
        vertex_x,
        vertex_y,
        color="orange",
        s=100,
        label="Vertex"
    )

    # 최고점 안내선
    plt.axvline(
        vertex_x,
        linestyle="--",
        color="gray",
        alpha=0.5
    )

    plt.axhline(
        vertex_y,
        linestyle="--",
        color="gray",
        alpha=0.5
    )

    plt.title("Basketball 3-Point Shot Trajectory")

    plt.xlabel("Horizontal Distance (m)")
    plt.ylabel("Height (m)")

    plt.xlim(-0.5, THREE_POINT_DISTANCE + 0.5)
    plt.ylim(0, vertex_y + 1)

    plt.grid(True)

    # 표준형 식
    a = trajectory["a"]
    h = trajectory["vertex_x"]
    k = trajectory["vertex_y"]

    equation = (
        f"y = {a:.3f}(x - {h:.2f})² + {k:.2f}"
    )

    plt.text(
        0.98,
        0.95,
        equation,
        transform=plt.gca().transAxes,
        fontsize=11,
        ha="right",
        va="top",
        bbox=dict(
            facecolor="white",
            edgecolor="black",
            alpha=0.8
        )
    )

    plt.legend()

    plt.show()