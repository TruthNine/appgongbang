---
name: game-apk
description: game-project.md가 있는 게임 프로젝트의 Android 빌드를 폰에서 볼 때. /game-apk, "APK 빌드해줘", "폰에서 봐"라고 할 때, 또는 작업을 기본 브랜치에 병합한 뒤(사용자 규칙: 병합하면 최신 APK를 빌드해 폰에 설치). 여러 세션이 동시에 끝나면 한 번만. slime-life에서는 slime-apk를 쓴다.
---

# 게임 APK 빌드 · 설치

먼저 `game-project.md`를 읽는다. 없으면 `/game-setup`부터. 「빌드(개발)」 · 「앱 id」가 `없음`이면 Android 빌드가 없는 프로젝트라고 알리고 멈추고, `미정`이면 프로젝트에서 찾아보고 없으면 물어 파일에 채운다. 빌드를 시키면 **빌드 + 설치 + 실행까지 묻지 않고** 한다.

## 1. 빌드 (백그라운드)
- 「빌드(개발)」을 돌린다. 사용자가 "릴리스"라고 하면 「빌드(릴리스)」.
- 실패하면 로그에서 `error`를 찾아 원인을 보고한다. 끝나면 「테스트 뒤 되돌릴 파일」을 되돌린다.

## 2. 설치 · 실행
「adb」 칸의 명령을 쓴다. 「기기」가 있으면 `-s <기기>`를 붙인다.
```
adb install -r <나온 apk>
adb logcat -c
adb shell monkey -p <앱 id> -c android.intent.category.LAUNCHER 1
```
폰이 안 잡히면(`adb devices`에 없음) 그때만 USB 연결을 부탁한다.

## 3. 확인
- 몇 초 뒤 폰에서 찍어 저장소 밖 임시 폴더로 가져와 사용자에게 보여 준다(SendUserFile이 있으면 그것으로). 접는 폰처럼 화면이 여럿이면 `screencap`에 `-d <화면 id>`를 붙인다.
```
adb shell screencap -p /sdcard/first.png
adb pull /sdcard/first.png <임시 폴더>/first.png
```
- `adb logcat -d`에서 예외 · 크래시를 찾아 있으면 알린다.
- 광고가 안 뜨면 폰 잠금부터 본다(`adb shell dumpsys window policy`의 showing). 잠금화면 위에서는 광고가 안 뜰 수 있으니 잠금을 풀고 테스트하라고 말한다.

## 4. 보고
빌드 시간, 설치 · 실행 결과, 첫 화면 캡처, 로그 이상 여부를 한두 줄로.
