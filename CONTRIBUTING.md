# 기여하기

## 스킬 고치기

1. 브랜치를 만든다: `git switch -c <작업이름>`
2. 스킬 본문은 `appgongbang-*/references/*.md`, 무엇을 할지 고르는 안내판은 `appgongbang-*/SKILL.md`다. 고친다. 설치 스크립트가 링크로 연결해 두었으므로 저장하면 바로 Claude Code에 반영된다 — 실제 게임 프로젝트에서 써 보고 보낸다.
3. 커밋 메시지는 한국어로.
4. Pull Request를 연다. 무엇이 어떤 상황에서 불편했는지 한 줄 적어 주면 좋다.

## 쓰는 규칙

- **특정 게임 이름 · 경로 · 변수를 넣지 않는다.** 게임마다 다른 값은 `appgongbang.md` 칸으로 만들고, 스킬은 그 칸을 읽는다(새 칸이면 `appgongbang-setup/template.md`에도 추가).
- 안내 · 결과는 한국어. 어려운 말 대신 쉬운 말(「병합」보다 「머지」, 「이터레이션」보다 「회차」처럼 이미 쓰는 말).
- 모든 스킬은 바로 실행하지 않는다. 사용자가 「시작해줘」라고 할 때까지 할 일 · 계획을 묻는다(안내판의 「0. 시작 전 확인」). 새 스킬 · 새 할 일도 이 규칙을 따른다.
- 리뷰 · 점검 스킬은 **찾고 보고만** 한다. 고치는 것은 사용자가 고른 뒤.
- 외부 도구 · 스킬이 필요하면 없을 때 어떻게 되는지도 적는다(README 「필요한 것」 표도 갱신).
- 파이썬 도구를 고치면 같은 폴더의 `test_*.py`를 돌린다: `python appgongbang-ui/test_guide_lines.py`, `python appgongbang-ui/test_sheet_cut.py` (「통과」가 나오면 된다).

## 주의

- `appgongbang-feel`은 [awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)에서 가져와 고친 것이다. 다른 스킬 관리 도구(`skills update` 등)로 같은 이름을 설치 · 갱신하면 원본으로 덮일 수 있다.
