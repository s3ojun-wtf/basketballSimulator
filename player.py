"""
player.py

선수 그리기
"""

import pygame

from settings import *


class Player:

    def __init__(self, x, floor_y, release_height):

        self.x = x
        self.floor_y = floor_y

        # 릴리스 높이(m)
        self.release_height = release_height

        # 화면 좌표(px)
        self.release_y = (
            floor_y -
            release_height * PIXELS_PER_METER
        )

        self.body_color = BLACK

    def update(self):
        pass

    def draw(self, screen):

        # ------------------------
        # 머리
        # ------------------------
        head_radius = 15

        head_x = self.x
        head_y = self.floor_y - 150

        pygame.draw.circle(
            screen,
            self.body_color,
            (head_x, head_y),
            head_radius,
            2
        )

        # ------------------------
        # 몸통
        # ------------------------
        body_top = head_y + head_radius
        body_bottom = self.floor_y - 70

        pygame.draw.line(
            screen,
            self.body_color,
            (self.x, body_top),
            (self.x, body_bottom),
            3
        )

        # ------------------------
        # 팔
        # ------------------------
        shoulder_y = body_top + 25

        # 왼팔
        pygame.draw.line(
            screen,
            self.body_color,
            (self.x, shoulder_y),
            (self.x - 30, shoulder_y + 25),
            3
        )

        # 오른팔 (슈팅 자세)
        pygame.draw.line(
            screen,
            self.body_color,
            (self.x, shoulder_y),
            (
                self.x + 18,
                int(self.release_y)
            ),
            3
        )

        # ------------------------
        # 다리
        # ------------------------
        pygame.draw.line(
            screen,
            self.body_color,
            (self.x, body_bottom),
            (self.x - 20, self.floor_y),
            3
        )

        pygame.draw.line(
            screen,
            self.body_color,
            (self.x, body_bottom),
            (self.x + 20, self.floor_y),
            3
        )

        # ------------------------
        # 릴리스 포인트
        # ------------------------
        pygame.draw.circle(
            screen,
            RED,
            (
                self.x + 18,
                int(self.release_y)
            ),
            5
        )

        font = pygame.font.SysFont(None, 22)

        text = font.render(
            "Release",
            True,
            RED
        )

        screen.blit(
            text,
            (
                self.x + 25,
                int(self.release_y - 20)
            )
        )