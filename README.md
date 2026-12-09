# Cat Chaos

고양이가 가구 위로 뛰어올라 앞발로 물건을 떨어뜨리는 2d Pygame 게임, 최종 목표는 3d에 자유도도 높인 게임으로 확장 예정

## 

## 실행

assets폴더, game.py, main.py 다운로드. 그 후 main.py 를 다운 받은 파일 폴더를 열어서 파일 탐색기 위쪽 주소창을 클릭하고 Ctrl+C로 폴더 경로를 복사 후 Anaconda Prompt에 cd /d "를 입력하고, 복사한 경로를 붙여 넣은 뒤 마지막에 "로 닫고 엔터 누르기

그 후 다음 명령어를 한줄씩 입력
python -m pip install pygame==2.6.1
python main.py
(두번째 실행부터는 python main.py 만 입력하면 됨)



## 조작과 목표

Enter로 시작하거나 결과 화면에서 다시 도전.

&#x20;A/D 또는 좌우 방향키로 이동하고 Space로 점프, F 키로 물건 떨어뜨리기

Esc로 종료

제한 시간 내에 사람에게 걸리지 않고 최대한 많이 부수기


## 제작 과정
game.py는 사람의 시선 전환, 타이머, 발각, 충돌, 물건과 게임 완료 여부를 처리. main.py는 Pygame 입력, 그림, 화면 갱신을 담당합니다. 고양이와 물건은 코드에서 도형으로 그리고, 감시하는 사람은 애니메이션 캐릭터 PNG 사용.

## 라이선스
main.py, game.py)에는 MIT 라이선스를 적용.
자세한 조건은 [LICENSE](./LICENSE)를 참고하세요.
