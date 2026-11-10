---
name: game-ship
description: game-project.md가 있는 게임 프로젝트에서 작업 단위가 끝나 머지까지 올릴 때. /game-ship, "머지해줘", "올려줘". slime-life에서는 slime-ship을 쓴다.
---

# 게임 머지까지

먼저 `game-project.md`를 읽는다. 없으면 `/game-setup`부터. 칸이 `없음`이면 그 단계를 건너뛰고, `미정`이면 필요할 때 물어 파일에 채운다. 단 「머지 방식」이 비었거나 `미정`이면 묻지 않고 `--no-ff`로 한다. 실패하면 멈추고 알린다. 안내 · 커밋 설명은 한국어.

## 0. 작업 폴더 확인
- 「작업 폴더」에서 `git status -sb`로 브랜치 · 수정 파일을 본다. 내 작업이 아니면 건드리지 말고 알린다.
- 「공유 트리」가 있으면 그곳에서 브랜치를 바꾸지 않는다. 그쪽에서 고친 파일은 같은 내용을 작업 폴더로 옮겨 커밋한다.

## 1. 테스트 (백그라운드, 폴링 금지)
- 「테스트(전체)」를 돌린다. 머지 직전이므로 부분 실행으로 대신하지 않는다.
- 「결과 읽는 곳」에서 통과/전체 수를 읽는다. 실패하면 원인을 고치고 다시. 고칠 수 없으면 멈추고 보고.
- 「테스트 뒤 되돌릴 파일」을 `git restore`로 되돌린다(의도한 변경 제외). 「커밋 금지」 파일은 add하지 않는다.

## 2. 커밋
1. 기본 브랜치에 있으면 작업 폴더에서 `claude/<짧은-주제>` 브랜치를 먼저 만든다.
2. `git status`로 본 파일 중 **확인한 파일만 경로를 하나씩** `git add`. `git add -A` · 폴더째 add 금지.
3. 메시지는 접두어(`feat:` · `fix:` · `docs:` · `리뷰:` 등) + 한국어 한 줄 요약(무엇이 되는지) + 필요하면 본문.

## 3. PR (「머지 방식」이 `--no-ff`면 건너뛰고 4단계의 로컬 병합으로)
- `git push -u origin <브랜치>`
- `gh pr create -R <GitHub> --base <기본 브랜치> --title "<한국어 제목>" --body "<한 것 · 테스트 결과>"`
- 「테스트 통과 후」가 `머지 전에 묻기`면 여기서 PR 링크를 주고 멈춘다. 머지하라고 하면 4단계부터 잇는다.

## 4. 머지
- PR이면: `gh pr merge <N> -R <GitHub> <머지 방식> --delete-branch`. 「머지 방식」을 그대로 쓴다.
- `--no-ff`면: 「테스트 통과 후」가 `머지 전에 묻기`일 때만 묻는다. 기본 브랜치가 나가 있는 폴더(worktree에서 일했으면 원래 저장소)에서 `git switch <기본 브랜치>` → `git pull --ff-only` → `git merge --no-ff <브랜치> -m "Merge: <한국어 제목>"` → `git push origin <기본 브랜치>`. 5단계는 건너뛰고 6단계로.
- squash · rebase · fast-forward 머지는 쓰지 않는다. 그래프에 기능마다 곁가지 하나와 병합 커밋 하나가 남아야 한다.

## 5. 폴더 맞추기
공유 트리가 없을 때(작업 폴더):
1. `git switch <기본 브랜치>`
2. `git pull --ff-only`
3. `git branch -D <브랜치>`

공유 트리가 있을 때(브랜치 전환 없이, 로컬 브랜치는 작업 폴더에서 지운다):
1. `git -C <공유 트리> fetch origin`
2. 머지된 경로 중 공유 트리에 미커밋 수정이 있는 파일은 `git hash-object`와 `git rev-parse origin/<기본 브랜치>:<경로>`를 대조한다. 같으면 그 경로만 `git restore`, 다르면 **멈추고 묻는다.**
3. `git -C <공유 트리> merge --ff-only origin/<기본 브랜치>`. 나머지 미커밋 작업은 그대로 둔다.

## 6. 정리 (두 경로 모두)
1. worktree에서 일했으면 원래 저장소에서 `git worktree remove <worktree 경로>` → `git worktree prune`.
2. 내 브랜치: `git branch -d <브랜치>`. 원격에 있으면(`git ls-remote --exit-code --heads origin <브랜치>`) `git push origin --delete <브랜치>`.
3. 남은 머지 브랜치: `git fetch --prune` 뒤 `git branch --merged <기본 브랜치> --list 'claude/*'`와 `git branch -r --merged origin/<기본 브랜치> --list 'origin/claude/*'`를 지운다. **다른 세션이 작업 중인 브랜치는 빼고**(`git worktree list`에 나가 있거나, 연결된 세션 중 작업 중인 세션의 브랜치).

## 7. 보고
한 줄: PR 링크(또는 병합 커밋), 테스트 수, 폴더 풀 · 정리 여부. 큰 기능이면 `/game-done`을 권한다.
세션은 스스로 지울 수 없으니 끝에 「정리 끝, 이 세션 삭제해도 됨」을 남긴다. 세션을 연 부모 세션이 그 세션을 삭제한다.
