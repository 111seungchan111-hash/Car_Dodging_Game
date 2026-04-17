"""자동차 게임 스타터 프로젝트의 진입점."""

from game import CarGame


def main() -> None:
    game = CarGame()
    game.run()


if __name__ == "__main__":
    main()

