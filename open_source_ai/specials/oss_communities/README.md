# 특강 — 오픈소스 커뮤니티 활용: GitHub·Hugging Face·Ollama·PyPI

## 강의 영상 바로가기

더빙 없이 영어·중국어(간체)·한국어 자막과 배경음악으로 만든 특강 영상이다. 재생 설정(CC)에서 자막 언어를 바꿀 수 있다.

- [특강 — 오픈소스 커뮤니티 활용 — GitHub · HF · Ollama · PyPI (YouTube)](https://youtu.be/kp90lI6TCtQ)
- [전체 재생목록 — 오픈소스 AI 응용 (Open Source AI) 강의 (YouTube)](https://www.youtube.com/playlist?list=PLTTGRK2gBKCQ)

## 이 특강 질문

> 오픈소스 커뮤니티에서 코드·모델·패키지를 어디서 찾고, 무엇을 근거로 믿고, 어떻게 예의 있게 참여하는가?

## 학습 목표

수업을 마치면 다음을 할 수 있다.

1. 저장소의 커뮤니티 파일(README·LICENSE·CONTRIBUTING·CODE_OF_CONDUCT·SECURITY·이슈 템플릿)을 GitHub가 찾는 위치에서 확인하고, 빠진 파일을 내 저장소에 채운다.
2. 중복 검색·재현 절차·기대와 실제·환경 정보를 갖춘 이슈 초안을 쓰고 홈 경로·계정·토큰을 가린다. 보안 문제는 공개 이슈가 아니라 비공개 보고 경로로 알린다.
3. 내 PC에만 있는 commit은 `git reset --soft`와 `git restore --staged`로, 이미 공유한 commit은 `git revert`로 되돌리고 `git reflog`로 확인한다.
4. Hugging Face `조직/이름` + commit, Ollama `이름:태그` + digest, PyPI `이름==버전` + hash로 자원을 고정해 적고, 원본 모델과 재배포본의 족보·라이선스·게이트를 근거와 함께 추적한다.
5. 트렌딩·다운로드·좋아요·자기 신고 점수·사람 투표 순위가 서로 다른 것을 재는 신호라는 점을 구분해 설명한다.
6. PyPI 프로젝트 페이지와 JSON API로 패키지 판단 카드를 만들고, `uv.lock`의 hash를 PyPI 파일과 대조하며, 이름 흉내·AI가 지어낸 이름·계정 탈취 같은 공급망 공격의 모양을 설명한다.
7. `uv init --package --python 3.12`로 만든 연습 저장소를 `uv build`로 묶어 wheel 안의 라이선스 파일과 메타데이터를 확인하고, `uv publish --dry-run`으로 올리기 직전 단계까지 점검한다.
8. 공용 PC에서 수업을 마칠 때 GitHub·Hugging Face·Ollama 로그인 흔적을 정리한다.

## 누적 결과물

이 특강의 결과물은 모두 1교시에 만드는 연습 저장소 `osa-community-student01` 하나에 쌓인다.

- 1교시: 커뮤니티 파일, `notes/community_check.md`, `notes/issue_draft.md`, `git log`의 revert commit
- 2교시: `notes/lineage.md`(한 모델의 족보 추적표)
- 3교시: `notes/package_card.md`(패키지 판단 카드와 빌드 기록), `pyproject.toml`의 라이선스 필드

정규 과제의 필수 조건은 아니다. 커뮤니티 파일과 이슈 양식은 팀 저장소를 열 때, 족보 추적표의 commit·digest 기록은 모델 출처를 적을 때, 판단 카드는 새 의존성을 `uv add` 하기 전에 다시 쓴다.

## 수업 흐름

| 블록 | 설명·시연 20분 | 직접 해결 실습 30분 | 핵심 증거 |
|---|---|---|---|
| 1교시 | GitHub: 커뮤니티 파일·이슈·기여 예절·되돌리기 | 연습 저장소의 커뮤니티 파일과 되돌리기 | `notes/community_check.md`, `git log`의 revert 커밋 |
| 2교시 | Hugging Face·Ollama: 이름·고정·족보·라이선스·순위 | 한 모델의 족보 추적표 | `notes/lineage.md` |
| 3교시 | PyPI와 레지스트리: 페이지·lock·공급망·빌드 | 패키지 판단 카드와 내 패키지 빌드 | `notes/package_card.md`, wheel 목록 |

각 블록은 설명·시연 20분, 실습 30분, 휴식 10분으로 운영한다. 마지막 3교시는 휴식 대신 공용 PC 정리 5분으로 마친다. 분반 시간표에 따라 두 블록과 한 블록이 다른 날에 배치될 수 있으며, 블록 순서는 바꾸지 않는다.

교시별 실습: [1교시](lab.md#1교시-실습--내-저장소-커뮤니티-점검과-되돌리기) · [2교시](lab.md#2교시-실습--한-모델의-족보-추적표) · [3교시](lab.md#3교시-실습--패키지-판단-카드와-내-패키지-빌드). 공용 PC 정리 순서는 실습지 공통 규칙에 있다.

## 준비물

- Git, VS Code, uv, Ollama, PowerShell, 브라우저. 설치 기준은 [필수 설치](../../ta_setup_guide.md#필수-설치)를 따른다.
- 수업 전에 Ollama에 `qwen3.5:2b`를 받아 둔다(`ollama list`로 확인). 실습 중에는 모델을 내려받지 않는다.
- 교재 `examples` 폴더를 작업 폴더 `$HOME\osa-practice\community-special\examples`로 복사하고 `uv sync`를 수업 전에 마친다. 복사 명령은 [실습지 공통 규칙](lab.md#공통-규칙)에 있다.
- 인터넷이 필요한 구간은 1교시 LICENSE 원문(choosealicense.com), 2교시 `ex04`(Hugging Face 저장소 정보)와 모델 목록 화면, 3교시 `ex05`(PyPI JSON API)·PyPI 프로젝트 페이지·SPDX 목록(spdx.org)이다. 나머지는 이 PC의 파일과 Ollama만 읽는다.
- 이 특강은 계정과 토큰이 필요 없다. 공개 정보만 읽고, 확장 문제에서 GitHub에 로그인할 때만 브라우저 InPrivate 창을 쓴다. 토큰을 쓰는 TestPyPI 확장은 개인 노트북에서만 한다. 이름과 이메일은 `student01`, `student01@example.com` 같은 수업용 값을 쓴다.
- 공용 PC는 수업 끝에 [리셋 도구](../../../tools/github-classroom-pc-reset/README.md#가장-쉬운-사용법)를 실행한다. 표준 이름의 SSH 키 파일까지 지우므로 개인 노트북에서는 실행하지 않는다.

## 자료 안내

- [PT 원고](slides.md): 세 번의 20분 설명·시연용 Marp 자료
- [영문 PT 원고](slides_en.md): 같은 장 구성의 영어판
- [실습지](lab.md): 1·2·3교시 문제, 힌트, 확장, 수업을 마칠 때의 공용 PC 정리
- [커뮤니티 지도](community_map.md): 코드·모델·실행·패키지·논문·대화 커뮤니티의 식별자·고정 수단·계정 조건·주의점 표
- [실행 예제](examples/README.md): 한 uv 프로젝트의 `ex01`·`ex02`(1교시) → `ex03`·`ex04`(2교시) → `ex05`·`ex06`(3교시)와 기록 양식 세 개
- 강의 대본: 강의자 별도 관리(비공개)

## 권장 진행 방식

1. 명령을 실행하기 전에 결과를 한 줄로 예상하고, 실행한 뒤 예상과 비교한다.
2. 이름만 적지 않는다. 고정 수단(commit·digest·hash)을 함께 적고, 다운로드·좋아요처럼 바뀌는 값에는 확인 시점을 붙인다.
3. Git 기본 명령(init·config·add·commit·branch·remote·push·pull)과 Fork→Issue→PR 흐름은 2주차에서 익힌 것을 그대로 쓴다. 이 특강은 그다음 단계인 커뮤니티 파일, 되돌리기(reset·revert·reflog), 공용 PC 정리를 더한다. SSH 키는 개인 노트북의 선택 확장으로 두고, GitHub Pages는 웹 프로그래밍 2주차 절차를 따른다.
4. 되돌리는 방법은 그 commit을 공유했는지로 고른다. 내 PC에만 있는 commit은 reset, 이미 push해 다른 사람이 받았을 수 있는 commit은 revert다. 기록을 지우는 `git reset --hard`와 `git push --force`는 쓰지 않는다.
5. 연습 이슈·PR은 내 연습 저장소와 2주차 짝 저장소에만 연다. 실제 오픈소스 프로젝트에 연습으로 올리면 메인테이너의 시간을 빼앗는다.
6. 레지스트리 페이지에 보이는 설치 명령(`pip install …`)은 그대로 실행하지 않는다. 판단 카드를 먼저 만들고, 쓰기로 했으면 과목 도구(`uv add`)로 옮겨 적는다.
7. 수업을 마칠 때 [공용 PC 정리](lab.md#공통-규칙)를 한다.

## 완료 기준

- [ ] 교재 폴더 밖에서 `uv init --package --python 3.12 --vcs none --author-from none`으로 연습 저장소를 만들고, 저장소 안 `git config`로 수업용 이름을 썼다.
- [ ] `ex01` 점검 전후를 비교해 커뮤니티 파일을 채웠고, LICENSE를 고른 이유를 한 줄로 적었다.
- [ ] `.env` 실수 commit을 reset으로, README를 잘못 고친 commit을 revert로 되돌리고 `git reflog`에서 두 동작을 찾았다.
- [ ] `notes/issue_draft.md`에 재현 절차·기대·실제·가린 환경 정보를 적었다.
- [ ] `notes/lineage.md`에 원본·GGUF 재배포본·Ollama 모델을 고정 수단·라이선스·근거와 함께 적었다.
- [ ] 모델 목록의 세 가지 정렬(Trending·Most downloads·Most likes) 위 3개를 확인 시점과 함께 비교했다.
- [ ] `notes/package_card.md`에 세 패키지의 판단 카드와 `uv.lock` hash 대조 결과를 적었다.
- [ ] `uv build`로 만든 wheel에서 라이선스 파일과 METADATA를 찾고, 격리 실행과 `uv publish --dry-run`을 마쳤다.
- [ ] 수업 끝에 공용 PC 정리를 마쳤다.

## 제출 증거

이 특강은 별도 제출물이 없다. 아래 증거를 개인 저장소에 누적한다.

1. `notes/community_check.md`: `ex01` 점검 전후, LICENSE를 고른 이유, 되돌리기 관찰 표, `git log --oneline`과 `git reflog` 출력
2. `notes/issue_draft.md`: 가린 환경 정보가 든 이슈 초안
3. `notes/lineage.md`: 족보 추적표, 게이트·라이선스 비교 문장, 실패 메시지, 순위 비교
4. `notes/package_card.md`: 판단 카드 세 장, hash 대조, wheel 목록, dry-run 결과
5. `git log --oneline` 결과(revert commit과 교시별 기록 commit)

터미널 출력과 `ollama show`의 FROM 줄에는 사용자 홈 경로가 들어 있을 수 있다. 기록하기 전에 홈 경로·계정 이름·이메일·토큰이 없는지 확인한다.

## 정규 수업 연결

이 특강은 정규 수업의 선행 조건이 아니다. 아래 주차·특강과 이어진다.

- [1주차](../../weeks/week01_oss_ai_ecosystem/README.md): 오픈소스와 오픈 웨이트의 차이, OSAID. 2교시의 라이선스 비교는 1주차 [공개 AI 프로젝트 탐색표](../../weeks/week01_oss_ai_ecosystem/lab.md#2교시-실습--공개-ai-프로젝트-탐색표)를 모델로 넓힌 것이다.
- [2주차](../../weeks/week02_git_github_license/README.md): 1교시의 출발점이다. 원격 연결과 push는 [2주차 1교시](../../weeks/week02_git_github_license/lab.md#1교시-실습--원격-연결과-충돌-1회-해결), Issue→Fork→PR은 [2주차 2교시](../../weeks/week02_git_github_license/lab.md#2교시-실습--짝-저장소에-제안하고-리뷰-받기), 라이선스 고르기는 [2주차 3교시](../../weeks/week02_git_github_license/lab.md#3교시-실습--라이선스-판별과-license-추가)를 다시 본다.
- [3주차](../../weeks/week03_reproducible_python/README.md): `uv.lock`과 비밀 분리. 1교시의 `.env` 되돌리기와 3교시의 hash 대조가 이어진다.
- [4주차](../../weeks/week04_ollama_local_llm/README.md): Ollama 모델 이름·태그와 Modelfile. 2교시 `ex03`이 이어진다.
- [Hugging Face 특강](../huggingface_hub/README.md): 모델 카드·revision·캐시를 더 자세히 다룬다.
- [챗봇 특강 제출 안내](../chatbot_finetune/examples/submission.md): Hugging Face와 ollama.com에 실제로 올린 절차다. [Hugging Face에 올리기](../chatbot_finetune/examples/submission.md#3-a-hugging-face에-올리기), [ollama.com에 올리기](../chatbot_finetune/examples/submission.md#3-b-ollamaollamacom에-올리기), [막히는 곳](../chatbot_finetune/examples/submission.md#막히는-곳)을 본다.
- [uv 사용 가이드](../../uv_guide.md#의존성-추가와-업데이트)와 [다른 PC에서 환경 재현하기](../../uv_guide.md#다른-pc에서-환경-재현하기): `uv add`·`uv.lock`·`uv sync --locked`.
- [GitHub 소스 배포 가이드](../../github_distribution.md#이미-추가한-파일-처리하기): 이미 commit하거나 push한 비밀 파일을 처리하는 순서.
- [공용 PC 리셋 도구](../../../tools/github-classroom-pc-reset/README.md#수업실-운영-권장-방식): 정리 범위와 한계는 [검증 상태와 한계](../../../tools/github-classroom-pc-reset/README.md#검증-상태와-한계)에 있다.
- [웹 프로그래밍 2주차](../../../web_programming/weeks/week02_github_pages/README.md): GitHub Pages로 저장소를 웹 주소로 공개하는 절차.

## 참고 자료

- [GitHub: 커뮤니티 건강 파일](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file)
- [GitHub: 저장소 라이선스](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)
- [GitHub: 비공개 취약점 보고 설정](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/configuring-private-vulnerability-reporting-for-a-repository)
- [Choose a License](https://choosealicense.com/), [SPDX 라이선스 목록](https://spdx.org/licenses/)
- [Contributor Covenant 3.0](https://www.contributor-covenant.org/version/3/0/code_of_conduct/), [Developer Certificate of Origin](https://developercertificate.org/)
- [Hugging Face: 게이트 모델](https://huggingface.co/docs/hub/models-gated), [Pull Request와 Discussions](https://huggingface.co/docs/hub/repositories-pull-requests-discussions)
- [Ollama: 모델 가져오기](https://docs.ollama.com/import), [Hugging Face GGUF를 Ollama로 실행하기](https://huggingface.co/docs/hub/ollama)
- [PyPI: 프로젝트 메타데이터](https://docs.pypi.org/project_metadata/), [JSON API](https://docs.pypi.org/api/json/), [흔한 공격](https://docs.pypi.org/using-pypi/package-security/common-attacks/), [Trusted Publishers](https://docs.pypi.org/trusted-publishers/)
- [uv: 패키지 빌드와 게시](https://docs.astral.sh/uv/guides/package/)
- [OpenSSF: 오픈소스 소프트웨어 평가 안내](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software)
- [CPython 개발자 안내: AI 도구 사용](https://devguide.python.org/getting-started/ai-tools/)
