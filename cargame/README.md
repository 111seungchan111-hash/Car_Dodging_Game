# 자동차 피하기 게임 스타터

## 1. 프로젝트 소개

이 프로젝트는 `pygame`으로 만든 아주 간단한 탑다운 자동차 피하기 게임 스타터입니다.

수업에서 바로 사용할 수 있도록 다음 기준으로 구성했습니다.

- 처음 실행하면 바로 게임이 동작합니다.
- 코드 구조를 너무 복잡하게 만들지 않았습니다.
- 학생들이 기능을 추가하기 좋은 위치에 `TODO` 주석을 넣었습니다.
- 외부 이미지나 사운드 파일 없이 `pygame` 도형만으로 화면을 구성했습니다.

이 프로젝트의 목적은 "완성된 대형 게임"이 아니라 "쉽게 읽고, 쉽게 고치고, 쉽게 확장하는 기본 예제"입니다.

## 2. 필요한 Python 버전

- Python 3.10 이상

권장:

- Python 3.10, 3.11, 3.12 중 하나

## 3. 가상환경 생성 방법

프로젝트 폴더에서 아래 명령어를 실행합니다.

```powershell
python -m venv .venv
```

또는 환경에 따라 아래 명령어를 사용할 수도 있습니다.

```powershell
py -3 -m venv .venv
```

## 4. 가상환경 활성화 방법

### Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

만약 실행 정책 오류가 나오면 PowerShell을 관리자 권한으로 열지 않아도 아래처럼 현재 세션에만 허용할 수 있습니다.

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### Windows CMD

```cmd
.venv\Scripts\activate.bat
```

참고:

- macOS / Linux에서는 보통 아래 명령어를 사용합니다.

```bash
source .venv/bin/activate
```

## 5. 필요한 라이브러리 설치 방법

가상환경을 활성화한 뒤 아래 명령어를 실행합니다.

```powershell
pip install -r requirements.txt
```

이 프로젝트는 의존성을 최소화하기 위해 `pygame`만 사용합니다.

## 6. 게임 실행 방법

아래 명령어로 게임을 실행합니다.

```powershell
python main.py
```

환경에 따라 아래 명령어도 사용할 수 있습니다.

```powershell
py main.py
```

## 7. 조작 방법

- `Left` / `A`: 왼쪽 이동
- `Right` / `D`: 오른쪽 이동
- `Enter` 또는 `Space`: 시작 화면에서 게임 시작
- `P`: 일시정지 / 재개
- `R` 또는 `Enter`: 게임 오버 후 다시 시작
- `ESC`: 게임 종료

## 8. 프로젝트 구조 설명

```text
cargame/
├─ .gitignore
├─ README.md
├─ requirements.txt
├─ main.py
├─ game.py
├─ settings.py
└─ docs/
   └─ EXTENSION_GUIDE.md
```

파일 설명:

- `main.py`: 프로그램 시작 파일입니다.
- `game.py`: 게임 루프, 입력 처리, 충돌 판정, 화면 그리기 같은 핵심 로직이 들어 있습니다.
- `settings.py`: 화면 크기, 속도, 색상, 문자열 같은 설정값을 모아 둔 파일입니다.
- `docs/EXTENSION_GUIDE.md`: 학생들이 기능을 추가할 때 참고할 수 있는 확장 가이드입니다.

## 9. 학생들이 기능 추가하기 좋은 파일/코드 위치 안내

가장 먼저 보기 좋은 파일은 아래와 같습니다.

- `game.py`
  게임이 실제로 어떻게 돌아가는지 가장 많이 보게 되는 파일입니다.
- `settings.py`
  속도, 색상, 화면 크기, 점수 증가량 같은 값을 쉽게 바꿀 수 있습니다.

특히 `game.py` 안에서 아래 위치가 확장 포인트입니다.

- `reset_game()`
  새 게임 상태값을 추가하기 좋습니다.
- `handle_events()`
  새 키 입력 기능을 붙이기 좋습니다.
- `update_difficulty()`
  레벨 상승 규칙을 바꾸기 좋습니다.
- `spawn_enemies()`
  새로운 적 자동차 종류를 추가하기 좋습니다.
- `draw_background()`
  배경 장식이나 시각 효과를 넣기 좋습니다.

코드 안에 `TODO` 주석으로 표시해 두었으니 그 부분부터 읽으면 더 쉽습니다.

## 10. 자주 생기는 오류와 해결 방법

### `ModuleNotFoundError: No module named 'pygame'`

원인:

- `pygame`가 설치되지 않았거나 가상환경이 활성화되지 않았습니다.

해결:

```powershell
pip install -r requirements.txt
```

그리고 현재 터미널이 가상환경 상태인지 다시 확인합니다.

### PowerShell에서 스크립트 실행이 막히는 경우

원인:

- PowerShell 실행 정책 때문에 활성화 스크립트가 막힐 수 있습니다.

해결:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### 창은 뜨는데 한글이 이상하게 보이는 경우

원인:

- 운영체제에 따라 기본 폰트 선택이 조금 다를 수 있습니다.

해결:

- 코드에서 운영체제별 한글 폰트 후보를 순서대로 찾도록 해 두었습니다.
- 만약 특정 환경에서 한글 표시가 어색하면 `game.py`의 폰트 이름 부분을 다른 시스템 폰트로 바꿔 볼 수 있습니다.

### 게임 속도가 너무 빠르거나 느리게 느껴지는 경우

원인:

- 시스템 성능 차이 또는 설정값 차이 때문일 수 있습니다.

해결:

- `settings.py`에서 아래 값을 조정해 보세요.
  - `PLAYER_SPEED`
  - `ENEMY_START_SPEED`
  - `SPAWN_INTERVAL_START`
  - `DIFFICULTY_STEP_SECONDS`

## 11. GitHub에 올릴 때 참고할 수 있는 간단한 안내

기본 순서는 아래와 같습니다.

1. 새 저장소를 GitHub에 만듭니다.
2. 이 프로젝트 파일들을 저장소에 올립니다.
3. 학생들은 저장소를 `clone` 하거나 GitHub Desktop으로 받아서 실행합니다.
4. 학생들에게는 먼저 `README.md`를 읽고 `docs/EXTENSION_GUIDE.md`를 보게 하면 좋습니다.

추가 팁:

- `.venv` 폴더는 업로드하지 않도록 `.gitignore`에 포함해 두었습니다.
- 수업 시작 전 교사 PC에서 한 번 직접 실행해 보면 안내가 더 쉬워집니다.
- 첫 과제로는 "자동차 색 바꾸기", "속도 조정", "점수 규칙 변경" 같은 작은 수정부터 시작하면 좋습니다.
