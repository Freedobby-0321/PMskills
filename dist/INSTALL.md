# pm-planner 설치

아이디어를 기획서로 만들고, 검증·실행 계획을 짜고, 기존 기획서의 허점을 점검하는 한국어 Claude 스킬입니다.

| 파일 | 쓰는 곳 |
|---|---|
| [pm-planner.zip](pm-planner.zip) | claude.ai 업로드, Claude Code 설치 |
| [pm-planner.skill](pm-planner.skill) | 같은 내용. Claude 대화에 파일로 주고받을 때 |

GitHub에서는 파일을 누른 뒤 **Download raw file** 버튼으로 받습니다.

## Claude 웹·데스크톱 앱

1. **Customize > Skills**에서 **+** → **Create skill** → **Upload a skill**을 누릅니다.
2. `pm-planner.zip`을 올립니다.

화면 구성은 앱 버전이나 조직 설정에 따라 다를 수 있습니다. 최신 방법은 [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)를 확인하세요. 올린 스킬은 본인 계정에서만 보입니다.

## Claude Code

Claude Code에서는 저장소 주소로 바로 설치할 수 있습니다 (2.1.275 이상).

```
/plugin install pm-planner --marketplace Freedobby-0321/PMskills
```

이전 버전은 두 번에 나눠 입력합니다.

```
/plugin marketplace add https://github.com/Freedobby-0321/PMskills
/plugin install pm-planner@pmskills
```

파일로 직접 설치할 수도 있습니다.

모든 프로젝트에서 쓰기 (macOS, Linux):

```bash
mkdir -p ~/.claude/skills && unzip -o pm-planner.zip -d ~/.claude/skills
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills"
Expand-Archive -Force pm-planner.zip "$HOME\.claude\skills"
```

한 프로젝트에서만 쓰려면 그 프로젝트의 `.claude/skills/`에 풉니다.

## 확인

새 대화에서 `동네 반찬가게 예약 앱 기획해줘`라고 말하거나, Claude Code에서 `/pm-planner`를 입력합니다(플러그인으로 설치했다면 `/pm-planner:pm-planner`).

## 업데이트와 삭제

업데이트는 새 파일을 같은 방법으로 다시 설치합니다. 삭제는 앱의 Skills 화면에서 지우거나 `.claude/skills/pm-planner` 폴더를 지웁니다.

## 라이선스

MIT. 압축 파일 안의 `LICENSE.txt`와 `THIRD_PARTY_LICENSES.txt`를 함께 유지해 주세요.
