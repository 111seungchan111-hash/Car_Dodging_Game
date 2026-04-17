"""게임에서 사용하는 상수와 기본 설정."""

from __future__ import annotations


# 화면 크기와 제목
SCREEN_WIDTH = 480
SCREEN_HEIGHT = 720
FPS = 60
WINDOW_TITLE = "자동차 피하기 게임 스타터"

# 도로 배치
ROAD_WIDTH = 320
ROAD_LEFT = (SCREEN_WIDTH - ROAD_WIDTH) // 2
ROAD_RIGHT = ROAD_LEFT + ROAD_WIDTH
LANE_COUNT = 3
LANE_WIDTH = ROAD_WIDTH // LANE_COUNT
SHOULDER_WIDTH = 18

# 플레이어 자동차
PLAYER_WIDTH = 48
PLAYER_HEIGHT = 90
PLAYER_SPEED = 320
PLAYER_Y = SCREEN_HEIGHT - 150

# 적 자동차
ENEMY_WIDTH = 48
ENEMY_HEIGHT = 90
ENEMY_START_SPEED = 230
ENEMY_SPEED_INCREASE = 12
ENEMY_MAX_SPEED = 520
SPAWN_INTERVAL_START = 1.15
SPAWN_INTERVAL_MIN = 0.45
SPAWN_INTERVAL_DECREASE = 0.04
DIFFICULTY_STEP_SECONDS = 8

# 점수
SCORE_PER_SECOND = 10

# 색상
SKY_COLOR = (120, 190, 235)
GRASS_COLOR = (74, 150, 78)
ROAD_COLOR = (58, 58, 58)
SHOULDER_COLOR = (180, 180, 180)
LANE_COLOR = (245, 245, 245)
PLAYER_COLOR = (60, 150, 255)
PLAYER_WINDOW_COLOR = (220, 245, 255)
ENEMY_COLORS = [
    (230, 85, 70),
    (245, 185, 65),
    (155, 95, 220),
    (70, 190, 120),
]
TEXT_COLOR = (250, 250, 250)
ACCENT_COLOR = (255, 220, 90)
OVERLAY_COLOR = (0, 0, 0, 150)

# 운영체제별 한글 폰트 후보
FONT_CANDIDATES = [
    "malgungothic",
    "맑은 고딕",
    "applegothic",
    "applesdgothicneo",
    "nanumgothic",
    "notosanscjkkr",
    "notosanskr",
    "arialunicode",
]

# UI 문구
TITLE_TEXT = "자동차 피하기 게임"
START_PROMPT = "Enter 또는 Space 키를 눌러 시작"
PAUSE_TEXT = "일시정지"
GAME_OVER_TEXT = "게임 오버"
RESTART_TEXT = "R 또는 Enter 키를 눌러 다시 시작"
QUIT_TEXT = "ESC 키를 누르면 종료"
