"""
court.py

농구 코트 그리기
"""

import pygame

from settings import *


class Court:

    def __init__(self):
        pass

    def draw(self, screen):

        # =====================
        # 바닥
        # =====================
        pygame.draw.rect(
            screen,
            (205, 170, 120),
            (0, FLOOR_Y, WIDTH, HEIGHT - FLOOR_Y)
        )

        # =====================
        # 코트 라인
        # =====================
        pygame.draw.line(
            screen,
            WHITE,
            (0, FLOOR_Y),
            (WIDTH, FLOOR_Y),
            4
        )

        # =====================
        # 3점 라인
        # =====================
        pygame.draw.line(
            screen,
            BLUE,
            (PLAYER_X, FLOOR_Y),
            (HOOP_X, FLOOR_Y),
            2
        )

        # =====================
        # 릴리스 위치
        # =====================
        pygame.draw.circle(
            screen,
            GREEN,
            (PLAYER_X, FLOOR_Y),
            6
        )

        # =====================
        # 거리 표시
        # =====================
        font = pygame.font.SysFont(None, 28)

        text = font.render(
            f"{THREE_POINT_DISTANCE:.2f} m",
            True,
            BLACK
        )

        text_rect = text.get_rect(
            center=(
                (PLAYER_X + HOOP_X) // 2,
                FLOOR_Y + 25
            )
        )

        screen.blit(text, text_rect)

        # =====================
        # 눈금(1m마다)
        # =====================
        for i in range(int(THREE_POINT_DISTANCE) + 1):

            x = PLAYER_X + i * PIXELS_PER_METER

            pygame.draw.line(
                screen,
                GRAY,
                (x, FLOOR_Y - 8),
                (x, FLOOR_Y + 8),
                2
            )

            meter = font.render(
                str(i),
                True,
                BLACK
            )

            meter_rect = meter.get_rect(
                center=(x, FLOOR_Y + 45)
            )

            screen.blit(meter, meter_rect)

        # =====================
        # 제목
        # =====================
        title_font = pygame.font.SysFont("malgungothic", 36)

        title = title_font.render(
            "Basketball 3-Point Court Made By 이서준 / @s3ojun.wtf",
            True,
            BLACK
        )

        screen.blit(title, (20, 20))