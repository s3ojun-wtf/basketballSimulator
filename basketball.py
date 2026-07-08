"""
basketball.py

농구공 클래스
"""

import pygame

from settings import *
from physics import generate_pixel_points


class Basketball:

    def __init__(self, trajectory):

        # 포물선 좌표 (픽셀)
        self.path = generate_pixel_points(trajectory)

        # 현재 위치 인덱스
        self.index = 0

        # 시작 위치
        self.x, self.y = self.path[0]

        # 발사 여부
        self.launched = False

        # 공 반지름
        self.radius = BALL_RADIUS

        # 색상
        self.color = BALL_COLOR

        # 이동 속도
        self.speed = 2

        # 애니메이션 종료 여부
        self.finished = False

        self.prev_y = self.y
        self.scored = False

    def launch(self):
        """공 발사"""

        if not self.launched:
            self.launched = True
            self.finished = False
            self.index = 0

    def reset(self):
        """공 위치 초기화"""

        self.launched = False
        self.finished = False
        self.index = 0

        self.x, self.y = self.path[0]
        self.scored = False

    def update(self, dt):

        if not self.launched:
            return

        if self.finished:
            return

        self.index += self.speed


        #...
        if self.index >= int(len(self.path) * 0.8):
            self.x += 2
            self.y += 5
            
            #바닥에 닿으면 종료
            if self.y >= FLOOR_Y - self.radius:
                self.y = FLOOR_Y - self.radius
                self.finished = True
            return

        """
        if self.index >= len(self.path):

            self.index = len(self.path) - 1
            self.finished = True
            return
        """

        self.prev_y = self.y
        self.x, self.y = self.path[int(self.index)]

    def draw(self, screen):

        # 공
        pygame.draw.circle(
            screen,
            self.color,
            (int(self.x), int(self.y)),
            self.radius
        )

        # 공 무늬
        pygame.draw.circle(
            screen,
            BLACK,
            (int(self.x), int(self.y)),
            self.radius,
            2
        )

        pygame.draw.line(
            screen,
            BLACK,
            (int(self.x - self.radius), int(self.y)),
            (int(self.x + self.radius), int(self.y)),
            2
        )

        pygame.draw.line(
            screen,
            BLACK,
            (int(self.x), int(self.y - self.radius)),
            (int(self.x), int(self.y + self.radius)),
            2
        )
