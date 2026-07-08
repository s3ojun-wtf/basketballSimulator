"""
physics.py

농구공의 포물선(이차함수) 계산
"""

import numpy as np

from settings import *


def calculate_release_height(height_cm):
    """
    키(cm)를 받아 릴리스 높이(m)를 계산
    """
    height = height_cm / 100

    release_height = height + ARM_LENGTH + JUMP_HEIGHT

    return release_height


def calculate_trajectory(release_height):
    

    # --------------------------
    # 세 점 설정
    # --------------------------

    x1, y1 = 0.0, release_height

    x2, y2 = THREE_POINT_DISTANCE * 0.55, 4.51

    x3, y3 = THREE_POINT_DISTANCE, RIM_HEIGHT

    # --------------------------
    # 행렬 생성
    # --------------------------

    A = np.array([
        [x1**2, x1, 1],
        [x2**2, x2, 1],
        [x3**2, x3, 1]
    ])

    B = np.array([
        y1,
        y2,
        y3
    ])

    # --------------------------
    # a,b,c 계산
    # --------------------------

    a, b, c = np.linalg.solve(A, B)

    return {
        "a": a,
        "b": b,
        "c": c,
        "vertex_x": -b / (2 * a),
        "vertex_y": c - (b ** 2) / (4 * a)
    }

def get_y(x, trajectory):
    """
    x에서의 높이
    """

    a = trajectory["a"]
    b = trajectory["b"]
    c = trajectory["c"]

    return a * x * x + b * x + c


def generate_points(trajectory):
    """
    그래프용 좌표 생성
    """

    xs = np.linspace(
        0,
        THREE_POINT_DISTANCE,
        GRAPH_POINTS
    )

    points = []

    for x in xs:

        y = get_y(x, trajectory)

        points.append((x, y))

    return points


def meter_to_pixel_x(x):
    return PLAYER_X + x * PIXELS_PER_METER


def meter_to_pixel_y(y):
    return FLOOR_Y - y * PIXELS_PER_METER


def generate_pixel_points(trajectory):
    """
    pygame에서 사용할 좌표
    """

    result = []

    for x, y in generate_points(trajectory):

        px = meter_to_pixel_x(x)
        py = meter_to_pixel_y(y)

        result.append((px, py))

    return result


def get_vertex(trajectory):
    return (
        trajectory["vertex_x"],
        trajectory["vertex_y"]
    )


def get_goal():
    """
    골대 좌표
    """

    return (
        THREE_POINT_DISTANCE,
        RIM_HEIGHT
    )