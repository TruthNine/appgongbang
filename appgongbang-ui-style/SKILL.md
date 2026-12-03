---
name: appgongbang-ui-style
description: appgongbang.md가 있는 게임 프로젝트에서 UI 방향이 아직 없거나 바꿀 때, "UI가 너무 단순해", "싸 보여", "디자인 방향 잡자", "UI 전면 개편", /appgongbang-ui-style.
---

# 게임 UI 방향 잡기

먼저 `appgongbang.md`를 읽는다. 없으면 `/appgongbang-setup`부터. 안내는 한국어. 결과물은 고른 기준 그림 한 장과 수치가 적힌 기준 문서 하나다.
기본 브랜치에 있으면 `claude/ui-style` 브랜치를 먼저 만든다.

## 1. 방향 묻기
AskUserQuestion으로 한 번에 묻는다(최대 4개, 추천안을 맨 앞에):
- 참고할 게임 2~3개. 사용자가 없다고 하면 장르에서 잘 만든 게임을 찾아 후보로 낸다.
- 화면 방향 · 기준 크기(가로 1920×1080, 세로 1080×1920 등)
- UI 그림체와 게임 그림체를 같이 갈지(예: 배경 · 캐릭터는 도트, UI만 매끈하게)
- 싫은 것(너무 단순함, 어두움, 특정 색 등)

그다음 「그림 명령」 · 「화면 찍기 명령」이 `미정`이면 따로 묻는다(「그림 명령」 예시는 `appgongbang-ui-kit`의 「Codex」). 경로 칸은 틀의 기본값을 쓰고 묻지 않는다.
참고작은 원칙 · 짜임만 가져온다. 시안 프롬프트에 그대로 베끼지 말라고 적는다.

## 2. 시안 A~D
지금 가장 중요한 화면 하나를 찍어(찍는 방법은 `appgongbang-ui` 3단계. 화면이 아직 없으면 화면 내용을 글로 적어) 「그림 명령」에 넘기고, 판 모양 · 머리표 · 버튼 · 색이 **서로 뚜렷이 다른** 네 벌을 동시에 뽑는다. 프롬프트마다 넣을 것:
```
Redesign the UI of this game screen (attached). Output ONE <방향> image, aspect ratio <비율>, <크기>, a polished UI mockup of the SAME screen with the SAME layout and the SAME information; only the UI skin changes.
Keep: <남길 그림 · 캐릭터>, all text exactly as in the screenshot: <글자 전부>.
New UI style <A~D> (original, do not copy any existing game), inspired only in principle by <참고작>:
- Panels: <면 색 hex, 테 두께 · 색, 모서리 px, 그림자>
- Headers: <모양, 색, 글자>
- Color set: <색 hex와 쓰임>. <강조색> ONLY for the one main CTA.
- Buttons: <모양, 입술, 아이콘>
- Consistent radius and border on every element so it reads as one UI set.
Save it as <이름>.png.
```
- 그림 도구는 크기를 정확히 지키지 않는다. 받으면 비율을 재서 기준과 2% 넘게 다르면 다시 뽑는다.
- 「그림 명령」이 Codex면 `appgongbang-ui-kit`의 「Codex」대로 저장 실패 · 한도를 확인한다.

## 3. 고르기 ★
네 장을 나란히 보여 주고 고르게 한다. 색만 다르게 보고 싶다고 하면 고른 안의 색 후보를 2~3개 더 뽑는다. 사용자가 고르기 전에 다음 단계로 가지 않는다.

## 4. 기준 문서 쓰기
- 고른 그림을 「시안 폴더」에 두고 「기준 그림」 · 「기준 크기」 칸에 적는다. 「기준 문서」에 이미 파일이 있으면 옛 방향이다. 새 문서로 바꾸되 덮기 전에 사용자에게 알린다.
- 그림을 기준 크기로 맞춘 뒤 색(hex) · 모서리 · 테 · 글자 크기를 **재서**, `style-template.md`(이 스킬 폴더)의 틀대로 채워 「기준 문서」 경로에 쓴다. 잴 수 없는 값은 추정이라고 표시한다.
- 글꼴은 그림에 가장 가까운 상업 무료 글꼴을 본문 · 굵게 하나씩 고른다(규칙은 `appgongbang-ui` 「글꼴」). 두 후보를 같은 글자로 찍어 보고 정한다.
- 그 문서의 격자 · 글자 수치를 `appgongbang.md`의 「글자 · 여백 규칙」에 요약한다.
- 옛 방향의 문서 · 규칙이 있으면 "이 문서로 덮였다"고 표시해 둘이 동시에 기준이 되지 않게 한다.

## 5. 다음
확인한 파일만 경로로 커밋한다. 사용자에게 고른 그림과 기준 문서 경로를 보여 주고 `/appgongbang-ui-kit`으로 이어 간다.
