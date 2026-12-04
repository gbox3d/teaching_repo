# _forAI Guide

## 목차

- [한 줄 요약](#한-줄-요약)
- [읽는 순서](#읽는-순서)
- [에이전트 지침 위치](#에이전트-지침-위치)
- [문서 역할](#문서-역할)
- [현재 스냅샷](#현재-스냅샷)
- [강의 영상 작업](#강의-영상-작업)
- [유지 규칙](#유지-규칙)

## 한 줄 요약

이 디렉터리는 `teaching_repo` 작업을 이어받을 때 필요한 AI 작업 문맥을 정리해 두는 곳이다.

## 읽는 순서

이 폴더를 읽기 전에 저장소 루트의 [`AGENTS.md`](../AGENTS.md)를 먼저 읽는다. 과목 폴더 안의 일을 맡으면 그 과목의 `AGENTS.md`도 읽는다.

1. `README.md`
2. `inventory.md`
3. `memo.md`
4. `dev_log.md`
5. `plan.md`

## 에이전트 지침 위치

| 파일 | 내용 |
|---|---|
| [`AGENTS.md`](../AGENTS.md) | 저장소 지도, 공개 저장소 규칙, 사이트 빌드·검증, 여러 에이전트로 작업하는 방식(독립 검증 루브릭) |
| [`android_programming/AGENTS.md`](../android_programming/AGENTS.md) | Android 과목, `tools/wleno`(시뮬레이터와 제어 API `control/`)의 범위·함께 고칠 곳·검증 |
| [`web_programming/AGENTS.md`](../web_programming/AGENTS.md) | 웹 과목의 범위·예제 작성 규칙·함께 고칠 곳·검증·결정 사항 |
| [`open_source_ai/AGENTS.md`](../open_source_ai/AGENTS.md) | 오픈소스 AI 과목의 수업·예제 규칙·함께 고칠 곳·검증 |
| 같은 폴더의 `CLAUDE.md` | `@AGENTS.md` 한 줄. Claude Code가 그 폴더의 `AGENTS.md`를 읽게 한다 |

## 문서 역할

- `inventory.md`: 저장소에 실제로 있는 구조, 엔트리포인트, 빌드/검증 명령을 기록한다.
- `plan.md`: 앞으로 진행할 개발 계획과 우선순위만 기록한다.
- `memo.md`: 프로토콜, 핀맵, 기본값, 디버깅 교훈 같은 참고 메모를 모은다.
- `dev_log.md`: 날짜별 작업 이력과 `_forAI` 정리 내역을 남긴다.
- `lecture-video.md`: 강의 편집·게시 작업의 재사용 스킬, 로컬 산출물, 단계별 완료 근거를 찾는 진입점이다.

## 현재 스냅샷

기준일은 2026-12-04이고 교재 내용은 커밋 `8d2ba09`(이교수님 결정 5가지 반영)와 `68e1d7b`(오픈소스 AI 특강 `chatbot_finetune`) 기준이다. `55e9751` 뒤로 웹 14주 폴더 이름 변경(`3859e39`, 11-30), Android 13~15주 정리(`5639c10`·`115e213`, 12-01), 웹 14주를 2차 과제 주로 바꾼 커밋(`f5bc829`·`3c7e24c`, 12-01), 오픈소스 AI 10주 도구 호출과 `tools/wleno/control` 통합(`5be35f1`~`912eaf2`, 12-03의 6개)이 올라갔다. 목록은 `dev_log.md`에 있다.

- 대상 플랫폼: 공개 수업교재 저장소(GitHub `gbox3d/teaching_repo`) + GitHub Pages 슬라이드 도서관
- 사이트: 61개 덱, 한글·영문 각 1,226장(Android 20개·377장, 웹 22개·393장, 오픈소스 AI 19개·456장). 2026-12-04 커밋 직전의 작업 트리에서 총괄 세션이 Windows에서 돌린 `npm run build`와 `npm test`가 통과했다. 장 수는 `5639c10`에서 1,220장(Android 14주 덱이 줄었다), `f5bc829`에서 61개 덱·1,235장(웹 특강 `spa_todo_react`가 생겼다), 2026-12-04 오픈소스 AI 특강 교체(`chatbot_rag_finetune`을 내리고 `chatbot_finetune`을 올림)로 1,226장이 됐다.
- 메인 엔트리포인트: `README.md`(교재 색인), `scripts/render-site.mjs`(빌드), `scripts/check-site.mjs`(검증), `site/catalog.json`(덱 목록)
- 비공개 짝 저장소: `univ_scoring_works/teaching_materials_private/`(강의 대본·실습 해답·평가 자료)

| 과목 | 지금 구조 | 2026-11-19 이후 변경 |
|---|---|---|
| 모바일프로그래밍(Android) | 1~3주 `StudentCard`, 4~10주 SmartIO, 11~15주 새 앱 RoomControl을 PC 시뮬레이터 WlEno와 AAR(`wleno-android-0.1.0.aar`)로 수업한다(커밋 `738c81f`). 13주는 온습도·호출, 14주는 과제 주(1일차 과제 지침, 2일차 계획안 발표, 계획안 10 + 시연 영상 12 + 보고서 8 = 30점), 15주는 8주 방식의 문제 은행 기말(b01~b05, 20점)이다(`5639c10`, `115e213`). 옛 11~15주(연락처·BLE 보드)는 `specials/legacy_week11~15`의 보존 특강 1~5다 | WlEno 2.0.0에 맞춘 문서(`python main.py`, 연결·해제 때 상태 유지)와 11~15주 예제의 주소 오류 표시 지우기(`543ab2e`). 13·14주 폴더 맞바꿈과 14주 과제 주·15주 문제 은행(`5639c10`), 최종 시연을 2~3분 시연 영상으로 채점하고 나만의 장면 버튼을 필수로 함(`115e213`). 2026-12-04 결정 반영: 시험 오픈북·AI 허용, 영상 길이 -1·영상 없음 0, 소스 누락·빌드 실패 -2(제안값, 확인 대기) |
| 웹프로그래밍 | 15주. 방명록을 주차마다 넓히고(10주 배열, 11주 객체·JSON 저장, 12주 타이머와 공개 API GET, 13주 방명록 CRUD), 14주는 2차 과제 주다(`week14_guestbook_project`. 13주 완성본에 자기 홈·내 정보를 넣은 세 페이지 사이트, 1일차 과제 지침, 2일차 계획안 발표 5점, 15주 2일차 최종 제출 15점 = 시연 영상 9 + README 6). 15주는 문제은행 기말과 2차 과제 최종 제출이다. 특강은 배열 심화, 지도, Supabase 방명록, 신시사이저, HTTP 홈 IoT, hash SPA, 할 일 목록·SPA·React(`spa_todo_react`, 옛 14주 수업) 일곱 개다. 13주와 14주 과제는 Git 제외 `config.json`에서 주소·공개 키·`BOOK_ID`를 읽는다. 12주 선택 방명록·15주 REST 문항·hash SPA 04·Supabase 특강은 `config.example.js`(주소·`BOOK_ID`)를 읽고 공개 키를 처음 열 때 묻는 창으로 받아 localStorage에 둔다. 편집 키는 없어졌고 공용 공개 키로 모든 태그의 글을 수정·삭제할 수 있다 | C01 개편(`393c757`), W3.CSS 예제와 12·13주 실습 정리(`b1d2aa4`), 검토 기록 Git 제외(`116c8e8`). 설정 패널 삭제와 공개 키 localStorage·**공개 키 지우기**, 12주 타이머 예제 `ex01b`~`ex01d`(`8cc49ea`). 12주 공개 API(환율·타로·공휴일)와 13주 `week13_guestbook_crud`, 편집 키 폐지(`bd02eaa`). 12주 선택 예제 `ex07` 도시별 기온과 슬라이드의 전체 요청 주소(`e513180`). 과목 페이지 목차를 주차별 수업과 특강 두 묶음으로 나눔(`9202f5d`), 12주 `ex05`·`ex06` 보완(`3ccf38d`). 특강 홈 IoT 시뮬레이터가 소문자 드라이브(`c:`) 경로에서 화면 파일을 404로 주던 결함 수정과 Windows 전용 시험, 문구 검사기 사본 `check_ui_copy.mjs`의 Windows 경로·NFD 보완(`6872119`). 14주를 할 일 목록·hash 필터·React 소개로 다시 씀(옛 14주 예제 49개 삭제, 폴더 이름 유지, 15주 문제은행은 그대로, `3d6597c`). CDN이 막힌 날은 React 구간 대신 hash 화면 하나를 더 만든다(`55e9751`). 14주 폴더 이름 `week14_spa_todo`(`3859e39`). 14주를 2차 과제 주로 바꾸고 할 일 목록·SPA·React를 특강 `spa_todo_react`로 옮김(`f5bc829`, 옛 주소 두 개는 `formerIds`). 2차 과제 배점 5+15와 시연 영상 채점(`3c7e24c`). 2026-12-04 결정 반영: 시험 오픈북·AI 허용, 영상 길이 -1·영상 없음 0, localhost로만 보였거나 Pages가 열리지 않으면 -0.5(제안값, 확인 대기), 수업용 Supabase 주소는 공개 문서에 써도 됨 |
| 오픈소스 AI 응용 | 15주. 10~15주는 시뮬레이터 제어, 초소형 툴 호출 모델, 제어 LoRA, Streamlit 제어 화면, 챗봇 과제와 AI 성능 평가로 바뀌었다(커밋 `0b2048c`, `29a667a`). 사이트 특강은 `huggingface_hub`·`pytorch_basics`·`chatbot_finetune`·`reasoning_tips`이다. 이전 기말 챗봇 특강 `chatbot_rag_finetune`(2026-12-04 사이트에서 내림)과 옛 10~13주 원고 `specials/project_delivery/`는 사이트에 올리지 않은 보존 자료다. 10~13주는 PyPI의 `wleno==0.1.0`을 `uv sync --locked`로 설치한다 | 10~13주 문서를 WlEno 2.0.0에 맞춤(`543ab2e`). 7주 GGUF 확인(`da9403b`), 기말 챗봇 평가셋 v1.1(`3b61866`), 9주 Streamlit 실행·빈 답변 처리(`9d42398`, `97aa3cd`), 추론 원문 관찰 복습 특강(`f5d0dc1`). 기말 챗봇 개선 특강(평가·RAG·LoRA·추론 버그, `f246e24`). 10주는 PyPI의 `wleno`를 `uv sync --locked`로 설치하고 학생용 ZIP을 릴리스에 올림(`378745a`, `b821770`, `d0ad054`). 10주 도구 호출을 `wleno.control`의 `Board.execute()`로 실행하고 평가 과정을 예제에 공개, 11~13주도 PyPI `wleno`로 설치(`5be35f1`~`912eaf2`, 12-03. `72e7b03`의 REST Client·로컬 서버 설계는 `722c49e`에서 되돌림). 기말 챗봇 파인튜닝 키트 특강 `chatbot_finetune`(3교시)과 14주 제출 방식(모델은 Hugging Face·Ollama, 하네스는 GitHub, 2026-12-04). 2026-12-04 결정 반영: 8주 시험 오픈북·AI 허용, 성적 비율 금지 규정 삭제 |
| 공용 도구 | `tools/wleno`(LAN 시뮬레이터 2.0.0, 제어·평가·학습 API `control/`, 시험 `tests/`, Android AAR 프로젝트 `android/`), `tools/pyproject.toml`(PyPI 패키지 `wleno` 0.1.0), `tools/github-classroom-pc-reset` | `tools/wleno`를 모듈 7개·시험 35개·REST Client 예제로 다시 작성(`sim.py`·uv 설정 삭제), `tools/bleuno-control`의 프롬프트·설명 수정(`543ab2e`). `wleno` 패키지와 PyPI 게시 워크플로(`b3f25da`). 릴리스 `wleno-v0.1.0`과 PyPI 게시 성공(2026-11-25). `tools/bleuno-control`을 `tools/wleno/control`로 옮기고 그 폴더의 uv 프로젝트(`pyproject.toml`·`uv.lock`)를 지움(`5be35f1`). 시험은 `tools/wleno/tests` 하나로 합쳐 50개다(2026-12-04 총괄 실행) |

검증하지 않은 것은 다음과 같다. 웹은 공용 Supabase에 `enable-public-crud.sql`이 적용됐는지, 공개 키만으로 PATCH·DELETE가 되는지, Pages 화면에서의 조회를 확인하지 않았다. 13주 `config.json` 흐름의 브라우저 확인 기록도 이 저장소에 없다. 홈 IoT `6872119` 수정은 Windows에서 시험과 HTTP 응답으로만 확인했다. 웹 특강 `spa_todo_react`(옛 14주)의 CDN 세 주소가 실습실 망에서 열리는지 확인하지 않았다. Android는 새 11~15주 예제와 15주 문제 은행 starter 빌드, AAR 재빌드, 실기기·학교 Wi-Fi 연결을 확인하지 않았다. 오픈소스 AI는 실습실 Windows·GPU에서 모델·학습 실행과 10주 ZIP의 PyPI 설치를 재현하지 않았다. 특강 `chatbot_finetune`은 작성 세션이 기준 PC(RTX 5060 8GB)에서 끝까지 돌렸다고 과목 지침에 적었다. 총괄은 시험 94개만 다시 돌려 통과를 확인했고 GPU 단계는 돌리지 않았다. 12-03 오픈소스 AI 10주 커밋 6개는 총괄 독립 검토를 받지 않았다. 비공개 짝 저장소는 2026-12-04에 세 과목 8주 대본과 웹 15주 대본·해답의 시험 규칙(오픈북·AI 허용), 웹 2차 과제 배점, 오픈소스 AI 15주 제출 방식만 맞췄다. Android 15주 대본·해답과 Android 강의계획에는 현행 안내만 넣었다. Android 11~14주와 웹 13·14주의 비공개 폴더는 아직 옛 이름이고, Android 15주를 포함한 대본·해답도 새 구조로 다시 쓰지 않았다. 새 특강 `chatbot_finetune`의 비공개 대본·해답은 없다.

이전 통합 검증 기준(2026-11-14, 51개 덱·한글·영문 각 1,069장)과 과거 작업 로그의 장 수는 해당 시점 기록으로 보존한다.

## 강의 영상 작업

[강의 영상 인수인계](lecture-video.md)에서 시작한다. 재사용 절차와 검사기는 `myAISkills`의 `lecture-video-editing` 스킬이 정본이다. 영상과 LMS 증거는 공개 Git에 포함되지 않으며, 기존 작업 재개는 로컬 상태·최신 검증 보고서와 실제 산출물을 대조한다. 그 문서가 가리키는 Android 11주 예제는 2026-11-18 개편으로 `android_programming/specials/legacy_week11_content_provider/`로 옮겨졌다(`plan.md`의 공용 작업 참고).

## 유지 규칙

- 계획이 아닌 참고 정보는 `plan.md`가 아니라 `memo.md`에 둔다.
- 저장소 구조나 실행 명령이 바뀌면 `inventory.md`를 먼저 갱신한다.
- 작업 이력은 날짜를 붙여 `dev_log.md`에만 남긴다.
- 새 작업을 시작할 때는 `inventory.md`와 `memo.md`를 먼저 읽고, 실제 할 일은 `plan.md`에서 확인한다. `dev_log.md` 최신 날짜 이후의 `git log`와 `git status`도 본다.
- 과목 전용 규칙은 과목 `AGENTS.md`에, 저장소 공통 작업 규칙은 루트 `AGENTS.md`에 둔다. `_forAI`에는 같은 규칙을 다시 적지 않고 링크한다.
- `_forAI` 문서에 작업 PC의 절대 경로, 서버·장비 주소와 호스트 이름, 키 값을 쓰지 않는다.
- 모든 문서에는 제목 바로 아래에 `## 목차` 섹션을 둔다.
- 사용자 동의 없이 git commit을 하지 않는다.
- 사용자 동의 없이 `_forAI/` 문서를 수정하지 않는다.
