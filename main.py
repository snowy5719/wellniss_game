import pygame

'''
    미니 대전 격투 게임
      1:1 AI 대전 격투 게임

    - AI : 근접이면 기본 공격, 원거리면 파동권
    - 필요 애니 : 기본자세, 기본공격, 점프+공격, 파동권, 피격, 사망

    개발 순서
    - 다중 스프라이트 로딩 및 기본자세 애니 구현
    - 키보드를 통한 캐릭터 이동, 점프 구현(양쪽 벽제한 처리)
    - 아군 캐릭터 기본 공격 구현
    - 상대편 AI 캐릭터 기본 구현
    - 아군 기본 공격시 피격 처리
    - 
'''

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
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_ESCAPE:
                running = False

    screen.fill((0, 0, 0))  # 배경을 검은색으로 채우기
    pygame.display.flip()   # 화면 업데이트

# 4. Pygame 종료 및 리소스 해제
pygame.quit()