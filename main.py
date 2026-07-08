import pygame
import sys

from settings import *
from player import Player
from basketball import Basketball
from hoop import Hoop
from court import Court
from physics import calculate_trajectory
from graph import show_graph


def get_height():
    """사용자 키 입력"""
    while True:
        try:
            height = float(input("키(cm)를 입력하세요 : "))
            if 120 <= height <= 230:
                return height
            print("120~230 사이의 값을 입력해주세요.")
        except ValueError:
            print("숫자를 입력해주세요.")


def main():

    # ----------------------------
    # 키 입력
    # ----------------------------
    height = get_height()

    # 릴리스 높이 계산
    release_height = height / 100 + ARM_LENGTH + JUMP_HEIGHT

    # 포물선 계산
    trajectory = calculate_trajectory(release_height)

    # 그래프 출력
    show_graph(trajectory)

    # ----------------------------
    # pygame 초기화
    # ----------------------------
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("3-Point Shot Simulator Made By 이서준")

    clock = pygame.time.Clock()

    # 객체 생성
    court = Court()
    hoop = Hoop()

    player = Player(
        PLAYER_X,
        FLOOR_Y,
        release_height
    )

    ball = Basketball(trajectory)

    running = True

    while running:

        dt = clock.tick(FPS) / 1000

        # ----------------------------
        # 이벤트 처리
        # ----------------------------
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    running = False

                # 스페이스바 발사
                if event.key == pygame.K_SPACE:
                    ball.launch()

                # R키 리셋
                if event.key == pygame.K_r:
                    ball.reset()
                    hoop.result = ""

        # ----------------------------
        # 업데이트
        # ----------------------------
        ball.update(dt)
        hoop.update(ball)

        # ----------------------------
        # 화면 그리기
        # ----------------------------
        screen.fill(BACKGROUND_COLOR)

        court.draw(screen)

        hoop.draw(screen)

        player.draw(screen)

        ball.draw(screen)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    
    main()