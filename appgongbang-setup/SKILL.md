---
name: appgongbang-setup
description: 게임 · 앱 프로젝트에 앱공방(appgongbang-*) 스킬을 처음 쓸 때, 저장소 루트에 appgongbang.md가 없을 때(옛 game-project.md만 있을 때 포함), 또는 "앱공방 설정해줘", "이 프로젝트도 앱공방 쓰게 해줘"라고 할 때.
---

# 프로젝트 설정

앱공방 `appgongbang-*` 스킬은 프로젝트마다 다른 값(저장소 · 명령 · 경로 · 원칙)을 저장소 루트의 `appgongbang.md`에서 읽는다. 이 스킬은 그 파일 하나를 만든다. 안내는 전부 한국어.

## 0. 옛 설정 파일 옮기기
루트에 `appgongbang.md`가 없고 옛 이름 `game-project.md`가 있으면 `git mv game-project.md appgongbang.md`로 이름만 바꾸고(git이 아니면 그냥 이름 바꾸기), 4단계처럼 틀의 새 칸만 끼워 넣는다. 내용은 그대로 둔다.

## 1. 찾아서 채우기 (직접)
- 저장소: `git remote get-url origin`, 기본 브랜치
- 엔진: `ProjectSettings/ProjectVersion.txt`(Unity) · `project.godot`(Godot) · `*.uproject`(Unreal) · `pubspec.yaml`(Flutter) · `package.json`의 `react-native`(React Native) · `build.gradle`(Android) · `*.xcodeproj`(iOS) · 그 밖은 패키지 파일
- 명령: 있는 빌드 · 테스트 스크립트와 설정, 앱 id(Unity PlayerSettings, Godot `export_presets.cfg`, Android applicationId)
- 문서 폴더, `CLAUDE.md` · `AGENTS.md`에 적힌 규칙

## 2. 묻기
**엔진 먼저.** 1단계에서 엔진을 찾았으면 「Unity 6000.0으로 보여요, 맞나요?」로 확인만 하고, 못 찾았으면(빈 폴더 · 새 프로젝트) AskUserQuestion으로 고르게 한다: Unity / Godot / Unreal / 엔진 없는 앱(Flutter · React Native · 네이티브 등, 직접 적기). 고른 엔진에 따라 3단계에서 명령 예시 · 「엔진 용어」 표를 그 엔진 것만 남긴다.

그다음 찾을 수 없고 사용자만 정할 수 있는 것을 AskUserQuestion으로 한 번에 묻는다(최대 4개, 추천안을 맨 앞에). 보통 다음 넷:
- 테스트가 통과하면 묻지 않고 머지할까
- 연령 등급 · 과금 방식(없음 / 광고 / 인앱 / 뽑기)
- 깨면 안 되는 게임 원칙과 「재미 기준」(가장 신나야 하는 순간)
- 그림 · 소리를 만드는 도구

그래도 모르는 칸은 `미정`으로 둔다. 값을 지어내지 않는다.

## 3. 쓰기
`template.md`(이 스킬 폴더)의 틀대로 `appgongbang.md`를 저장소 루트에 쓴다. 이미 있으면 덮어쓰지 않고 빈 칸 · `미정`만 채운다. 명령 예시와 「엔진 용어」 표는 이 엔진 것만 남긴다(Unity면 표를 지우고, 그 밖 엔진이면 표의 칸을 사용자와 채운다). 「머지 방식」은 사용자가 따로 말하지 않으면 `--no-ff`로 둔다.
칸의 뜻: `없음`은 이 게임에 안 쓴다(다른 스킬이 그 단계를 건너뛴다), `미정`은 아직 안 정했다(필요해지면 그 스킬이 묻고 채운다). 안 쓴다고 확인한 칸만 `없음`으로 둔다. 비밀번호 · API 키는 적지 않는다.

## 4. 마무리
이미 있는 파일에 틀의 새 칸(밸런스 점검 · 플레이테스트 · 다듬을 목록 · 커밋 금지 · 재미 기준 등)이 없으면 끼워 넣는다. 다 끝나면 `/appgongbang`로 다음 할 일을 고른다.
채운 내용과 `미정` 칸을 짧게 보여 준다. 커밋 여부는 사용자에게 맡긴다.
