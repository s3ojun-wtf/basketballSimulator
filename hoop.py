"""
hoop.py

골대 그리기
"""

import pygame

from settings import *


class Hoop:

    def __init__(self):
        self.result = ""
        self.rim_x = HOOP_X
        self.rim_y = HOOP_Y

        self.radius = RIM_RADIUS * PIXELS_PER_METER

        self.scored = False

    def update(self, ball):

        if ball.scored:
            return

        # 공이 내려오는 중인지 확인
        falling = ball.y > ball.prev_y

        if not falling:
            return

        dx = abs(ball.x - self.rim_x)
        dy = abs(ball.y - self.rim_y)

        # 림 안쪽을 통과했는지 판정
        if dx < self.radius and dy < ball.radius:

            ball.scored = True
            self.result = "성공!"
        
        if ball.finished and not ball.scored:
            self.result = "실패ㅋ"

    def draw(self, screen):

        # =====================
        # 지지대
        # =====================
        pygame.draw.line(
            screen,
            GRAY,
            (BACKBOARD_X + 15, FLOOR_Y),
            (BACKBOARD_X + 15, HOOP_Y - 120),
            8
        )

        # =====================
        # 백보드
        # =====================
        pygame.draw.rect(
            screen,
            WHITE,
            (
                BACKBOARD_X,
                HOOP_Y - 60,
                12,
                120
            )
        )

        # =====================
        # 림
        # =====================
        pygame.draw.line(
            screen,
            RED,
            (
                self.rim_x - self.radius,
                self.rim_y
            ),
            (
                self.rim_x + self.radius,
                self.rim_y
            ),
            5
        )

        # =====================
        # 골망
        # =====================
        net_height = 40
        net_width = self.radius * 1.6

        left = self.rim_x - net_width / 2
        right = self.rim_x + net_width / 2

        bottom_y = self.rim_y + net_height

        # 양 옆
        pygame.draw.line(
            screen,
            WHITE,
            (left, self.rim_y),
            (left + 10, bottom_y),
            2
        )

        pygame.draw.line(
            screen,
            WHITE,
            (right, self.rim_y),
            (right - 10, bottom_y),
            2
        )

        # 세로줄
        for i in range(5):

            x = left + i * (net_width / 4)

            pygame.draw.line(
                screen,
                WHITE,
                (x, self.rim_y),
                (x, bottom_y),
                1
            )

        # 가로줄
        for i in range(1, 5):

            y = self.rim_y + i * (net_height / 5)

            pygame.draw.line(
                screen,
                WHITE,
                (left + 3, y),
                (right - 3, y),
                1
            )

        # =====================
        # 림 높이 표시
        # =====================
        font = pygame.font.SysFont(None, 24)

        text = font.render(
            f"{RIM_HEIGHT:.2f} m",
            True,
            BLACK
        )

        screen.blit(
            text,
            (
                self.rim_x + 25,
                self.rim_y - 20
            )
        )

        # =====================
        # 결과 출력
        # =====================

        if self.result != "":

            font = pygame.font.SysFont("malgungothic", 50)

            if self.result == "성공!":
                color = GREEN
            else:
                color = RED

            text = font.render(
                self.result,
                True,
                color
            )

            screen.blit(text, (30, 80))