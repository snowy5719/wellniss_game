import pygame

# 1. Pygame 초기화
pygame.init()

# 2. 게임 창(화면) 설정
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("게임 제목")

# 3. 메인 게임 루프
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # 창 닫기 버튼 클릭 시
            running = False

    screen.fill((0, 0, 0))  # 배경을 검은색으로 채우기
    pygame.display.flip()   # 화면 업데이트

# 4. Pygame 종료 및 리소스 해제
pygame.quit()