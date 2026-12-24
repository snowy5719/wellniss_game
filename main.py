import pygame
import player
import input

'''
    미니 대전 격투 게임
      1:1 AI 대전 격투 게임

    - AI : 근접이면 기본 공격, 원거리면 파동권
    - 필요 애니 : 기본자세, 기본공격, 점프+공격, 파동권, 피격, 사망

    개발 순서
    - 다중 스프라이트 로딩 및 기본자세 모션
    - 키보드를 통한 캐릭터 이동, 점프(큐처리)
    - 아군 캐릭터 기본 공격(충돌처리)
    - 피격
    - 적AI
'''

# 1. Pygame 초기화
pygame.init()
clock = pygame.time.Clock()

# 2. 게임 창(화면) 설정
screen = pygame.display.set_mode((1200, 800))
pygame.display.set_caption("게임 제목")

ryu = player.Player("Ryu")
ryu.load()
frame = 0.0
x = 0

inputMgr = input.InputManager()

# 3. 메인 게임 루프
running = True
while running:
    dt = clock.tick(60) / 1000  # 지난 프레임 이후 시간(초) 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # 창 닫기 버튼 클릭 시
            running = False
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_ESCAPE:
                running = False

    keys = pygame.key.get_pressed()
    ryu.velocity = pygame.math.Vector2(0.0, 0.0)
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        ryu.velocity += pygame.math.Vector2(-2.0, 0.0)
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        ryu.velocity += pygame.math.Vector2(2.0, 0.0)
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        ryu.velocity += pygame.math.Vector2(0.0, 2.0)
        ryu.target = pygame.math.Vector2(0.0, 100.0)
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        ryu.velocity += pygame.math.Vector2(0.0, -1.0)

    inputMgr.push(keys)
    inputMgr.update()

    frame = (frame + dt) # 초당 8프레임
    x = (x + 120 * dt) % 640 # 초당 120픽셀 이동
    screen.fill((85, 170, 255)) # 배경을 검은색으로 채우기
    ryu.render(screen, frame)
    pygame.display.flip() # 화면 업데이트

# 4. Pygame 종료 및 리소스 해제
pygame.quit()