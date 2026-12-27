# PMskills

아이디어를 기획서로 만들고 점검하는 Claude 스킬 `pm-planner`가 들어 있습니다.

## 설치

Claude Code에서는 저장소 주소로 바로 설치할 수 있습니다 (2.1.275 이상).

```
/plugin install pm-planner --marketplace Freedobby-0321/PMskills
```

이전 버전은 두 번에 나눠 입력합니다.

```
/plugin marketplace add https://github.com/Freedobby-0321/PMskills
/plugin install pm-planner@pmskills
```

내려받아 설치하는 방법은 [dist/INSTALL.md](dist/INSTALL.md)에 있습니다. 스킬을 고친 뒤에는 `python3 scripts/build_dist.py`로 배포 파일을 다시 만듭니다.

## 사용

이 저장소에서 Claude Code를 열고 평소처럼 말하거나 `/pm-planner`를 입력합니다.

| 하고 싶은 일 | 예시 |
|---|---|
| 기획서 만들기 | `동네 반찬가게 예약 앱 기획해줘` |
| 아이디어 검증 | `이 아이디어 될까? 싸게 확인할 방법 알려줘` |
| 기획서 점검 | `docs/기획서.md 허점 봐줘` |
| 개발 단계 나누기 | `이 PRD로 실행 계획 짜줘` |
| 팀 양식 저장 | `우리 팀 기획 양식 정해두자` |

결과물은 `docs/planning/`에 저장됩니다. 다른 프로젝트에서 쓰려면 `.claude/skills/pm-planner` 폴더를 그 프로젝트의 `.claude/skills/`에, 모든 프로젝트에서 쓰려면 `~/.claude/skills/`에 복사합니다.

## 어디서 무엇을 가져왔나

| 원본 | 가져온 것 | 뺀 것 |
|---|---|---|
| [superpowers](https://github.com/obra/superpowers) | 묻기 전에 조사, 접근 2~3개 비교, 승인 전 구현 금지, 작은 작업 단위 | 긴 문답, 개발 전용 절차(TDD, 커밋, 하위 에이전트) |
| [pm-skills](https://github.com/phuryn/pm-skills) | 1~2쪽 PRD, 가치 제안, 가정 공격과 저비용 실험 | 60개가 넘는 개별 스킬, 아이디어 10개 내기 |
| [show-me-the-prd](https://github.com/fivetaku/show-me-the-prd) | 과거 행동을 묻는 질문, 질문 횟수 제한, 초안 먼저, 가정 표, 인수 기준 | 문서 5개 세트, 이미지 수집, 점수표 |
| [hallmark](https://github.com/Nutlope/hallmark) | 원본을 고치지 않는 점검 보고, 수치·후기 날조 금지 | 웹 디자인 규칙 전체 |
| [skill-creator](https://github.com/anthropics/skills) | 팀 양식·용어·금지 표현을 파일로 남겨 재사용 | 스킬 평가 도구 |

원본 라이선스는 [THIRD_PARTY_LICENSES.txt](.claude/skills/pm-planner/THIRD_PARTY_LICENSES.txt)에 있습니다.

## 라이선스

[MIT](LICENSE). 참고한 프로젝트의 라이선스 고지는 [THIRD_PARTY_LICENSES.txt](.claude/skills/pm-planner/THIRD_PARTY_LICENSES.txt)에 있습니다.
