"""자동차 피하기 게임의 핵심 로직 (트랜스포머 FINAL 에디션)"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass, field

import pygame

import settings

# ─────────────────────────────────────
#  유틸: 도형으로 자동차/로봇/보스 그리기
# ─────────────────────────────────────

def draw_decepticon(surface: pygame.Surface, rect: pygame.Rect, body_color: tuple) -> None:
    """디셉티콘 졸개 - 뾰족한 우주 전투기 외형"""
    cx = rect.centerx
    pygame.draw.polygon(surface, body_color, [
        (cx, rect.y), (rect.right, rect.y + 30),
        (rect.right - 10, rect.bottom), (rect.x + 10, rect.bottom),
        (rect.x, rect.y + 30)
    ])
    pygame.draw.polygon(surface, (150, 50, 255), [
        (cx, rect.y + 15), (rect.right - 8, rect.y + 35), (rect.x + 8, rect.y + 35)
    ])
    for ox in (rect.x, rect.right - 6):
        pygame.draw.rect(surface, (40, 40, 50), (ox, rect.y + 25, 6, 20), border_radius=2)
        pygame.draw.circle(surface, (255, 50, 50), (ox + 3, rect.y + 25), 3)


def draw_detailed_truck(surface: pygame.Surface, rect: pygame.Rect) -> None:
    """옵티머스 프라임 트럭 모드"""
    prime_blue = (25, 50, 200)
    prime_red  = (220, 20, 30)
    silver     = (210, 210, 220)
    dark_sil   = (100, 100, 110)
    win_glow   = (180, 240, 255)

    trailer_h = int(rect.height * 0.65)
    trailer_y = rect.y + rect.height - trailer_h
    for i in range(5):
        s = tuple(max(0, prime_blue[c] - i * 15) for c in range(3))
        pygame.draw.rect(surface, s, (rect.x + i, trailer_y, rect.width - i * 2, trailer_h))
    pygame.draw.rect(surface, dark_sil, (rect.x + 8, trailer_y + 10, rect.width - 16, trailer_h - 20), border_radius=2)
    for j in range(0, trailer_h - 20, 10):
        pygame.draw.line(surface, silver, (rect.x + 10, trailer_y + 10 + j), (rect.right - 10, trailer_y + 10 + j), 2)

    cab_h = int(rect.height * 0.35)
    for i in range(4):
        s = tuple(max(0, prime_red[c] - i * 20) for c in range(3))
        pygame.draw.rect(surface, s, (rect.x + i + 2, rect.y, rect.width - i * 2 - 4, cab_h), border_radius=4)
    gr = pygame.Rect(rect.centerx - 8, rect.y - 2, 16, 12)
    pygame.draw.rect(surface, silver, gr)
    for j in range(3):
        pygame.draw.line(surface, dark_sil, (gr.x, gr.y + j * 4), (gr.right, gr.y + j * 4), 1)
    win = pygame.Rect(rect.x + 6, rect.y + 12, rect.width - 12, int(cab_h * 0.4))
    pygame.draw.rect(surface, (10, 50, 100), win, border_radius=2)
    pygame.draw.polygon(surface, win_glow, [(win.x+2, win.bottom-2), (win.right-8, win.top+2), (win.right-2, win.top+2), (win.x+8, win.bottom-2)])

    for ox in [rect.x - 4, rect.right]:
        pygame.draw.rect(surface, dark_sil, (ox, rect.y + 15, 4, 30))
        pygame.draw.rect(surface, silver,  (ox + 1, rect.y + 15, 2, 30))

    for wx, wy in [(rect.left-4, rect.top+10), (rect.right-4, rect.top+10),
                   (rect.left-4, rect.bottom-45), (rect.right-4, rect.bottom-45),
                   (rect.left-4, rect.bottom-20), (rect.right-4, rect.bottom-20)]:
        pygame.draw.rect(surface, (20, 20, 20), (wx, wy, 8, 18), border_radius=2)
        pygame.draw.line(surface, dark_sil, (wx+2, wy+2), (wx+6, wy+16), 2)


def draw_detailed_robot(surface: pygame.Surface, rect: pygame.Rect) -> None:
    """옵티머스 프라임 로봇 모드"""
    cx, cy = rect.centerx, rect.centery
    prime_blue = (25, 50, 200)
    prime_red  = (220, 20, 30)
    silver     = (210, 210, 220)
    dark_gray  = (50, 50, 60)
    glow       = (100, 255, 255)

    leg_w = int(rect.width * 0.35)
    pygame.draw.polygon(surface, prime_blue, [(cx-2, cy+10), (rect.x, rect.bottom), (rect.x+leg_w, rect.bottom), (cx-2, cy+30)])
    pygame.draw.polygon(surface, prime_blue, [(cx+2, cy+10), (rect.right, rect.bottom), (rect.right-leg_w, rect.bottom), (cx+2, cy+30)])
    pygame.draw.rect(surface, silver, (rect.x+2, cy+20, leg_w-4, 8))
    pygame.draw.rect(surface, silver, (rect.right-leg_w+2, cy+20, leg_w-4, 8))

    cr = pygame.Rect(rect.x-4, rect.y+15, rect.width+8, int(rect.height*0.35))
    pygame.draw.polygon(surface, prime_red, [(cx, rect.y+10), (cr.right, cr.y), (cr.right-5, cr.bottom), (cx, cr.bottom+5), (cr.x+5, cr.bottom), (cr.x, cr.y)])
    ww = int(rect.width * 0.4)
    pygame.draw.rect(surface, (20,80,150), (cx-ww-2, rect.y+15, ww, 15))
    pygame.draw.rect(surface, (20,80,150), (cx+2,    rect.y+15, ww, 15))
    pygame.draw.line(surface, glow, (cx-ww, rect.y+18), (cx-4, rect.y+28), 2)
    pygame.draw.line(surface, glow, (cx+4,  rect.y+18), (cx+ww-2, rect.y+28), 2)

    sw = 12
    for sx, arm_x in [(rect.x-sw-5, rect.x-sw-3), (rect.right+5, rect.right+7)]:
        pygame.draw.rect(surface, prime_red, (sx, rect.y+15, sw, 15), border_radius=3)
        pygame.draw.rect(surface, prime_blue, (arm_x, rect.y+30, sw-4, 20))
    pygame.draw.rect(surface, dark_gray, (rect.right+5, rect.y+5, 8, 25))
    pygame.draw.circle(surface, glow, (rect.right+9, rect.y+5), 5)

    pygame.draw.rect(surface, prime_blue, (cx-10, rect.y-12, 20, 20), border_radius=4)
    pygame.draw.rect(surface, silver, (cx-6, rect.y-2, 12, 10))
    pygame.draw.line(surface, glow, (cx-7, rect.y-6), (cx-2, rect.y-4), 2)
    pygame.draw.line(surface, glow, (cx+7, rect.y-6), (cx+2, rect.y-4), 2)
    pygame.draw.rect(surface, silver, (cx-13, rect.y-8, 3, 10))
    pygame.draw.rect(surface, silver, (cx+10, rect.y-8, 3, 10))


def draw_megatron(surface: pygame.Surface, rect: pygame.Rect) -> None:
    """메가트론 보스 탱크"""
    cx = rect.centerx
    glow_purple = (200, 50, 255)
    base_gray   = (120, 120, 130)
    dark_gray   = (50, 50, 60)

    # 탱크 하체
    pygame.draw.rect(surface, dark_gray, rect, border_radius=10)
    pygame.draw.polygon(surface, base_gray, [(rect.x, rect.y+20), (rect.right, rect.y+20), (rect.right-10, rect.bottom), (rect.x+10, rect.bottom)])
    # 궤도
    for ox in (rect.x-15, rect.right-5):
        pygame.draw.rect(surface, (30,30,30), (ox, rect.y+10, 20, rect.height-10), border_radius=5)
    # 포신
    pygame.draw.rect(surface, base_gray, (cx-15, rect.bottom-20, 30, 50), border_radius=4)
    pygame.draw.rect(surface, dark_gray, (cx-20, rect.bottom+20, 40, 12))
    pygame.draw.circle(surface, glow_purple, (cx, rect.bottom+30), 10)
    # 머리부
    pygame.draw.circle(surface, base_gray, (cx, rect.y+40), 25)
    pygame.draw.rect(surface, (200,200,200), (cx-10, rect.y+30, 20, 10))
    pygame.draw.circle(surface, (255,50,50), (cx-6, rect.y+35), 3)
    pygame.draw.circle(surface, (255,50,50), (cx+6, rect.y+35), 3)
    pygame.draw.circle(surface, glow_purple, (cx, rect.y+60), 8)


# ─────────────────────────────────────
#  데이터 클래스
# ─────────────────────────────────────

@dataclass
class PlayerCar:
    rect: pygame.Rect
    speed: float
    mode: str = "truck"
    hp: int = 5
    max_hp: int = 5
    invincible_timer: float = 0.0
    energon: float = 0.0          # 0.0 ~ 100.0
    rollout_active: float = 0.0   # 남은 필살기 시간

    def move(self, direction: int, delta_time: float) -> None:
        spd = self.speed * (1.3 if self.mode == "truck" else 0.8)
        self.rect.x += int(direction * spd * delta_time)
        self.rect.x = max(settings.ROAD_LEFT + 10, min(settings.ROAD_RIGHT - settings.PLAYER_WIDTH - 10, self.rect.x))
        if self.invincible_timer > 0:
            self.invincible_timer -= delta_time
        if self.rollout_active > 0:
            self.rollout_active -= delta_time

    def draw(self, surface: pygame.Surface) -> None:
        if self.invincible_timer > 0 and int(self.invincible_timer * 15) % 2 == 0:
            return
        if self.mode == "truck":
            draw_detailed_truck(surface, self.rect)
        else:
            draw_detailed_robot(surface, self.rect)


@dataclass
class EnemyCar:
    rect: pygame.Rect
    speed: float
    body_color: tuple

    def update(self, delta_time: float) -> None:
        self.rect.y += int(self.speed * delta_time)

    def draw(self, surface: pygame.Surface) -> None:
        draw_decepticon(surface, self.rect, self.body_color)


class Boss:
    def __init__(self, rect: pygame.Rect, hp: int = 200):
        self.rect = rect
        self.hp = hp
        self.max_hp = hp
        self.speed = 140
        self.direction = 1
        self.attack_timer = 0.0
        self.phase = 1  # hp < 50% → phase 2 (빠른 공격)

    def update(self, delta_time: float, lasers: list) -> None:
        self.rect.x += int(self.speed * self.direction * delta_time)
        if self.rect.left < settings.ROAD_LEFT:
            self.direction = 1
        elif self.rect.right > settings.ROAD_RIGHT:
            self.direction = -1

        if self.rect.y < 60:
            self.rect.y += int(50 * delta_time)

        self.phase = 2 if self.hp < self.max_hp * 0.5 else 1
        interval = 0.8 if self.phase == 2 else 1.4

        self.attack_timer += delta_time
        if self.attack_timer > interval:
            self.attack_timer = 0.0
            cx = self.rect.centerx
            # 3발 부채꼴 발사
            for offset in (-30, 0, 30):
                lasers.append({
                    'rect': pygame.Rect(cx + offset - 6, self.rect.bottom, 12, 30),
                    'color': (200, 50, 255),
                    'dy': 550 + abs(offset) * 3,
                    'enemy': True, 'dmg': 1
                })

    def draw(self, surface: pygame.Surface, font) -> None:
        draw_megatron(surface, self.rect)
        bw = int(self.rect.width * 1.6)
        bx = self.rect.centerx - bw // 2
        pygame.draw.rect(surface, (40, 40, 40), (bx, self.rect.y - 22, bw, 12))
        ratio = max(0, self.hp / self.max_hp)
        color = (255, 50, 50) if self.phase == 1 else (255, 120, 0)
        pygame.draw.rect(surface, color, (bx, self.rect.y - 22, int(bw * ratio), 12))
        txt = font.render(f"MEGATRON  {self.hp}/{self.max_hp}", True, (255, 80, 80))
        surface.blit(txt, txt.get_rect(center=(self.rect.centerx, self.rect.y - 32)))


# ─────────────────────────────────────
#  사이버트론 행성 배경 스크롤 요소
# ─────────────────────────────────────

@dataclass
class CybertronBG:
    """뒤로 흘러가는 사이버트론 구조물들"""
    structures: list = field(default_factory=list)
    scroll_y: float = 0.0

    def update(self, delta_time: float, enemy_speed: float) -> None:
        self.scroll_y = (self.scroll_y + enemy_speed * delta_time * 0.35) % 1200
        if len(self.structures) < 12:
            for _ in range(12 - len(self.structures)):
                self.structures.append({
                    'x': random.choice([random.randint(0, settings.ROAD_LEFT - 40),
                                        random.randint(settings.ROAD_RIGHT + 10, settings.SCREEN_WIDTH - 20)]),
                    'y': random.randint(-600, settings.SCREEN_HEIGHT),
                    'w': random.randint(18, 50),
                    'h': random.randint(40, 160),
                    'color': random.choice([(70, 30, 90), (50, 50, 80), (90, 50, 30)])
                })

    def draw(self, surface: pygame.Surface) -> None:
        for s in self.structures:
            dy = int(self.scroll_y * 0.35) % (settings.SCREEN_HEIGHT + 200)
            ry = (s['y'] + dy) % (settings.SCREEN_HEIGHT + 200) - 100
            pygame.draw.rect(surface, s['color'], (s['x'], ry, s['w'], s['h']), border_radius=4)
            # 메탈릭 하이라이트
            pygame.draw.rect(surface, tuple(min(255, c+40) for c in s['color']),
                             (s['x']+2, ry, 4, s['h']), border_radius=2)


# ─────────────────────────────────────
#  메인 게임 클래스
# ─────────────────────────────────────

_DECEPTICON_COLORS = [(255, 50, 50), (200, 50, 255), (255, 160, 0)]


class CarGame:
    STAGE_THRESHOLDS = [0, 200, 600, 1300]  # Lv0=intro, Lv1, Lv2, Boss

    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption(settings.WINDOW_TITLE)
        self.screen = pygame.display.set_mode((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
        self.clock  = pygame.time.Clock()

        self.font_name  = self.find_font_name()
        self.title_font = self.make_font(40, bold=True)
        self.large_font = self.make_font(32, bold=True)
        self.medium_font= self.make_font(24)
        self.small_font = self.make_font(18)

        self.running = True
        self.state   = "start"
        self.lane_marker_offset = 0.0
        self.bg = CybertronBG()
        self.reset_game()

    # ── 초기화 ──────────────────────────

    def reset_game(self) -> None:
        px = settings.ROAD_LEFT + settings.LANE_WIDTH + (settings.LANE_WIDTH - settings.PLAYER_WIDTH) // 2
        pr = pygame.Rect(px, settings.PLAYER_Y, settings.PLAYER_WIDTH, settings.PLAYER_HEIGHT)
        self.player = PlayerCar(rect=pr, speed=settings.PLAYER_SPEED)

        self.enemies: list[EnemyCar] = []
        self.lasers : list[dict]     = []
        self.particles: list[dict]   = []
        self.items  : list[pygame.Rect] = []
        self.boss   = None
        self.stage  = 1
        self.boss_spawned   = False
        self.stage_cleared  = False
        self.clear_timer    = 0.0
        self.shield_active  = 0.0     # 로봇 방어막 시간

        self.score        = 0
        self.survival_time = 0.0
        self.spawn_timer  = 0.0
        self.enemy_speed  = settings.ENEMY_START_SPEED
        self.spawn_interval = settings.SPAWN_INTERVAL_START
        self.level        = 1

    # ── 메인 루프 ────────────────────────

    def run(self) -> None:
        while self.running:
            dt = self.clock.tick(settings.FPS) / 1000.0
            self.handle_events()
            self.update(dt)
            self.draw()
        pygame.quit()

    # ── 이벤트 ───────────────────────────

    def handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False

                elif self.state == "start" and event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    self.state = "playing"

                elif self.state == "playing":
                    if event.key == pygame.K_p:
                        self.state = "paused"

                    elif event.key == pygame.K_t:
                        # 변신: 트럭 ↔ 로봇
                        self.player.mode = "robot" if self.player.mode == "truck" else "truck"
                        if self.player.mode == "robot":
                            # 로봇 변신 시 잠시 방어막 발동
                            self.shield_active = 1.5
                        self.spawn_explosion(self.player.rect.centerx, self.player.rect.centery,
                                             color=(50, 200, 255), count=35)

                    elif event.key == pygame.K_SPACE:
                        self._fire_laser()

                    elif event.key == pygame.K_r and self.player.energon >= 100:
                        # 필살기 롤아웃 발동
                        self.player.rollout_active = 2.5
                        self.player.energon = 0.0
                        self.spawn_explosion(self.player.rect.centerx, self.player.rect.centery,
                                             color=(255, 200, 50), count=60)

                elif self.state == "paused" and event.key == pygame.K_p:
                    self.state = "playing"

                elif self.state == "game_over" and event.key in (pygame.K_r, pygame.K_RETURN):
                    self.reset_game()
                    self.state = "playing"

                elif self.state == "stage_clear" and event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    # 다음 스테이지로
                    self.stage += 1
                    self.enemies.clear()
                    self.lasers.clear()
                    self.boss_spawned = False
                    self.stage_cleared = False
                    self.state = "playing"

    def _fire_laser(self) -> None:
        """폼별 다른 레이저 발사"""
        cy = self.player.rect.top
        is_robot = self.player.mode == "robot"
        spread = self.player.rollout_active > 0  # 필살기 중: 5방향 전탄 발사

        if is_robot:
            # 로봇: 폭넓은 파란 빔
            positions = [(self.player.rect.right + 7, -600, 8, 30)]
            c = (50, 255, 255)
        else:
            # 트럭: 빠른 빨간 정밀 레이저
            positions = [(self.player.rect.centerx - 2, -800, 4, 20)]
            c = (255, 80, 80)

        if spread:
            # 필살기 중: 5방향 전탄
            positions = [
                (self.player.rect.centerx - 2, -900, 6, 25),
                (self.player.rect.x + 5, -700, 4, 20),
                (self.player.rect.right - 9, -700, 4, 20),
                (self.player.rect.x - 8, -550, 4, 18),
                (self.player.rect.right + 4, -750, 4, 18),
            ]
            c = (255, 220, 50)

        for lx, dy, lw, lh in positions:
            self.lasers.append({'rect': pygame.Rect(lx, cy, lw, lh),
                                'color': c, 'dy': dy, 'enemy': False, 'dmg': 2 if spread else 1})

    # ── 업데이트 ─────────────────────────

    def update(self, dt: float) -> None:
        if self.state not in ("playing",):
            if self.state == "stage_clear":
                self.clear_timer -= dt
            return

        keys = pygame.key.get_pressed()
        direction = (keys[pygame.K_RIGHT] or keys[pygame.K_d]) - (keys[pygame.K_LEFT] or keys[pygame.K_a])
        self.player.move(direction, dt)

        if self.shield_active > 0:
            self.shield_active -= dt

        self.bg.update(dt, self.enemy_speed)
        self.update_difficulty()

        # ─ 스테이지/보스 로직 ─
        if self.stage < 3:
            self.spawn_enemies(dt)
        elif self.stage == 3 and not self.boss_spawned:
            self.boss_spawned = True
            self.enemies.clear()
            self.boss = Boss(pygame.Rect(settings.ROAD_LEFT + 50, -200, 200, 100), hp=300)
            self.spawn_explosion(settings.SCREEN_WIDTH // 2, 0, color=(255, 50, 255), count=80)

        self.update_enemies(dt)

        if self.boss:
            self.boss.update(dt, self.lasers)
            if self.boss.hp <= 0:
                self.spawn_explosion(self.boss.rect.centerx, self.boss.rect.centery, count=120)
                self.boss = None
                self.score += 5000
                self.state = "stage_clear"
                self.clear_timer = 3.0

        # ─ 아이템 ─
        for itm in self.items[:]:
            itm.y += int(self.enemy_speed * dt * 0.6)
            if self.player.rect.colliderect(itm):
                self.player.energon = min(100.0, self.player.energon + 30.0)
                self.score += 100
                self.items.remove(itm)
                self.spawn_explosion(itm.centerx, itm.centery, color=(50, 200, 255), count=12)
            elif itm.top > settings.SCREEN_HEIGHT:
                if itm in self.items:
                    self.items.remove(itm)

        # ─ 레이저 ─
        for lsr in self.lasers[:]:
            lsr['rect'].y += int(lsr['dy'] * dt)

            oob = lsr['rect'].bottom < 0 or lsr['rect'].top > settings.SCREEN_HEIGHT
            if oob:
                if lsr in self.lasers: self.lasers.remove(lsr)
                continue

            if lsr.get('enemy'):
                # 방어막 있으면 막음
                if self.shield_active > 0:
                    if lsr in self.lasers: self.lasers.remove(lsr)
                    self.spawn_explosion(lsr['rect'].centerx, lsr['rect'].y, color=(50, 200, 255), count=5)
                    continue
                if self.player.invincible_timer <= 0 and self.player.rect.colliderect(lsr['rect']):
                    self.player.hp -= lsr.get('dmg', 1)
                    self.player.invincible_timer = 1.8
                    self.spawn_explosion(self.player.rect.centerx, self.player.rect.centery, color=(255,50,50))
                    if lsr in self.lasers: self.lasers.remove(lsr)
                    if self.player.hp <= 0:
                        self.state = "game_over"
            else:
                # 보스 적중
                if self.boss and lsr['rect'].colliderect(self.boss.rect):
                    self.boss.hp -= lsr.get('dmg', 1) * (3 if self.player.rollout_active > 0 else 1)
                    self.spawn_explosion(lsr['rect'].centerx, lsr['rect'].top, color=(255,200,200), count=6)
                    if lsr in self.lasers: self.lasers.remove(lsr)
                    continue
                # 졸개 적중
                for enemy in self.enemies[:]:
                    if lsr['rect'].colliderect(enemy.rect):
                        if lsr in self.lasers: self.lasers.remove(lsr)
                        if enemy in self.enemies: self.enemies.remove(enemy)
                        self.score += 50
                        self.player.energon = min(100.0, self.player.energon + 8.0)
                        self.spawn_explosion(enemy.rect.centerx, enemy.rect.centery)
                        if random.random() < 0.15:
                            self.items.append(pygame.Rect(enemy.rect.centerx - 10, enemy.rect.centery - 10, 20, 20))
                        break

        # ─ 파티클 ─
        for p in self.particles[:]:
            p['x'] += p['vx'] * dt
            p['y'] += p['vy'] * dt
            p['life'] -= dt * 2.5
            if p['life'] <= 0:
                self.particles.remove(p)

        self.survival_time += dt
        self.score = max(self.score, int(self.survival_time * settings.SCORE_PER_SECOND))
        self.lane_marker_offset = (self.lane_marker_offset + self.enemy_speed * dt) % 80

        # 스테이지 자동 이동 (1,2스테이지: 점수 도달 시)
        if self.stage == 1 and self.score >= 2000:
            self.stage = 2
        if self.stage == 2 and self.score >= 4500:
            self.stage = 3

    def update_difficulty(self) -> None:
        self.level = 1 + int(self.survival_time // settings.DIFFICULTY_STEP_SECONDS)
        self.enemy_speed = min(settings.ENEMY_MAX_SPEED,
                               settings.ENEMY_START_SPEED + (self.level - 1) * settings.ENEMY_SPEED_INCREASE)
        self.spawn_interval = max(settings.SPAWN_INTERVAL_MIN,
                                  settings.SPAWN_INTERVAL_START - (self.level - 1) * settings.SPAWN_INTERVAL_DECREASE)

    def spawn_enemies(self, dt: float) -> None:
        self.spawn_timer += dt
        if self.spawn_timer < self.spawn_interval:
            return
        self.spawn_timer = 0.0
        lane = random.randrange(settings.LANE_COUNT)
        ex = settings.ROAD_LEFT + lane * settings.LANE_WIDTH + (settings.LANE_WIDTH - settings.ENEMY_WIDTH) // 2
        er = pygame.Rect(ex, -settings.ENEMY_HEIGHT, settings.ENEMY_WIDTH, settings.ENEMY_HEIGHT)
        if any(e.rect.colliderect(er.inflate(-4, 40)) for e in self.enemies if e.rect.y < 140):
            return
        self.enemies.append(EnemyCar(er, self.enemy_speed, random.choice(_DECEPTICON_COLORS)))

    def update_enemies(self, dt: float) -> None:
        for e in self.enemies:
            e.speed = self.enemy_speed
            e.update(dt)
        self.enemies = [e for e in self.enemies if e.rect.top <= settings.SCREEN_HEIGHT + 20]
        for e in self.enemies:
            # 트럭 모드는 적을 들이받아 파괴 가능
            if self.player.rect.colliderect(e.rect.inflate(-6, -8)):
                if self.player.mode == "truck" and self.player.invincible_timer <= 0:
                    # 들이받기 → 적 파괴 + 에너존 충전
                    self.spawn_explosion(e.rect.centerx, e.rect.centery)
                    self.player.energon = min(100.0, self.player.energon + 10.0)
                    self.score += 30
                    if self.shield_active > 0:
                        pass  # 방어막은 트럭이 없지만 혹시를 대비
                    self.enemies.remove(e)
                elif self.player.mode == "robot" and self.shield_active > 0:
                    self.spawn_explosion(e.rect.centerx, e.rect.centery, color=(50,200,255), count=8)
                    self.enemies.remove(e)
                elif self.player.invincible_timer <= 0:
                    self.player.hp -= 1
                    self.player.invincible_timer = 2.0
                    self.spawn_explosion(self.player.rect.centerx, self.player.rect.centery, color=(255,50,50))
                    if self.player.hp <= 0:
                        self.state = "game_over"
                break

    def spawn_explosion(self, x: int, y: int, color: tuple | None = None, count: int = 15) -> None:
        colors = [(255,80,0),(255,180,0),(200,30,0)] if color is None else [color]
        for _ in range(count):
            self.particles.append({
                'x': float(x), 'y': float(y),
                'vx': random.uniform(-280, 280),
                'vy': random.uniform(-280, 280),
                'color': random.choice(colors),
                'life': random.uniform(0.5, 1.2)
            })

    # ── 그리기 ───────────────────────────

    def draw(self) -> None:
        # 사이버트론 배경 (별 하늘)
        self.screen.fill((10, 5, 20))
        self.bg.draw(self.screen)

        self.draw_background()
        self.draw_ui()

        if self.state == "start":
            self.draw_start_screen()
        elif self.state == "paused":
            self.draw_pause_overlay()
        elif self.state == "stage_clear":
            self.draw_stage_clear()
        elif self.state == "game_over":
            self.draw_game_over_overlay()

        pygame.display.flip()

    def draw_background(self) -> None:
        # 도로
        pygame.draw.rect(self.screen, settings.ROAD_COLOR,
                         (settings.ROAD_LEFT, 0, settings.ROAD_WIDTH, settings.SCREEN_HEIGHT))
        for sr in [pygame.Rect(settings.ROAD_LEFT, 0, settings.SHOULDER_WIDTH, settings.SCREEN_HEIGHT),
                   pygame.Rect(settings.ROAD_RIGHT - settings.SHOULDER_WIDTH, 0, settings.SHOULDER_WIDTH, settings.SCREEN_HEIGHT)]:
            pygame.draw.rect(self.screen, settings.SHOULDER_COLOR, sr)

        # 차선
        lg, lh = 80, 42
        for li in range(1, settings.LANE_COUNT):
            lx = settings.ROAD_LEFT + li * settings.LANE_WIDTH
            y  = -lg + int(self.lane_marker_offset)
            while y < settings.SCREEN_HEIGHT:
                pygame.draw.rect(self.screen, settings.LANE_COLOR, (lx-4, y, 8, lh), border_radius=4)
                y += lg

        # 아이템
        for itm in self.items:
            pygame.draw.rect(self.screen, (50, 200, 255), itm, border_radius=4)
            pygame.draw.rect(self.screen, (200, 255, 255), itm.inflate(-8, -8))

        # 졸개 / 보스
        for e in self.enemies:
            e.draw(self.screen)
        if self.boss:
            self.boss.draw(self.screen, self.small_font)

        # 파티클
        for p in self.particles:
            pygame.draw.circle(self.screen, p['color'], (int(p['x']), int(p['y'])), int(p['life'] * 8))

        # 레이저
        for lsr in self.lasers:
            pygame.draw.rect(self.screen, lsr['color'], lsr['rect'], border_radius=2)

        # 방어막 (로봇 폼)
        if self.shield_active > 0:
            alpha = int(min(180, self.shield_active * 120))
            sa = pygame.Surface((self.player.rect.width + 20, self.player.rect.height + 20), pygame.SRCALPHA)
            pygame.draw.ellipse(sa, (50, 200, 255, alpha), sa.get_rect())
            self.screen.blit(sa, (self.player.rect.x - 10, self.player.rect.y - 10))

        # 롤아웃 필살기 이펙트
        if self.player.rollout_active > 0:
            sl = pygame.Surface((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT), pygame.SRCALPHA)
            sl.fill((255, 220, 50, 18))
            self.screen.blit(sl, (0, 0))

        if self.state != "game_over":
            self.player.draw(self.screen)

        # 나무 사이버트론화 → 스파이어(첨탑)
        tp_gap = 200
        ty_off = int(self.lane_marker_offset * 1.8) % tp_gap
        ty = -tp_gap + ty_off
        while ty < settings.SCREEN_HEIGHT + 100:
            for tx, tw in [(settings.ROAD_LEFT - 40, 12), (settings.ROAD_RIGHT + 28, 12)]:
                pygame.draw.rect(self.screen, (60, 30, 80), (tx, ty, tw, 60), border_radius=3)
                pygame.draw.polygon(self.screen, (120, 60, 160),
                                    [(tx+tw//2, ty-25), (tx, ty), (tx+tw, ty)])
                pygame.draw.circle(self.screen, (200, 50, 255), (tx+tw//2, ty-25), 4)
            ty += tp_gap

    def draw_ui(self) -> None:
        # 스코어
        self.screen.blit(self.medium_font.render(f"점수: {self.score}", True, settings.TEXT_COLOR), (18, 14))
        self.screen.blit(self.medium_font.render(f"레벨: {self.level}", True, settings.TEXT_COLOR), (18, 42))
        self.screen.blit(self.small_font.render(f"스테이지: {self.stage}", True, (200, 200, 255)), (18, 70))

        # HP 하트
        hp_txt = self.medium_font.render("♥" * self.player.hp + "♡" * (self.player.max_hp - self.player.hp), True, (255, 70, 70))
        self.screen.blit(hp_txt, (settings.SCREEN_WIDTH - hp_txt.get_width() - 12, 14))

        # 에너존 게이지
        bw = 160
        bx = settings.SCREEN_WIDTH - bw - 12
        pygame.draw.rect(self.screen, (30,30,30), (bx, 46, bw, 16))
        ratio = self.player.energon / 100.0
        eg_color = (255, 220, 50) if ratio >= 1.0 else (50, 200, 150)
        pygame.draw.rect(self.screen, eg_color, (bx, 46, int(bw * ratio), 16))
        pygame.draw.rect(self.screen, (200, 200, 200), (bx, 46, bw, 16), 2)
        elb = "ROLL OUT! [R]" if ratio >= 1.0 else f"ENERGON {int(self.player.energon)}%"
        self.screen.blit(self.small_font.render(elb, True, eg_color), (bx, 65))

        # 폼 / 방어막
        mode_label = "로봇 폼 (방어막!)" if self.shield_active > 0 else ("로봇 폼" if self.player.mode == "robot" else "트럭 폼 (돌진!)")
        self.screen.blit(self.small_font.render(f"T: {mode_label}", True, (180,220,255)), (18, settings.SCREEN_HEIGHT - 32))
        self.screen.blit(self.small_font.render("SPACE: 공격  ESC: 종료  P: 일시정지", True, (160,160,180)), (18, settings.SCREEN_HEIGHT - 55))

    def draw_start_screen(self) -> None:
        ol = pygame.Surface((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT), pygame.SRCALPHA)
        ol.fill((0, 0, 0, 140))
        self.screen.blit(ol, (0, 0))
        self.blit_center(self.title_font.render(settings.TITLE_TEXT, True, settings.ACCENT_COLOR), 150)
        for i, line in enumerate([
            "← → / A D : 이동",
            "SPACE : 공격 (폼별 다름)",
            "T : 트럭 ↔ 로봇 변신",
            "R : 롤아웃 필살기 (에너존 100%)",
        ]):
            self.blit_center(self.small_font.render(line, True, settings.TEXT_COLOR), 280 + i * 34)
        self.blit_center(self.medium_font.render(settings.START_PROMPT, True, settings.ACCENT_COLOR), 450)

    def draw_pause_overlay(self) -> None:
        self.draw_overlay()
        self.blit_center(self.large_font.render("일시정지", True, settings.ACCENT_COLOR), 300)
        self.blit_center(self.small_font.render("P 키로 재개", True, settings.TEXT_COLOR), 350)

    def draw_stage_clear(self) -> None:
        self.draw_overlay()
        self.blit_center(self.large_font.render(f"STAGE {self.stage - 1} 클리어!", True, (100, 255, 100)), 270)
        self.blit_center(self.medium_font.render(f"점수: {self.score}", True, settings.TEXT_COLOR), 330)
        self.blit_center(self.small_font.render("ENTER 또는 SPACE 로 다음 스테이지", True, settings.ACCENT_COLOR), 390)

    def draw_game_over_overlay(self) -> None:
        self.draw_overlay()
        self.blit_center(self.large_font.render("GAME OVER", True, (255, 70, 70)), 230)
        self.blit_center(self.medium_font.render(f"최종 점수: {self.score}", True, settings.TEXT_COLOR), 290)
        self.blit_center(self.small_font.render("R 또는 ENTER 로 재시작", True, settings.ACCENT_COLOR), 340)

    def draw_overlay(self) -> None:
        ol = pygame.Surface((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT), pygame.SRCALPHA)
        ol.fill(settings.OVERLAY_COLOR)
        self.screen.blit(ol, (0, 0))

    # ── 유틸 ─────────────────────────────

    def find_font_name(self) -> str | None:
        for n in settings.FONT_CANDIDATES:
            if pygame.font.match_font(n):
                return n
        return None

    def make_font(self, size: int, bold: bool = False) -> pygame.font.Font:
        return pygame.font.SysFont(self.font_name, size, bold=bold)

    def blit_center(self, surface: pygame.Surface, y: int) -> None:
        self.screen.blit(surface, surface.get_rect(center=(settings.SCREEN_WIDTH // 2, y)))
