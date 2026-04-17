import os
os.environ["SDL_VIDEODRIVER"] = "dummy"

import pygame
pygame.init()
pygame.display.set_mode((480, 720))

import sys
sys.path.append(r"d:\Chance\Car_Dodging_Game\cargame")

from game import CarGame, EnemyCar

def run_simulation():
    game = CarGame()
    # 강제로 게임 상태를 'playing'으로 변경
    game.state = "playing"
    
    print("1. 시뮬레이션 시작 (초기 상태 검증)")
    for _ in range(60):
        game.update(1/60.0)
    
    print(f"   -> 1초 경과 후 적 수: {len(game.enemies)}")
    
    print("2. 스페이스바(레이저) 발사 시뮬레이션")
    # 키보드 이벤트 강제 주입
    pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE))
    game.handle_events()
    print(f"   -> 발사 직후 레이저 개수: {len(game.lasers)}")
    
    print("3. 적중 및 폭발(파티클) 효과 로직 시뮬레이션")
    # 플레이어 정면에 가상의 적을 배치
    enemy = EnemyCar(pygame.Rect(game.player.rect.centerx - 20, game.player.rect.centery - 100, 40, 40), 50, (255,0,0))
    game.enemies.append(enemy)
    
    # 2초간 시뮬레이션 (레이저가 적을 파괴할 때까지 수행)
    for _ in range(120):
        game.update(1/60.0)
        
    print(f"   -> 레이저가 파괴되었는가? 레이저 잔여 수: {len(game.lasers)}")
    print(f"   -> 파티클(폭발) 생성 여부: 잔여 파티클 수 {len(game.particles)}")
    print(f"   -> 점수 증가 확인: 현재 점수 {game.score}")
    
    print("4. 메모리/랜더링(Draw) 에러 검증 (나무, 레이저 그리기 등)")
    try:
        game.draw()
        print("   -> Draw() 함수 구동 성공 (시각적 오류 없음)")
    except Exception as e:
        print(f"   -> Draw() 에러 발생: {e}")

run_simulation()
pygame.quit()
