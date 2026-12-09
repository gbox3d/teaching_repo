# 오픈소스 커뮤니티 지도

특강 1~3교시에서 다루는 네 곳(GitHub, Hugging Face, Ollama, PyPI)과 그 밖에서 자주 만나는 커뮤니티를 한 장에 모았다. 어느 곳이든 같은 순서로 네 가지를 확인한다.

1. 이름과 고정 수단: 무엇으로 가리키고, 나중에 같은 것임을 무엇으로 다시 확인하는가(commit, digest, 버전과 hash).
2. 올린 사람: 공식 조직인가, 재배포한 개인인가.
3. 라이선스와 게이트: 받기 전에 동의해야 하는 조건이 있는가.
4. 대화하는 곳과 규칙: 질문·버그·보안 문제를 각각 어디에 쓰는가.

이 지도에는 수치를 적지 않는다. 무료 한도, 요금, 요청 한도처럼 자주 바뀌는 값은 공식 페이지 링크만 두었다. 수업에서 쓸 때는 그 페이지를 열어 확인 시점과 함께 적는다. 표의 사실은 각 공식 문서를 2026년 12월에 확인한 것이고, 공식 문서 대신 기사로 확인한 항목은 「기사 기준」으로 표시했다.

## 코드

| 커뮤니티 | 무엇이 모이나 | 식별자·고정 수단 | 계정 없이 할 수 있는 것 | 이 과목에서 쓰는 법 | 주의 |
|---|---|---|---|---|---|
| [GitHub](https://github.com/) | 소스 코드, 이슈, PR, Discussions, 릴리스 | `소유자/저장소` + commit, 태그 | 공개 저장소 열람, clone, 릴리스 받기 | [2주차](../../weeks/week02_git_github_license/README.md) Fork→PR, [1교시 실습](lab.md#1교시-실습--내-저장소-커뮤니티-점검과-되돌리기)의 커뮤니티 파일 | LICENSE가 없으면 기본 저작권이 적용되어 보기와 fork 말고는 허락이 없다([라이선스 안내](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)). 커뮤니티 파일은 루트·`docs/`·`.github/`에서 찾는다. 2025-05부터 로그인 없는 clone·raw·API 요청의 한도가 줄었다([변경 공지](https://github.blog/changelog/2025-05-08-updated-rate-limits-for-unauthenticated-requests/)). 공용 PC에서 로그인했다면 [리셋 도구](../../../tools/github-classroom-pc-reset/README.md)로 정리한다 |
| [GitLab.com](https://gitlab.com/) | 소스 코드, 이슈, Merge Request(MR), CI | `그룹/프로젝트` + commit, 태그 | 공개 프로젝트 열람, clone | GitHub의 PR을 여기서는 MR이라 부른다는 것만 안다 | 2026-10-19부터 Free 계정과 로그인 없는 요청에 등급별 요청 한도를 적용한다([공지](https://about.gitlab.com/blog/rate-limit-change-2026/)). 로그인 없는 요청은 IP 단위로 세므로 실습실 전체가 한 한도를 나눠 쓴다 |
| [Codeberg](https://codeberg.org/) | 소스 코드, 이슈, PR, 정적 사이트 | `사용자/저장소` + commit | 공개 저장소 열람, clone | 기업이 아닌 곳이 운영하는 코드 호스팅의 예로 안다 | 베를린의 비영리 단체 Codeberg e.V.가 Forgejo로 운영한다. 공개 저작물에는 자유·오픈소스 라이선스를 기대한다([FAQ](https://docs.codeberg.org/getting-started/faq/)) |

## 모델·데이터

| 커뮤니티 | 무엇이 모이나 | 식별자·고정 수단 | 계정 없이 할 수 있는 것 | 이 과목에서 쓰는 법 | 주의 |
|---|---|---|---|---|---|
| [Hugging Face](https://huggingface.co/) Models·Datasets | 모델 가중치, 데이터셋, 모델·데이터 카드, Discussions·PR | `조직/이름` + commit | 카드와 파일 목록 열람, 게이트 없는 파일 받기 | [2교시 실습](lab.md#2교시-실습--한-모델의-족보-추적표)의 족보 추적, [Hugging Face 특강](../huggingface_hub/README.md), [챗봇 특강 제출](../chatbot_finetune/examples/submission.md) | 게이트 모델은 로그인한 뒤 브라우저에서 조건에 동의해야 파일을 받는다([게이트 문서](https://huggingface.co/docs/hub/models-gated)). 게이트가 없는 재배포본도 라이선스 칸을 따로 읽는다. 라이선스가 `other`면 카드의 라이선스 이름과 LICENSE 파일을 읽는다. 카드의 평가 점수는 작성자가 직접 적은 값일 수 있다. Hub의 PR은 fork 없이 원 저장소의 `refs/pr/N`에 올라간다 |
| [Hugging Face Spaces](https://huggingface.co/spaces) | 웹 데모 앱 | `소유자/이름` + commit | 공개 데모 실행 | 모델을 받기 전에 데모로 먼저 써 본다 | 무료로 만들 수 있는 Space 종류와 GPU 사용량은 바뀐다. 만들기 전에 [Spaces 문서](https://huggingface.co/docs/hub/spaces-overview)와 [요금 페이지](https://huggingface.co/pricing)를 확인한다. 공용 PC에서 `hf auth login`을 했다면 `uv run hf auth logout`으로 나온다 |
| [Kaggle](https://www.kaggle.com/) | 대회, 데이터셋, 노트북, Models | 페이지 주소와 버전 번호 | 공개 데이터셋·노트북·모델 페이지 열람 | [2교시 확장](lab.md#2교시-실습--한-모델의-족보-추적표)에서 같은 계열 모델을 찾아본다 | Models는 Hugging Face와 연동된다. Gemma처럼 제한 라이선스가 붙은 모델은 로그인해야 받는다([Models 문서](https://www.kaggle.com/docs/models)). 노트북 GPU 사용 한도는 바뀌므로 [Notebooks 문서](https://www.kaggle.com/docs/notebooks)에서 확인한다 |
| [ModelScope](https://modelscope.ai/) | 알리바바가 운영하는 모델·데이터셋 허브 | 페이지 주소 | 모델 페이지 열람 | 2교시 확장에서 같은 계열 모델을 찾아본다 | 국제판은 modelscope.ai이고 클라이언트 라이브러리는 [GitHub](https://github.com/modelscope/modelscope)에 있다. 로그인 없이 파일을 받을 수 있는지는 확인하지 못했다 |

## 실행

| 커뮤니티 | 무엇이 모이나 | 식별자·고정 수단 | 계정 없이 할 수 있는 것 | 이 과목에서 쓰는 법 | 주의 |
|---|---|---|---|---|---|
| [Ollama 라이브러리](https://ollama.com/search) | 실행용으로 묶은 모델과 Modelfile | `이름:태그` + digest | 모델 검색, 모델 페이지 열람, `ollama pull` | [4주차](../../weeks/week04_ollama_local_llm/README.md), 2교시 족보 추적, [챗봇 특강 제출](../chatbot_finetune/examples/submission.md) | `qwen3.5:2b`처럼 앞에 사용자 이름이 없는 모델은 공식 라이브러리다. 사용자가 올린 모델은 `사용자/이름:태그`이고 페이지 모양이 같으므로 올린 계정을 확인한다. 무료 계정으로 올린 모델은 공개로만 올라간다. 클라우드 모델은 계정이 필요하고 요금은 [요금 페이지](https://ollama.com/pricing)에서 확인한다. 공용 PC에서 로그인했다면 `ollama signout` |
| [llama.cpp](https://github.com/ggml-org/llama.cpp)(ggml-org) | GGUF 형식, 변환·양자화 도구, 로컬 추론 엔진 | 빌드 태그(`bNNNNN`) + commit | 소스와 릴리스 받기 | [7주차 GGUF 변환](../../weeks/week07_peft_lora/examples/ollama_import.md)에서 변환 스크립트를 commit으로 고정한다 | 빌드 태그가 자주 나오므로 쓴 commit이나 태그를 기록한다. Ollama는 GGUF 변환과 양자화를 llama.cpp 도구에 맡긴다. ggml 팀은 2026-02에 Hugging Face에 합류했고 llama.cpp를 오픈소스로 유지한다고 밝혔다([HF 블로그](https://huggingface.co/blog/ggml-joins-hf)) |
| [LM Studio](https://lmstudio.ai/) | 로컬 모델 실행 데스크톱 앱 | 받은 모델의 저장소 이름과 파일 이름 | 앱 설치, 공개 모델 받기 | 수업에서는 쓰지 않는다. 같은 GGUF를 다른 앱으로도 실행할 수 있다는 것만 안다 | 2025-07-08부터 업무 용도로도 무료다([공지](https://lmstudio.ai/blog/free-for-work)). 앱의 라이선스와 모델의 라이선스는 따로 확인한다 |

## 패키지·이미지

| 커뮤니티 | 무엇이 모이나 | 식별자·고정 수단 | 계정 없이 할 수 있는 것 | 이 과목에서 쓰는 법 | 주의 |
|---|---|---|---|---|---|
| [PyPI](https://pypi.org/) | Python 패키지(wheel·sdist)와 메타데이터 | `이름==버전` + 파일 hash(`uv.lock`) | 검색, 프로젝트 페이지·JSON API 열람, 설치 | [3주차](../../weeks/week03_reproducible_python/README.md) `uv add`, [3교시 실습](lab.md#3교시-실습--패키지-판단-카드와-내-패키지-빌드)의 판단 카드·lock 대조, 과목 패키지 `wleno` | PyPI에 올라 있다는 것과 오픈소스라는 것은 따로 확인한다. 검증 표시가 붙은 링크는 올릴 때 한 번 확인된 것이다([프로젝트 메타데이터 문서](https://docs.pypi.org/project_metadata/)). 다운로드 수가 많으면 널리 쓰인다는 뜻이지만 품질 신호는 아니다([소스 코드 보안 평가](https://docs.pypi.org/using-pypi/package-security/source-code-security/)). 철자가 비슷한 이름(타이포스쿼팅)과 AI가 지어낸 이름을 노린 등록(슬롭스쿼팅)이 있으므로 설치 전에 이름을 확인한다([흔한 공격](https://docs.pypi.org/using-pypi/package-security/common-attacks/)). 연습 패키지는 실제 PyPI에 올리지 않는다 |
| [TestPyPI](https://test.pypi.org/) | 올리기 연습용 패키지 | PyPI와 같음 | 열람, 설치 | 3교시 `uv publish --dry-run`의 대상 주소, 개인 노트북 확장 | PyPI와 계정이 따로인 별도 인스턴스이고 주기적으로 정리된다. 받을 때 PyPI 인덱스와 섞지 않는다([TestPyPI 안내](https://packaging.python.org/en/latest/guides/using-testpypi/)) |
| [conda-forge](https://conda-forge.org/) | conda 패키지 레시피와 빌드 결과 | `이름=버전` + 빌드 문자열 | 패키지 검색, 레시피 열람, 설치 | 읽기만 한다. 이 과목은 uv를 쓴다 | 새 패키지는 staged-recipes 저장소에 PR을 내고 리뷰를 받는다. 병합되면 `<이름>-feedstock` 저장소가 생기고 이후 수정은 그 저장소로 간다([패키지 추가 문서](https://conda-forge.org/docs/maintainer/adding_pkgs/)) |
| [npm](https://www.npmjs.com/) | JavaScript 패키지 | `이름@버전` + `package-lock.json`의 integrity | 검색, 패키지 페이지 열람, 설치 | 읽기만 한다. 실습 PC에 Node가 없다 | 2025-09 Shai-Hulud 웜 사건 뒤 GitHub가 npm 보안 강화 계획을 냈다([계획](https://github.blog/security/supply-chain-security/our-plan-for-a-more-secure-npm-supply-chain/)). provenance는 어디서 빌드했는지를 보여 줄 뿐 안전하다는 보증이 아니다. 올리는 쪽은 [trusted publishers](https://docs.npmjs.com/trusted-publishers)를 쓴다 |
| [Docker Hub](https://hub.docker.com/) | 컨테이너 이미지 | `이름:태그` + `@sha256:` digest | 공개 이미지 검색, pull | 읽기만 한다. 실습 PC에 Docker가 없다 | 태그는 다른 이미지로 옮겨질 수 있으므로 같은 이미지는 digest로 고정한다. 로그인 없는 pull 한도는 IP 단위로 세므로 실습실 전체가 나눠 쓴다([pull 한도](https://docs.docker.com/docker-hub/usage/pulls/)). 공용 PC에서 `docker login`을 했다면 `docker logout` |
| [GHCR](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry)(GitHub Container Registry) | GitHub 저장소와 함께 올리는 컨테이너 이미지 | `ghcr.io/소유자/이미지:태그` + digest | 공개 이미지 pull | 읽기만 한다 | 인증은 classic PAT만 지원한다. 요금과 저장 조건은 [GitHub Packages 요금 문서](https://docs.github.com/en/billing/concepts/product-billing/github-packages)에서 확인한다 |
| [crates.io](https://crates.io/) | Rust 패키지(crate) | 이름과 버전 + `Cargo.lock`의 checksum | 검색, 열람 | 읽기만 한다 | 2026-01 업데이트로 trusted publishing만 허용하는 설정과 Security 탭이 생겼다([개발 소식](https://blog.rust-lang.org/2026/01/21/crates-io-development-update)) |
| [Maven Central](https://central.sonatype.com/) | Java·Kotlin 라이브러리 | `group:artifact:version` | 검색, 받기 | 읽기만 한다. Gradle 설정의 `mavenCentral()`이 가리키는 곳이다 | 예전 게시 경로 OSSRH는 2025-06-30 종료되었다([종료 안내](https://central.sonatype.org/pages/ossrh-eol/)). 요청이 많은 소비자를 제한할 때 NAT로 출구를 함께 쓰는 실습실은 한 소비자로 보일 수 있으니 Gradle 캐시를 지우지 않는다([429 안내](https://central.sonatype.org/faq/429-error/)) |

## 논문·평가

| 커뮤니티 | 무엇이 모이나 | 식별자·고정 수단 | 계정 없이 할 수 있는 것 | 이 과목에서 쓰는 법 | 주의 |
|---|---|---|---|---|---|
| [arXiv](https://arxiv.org/) | 논문 사전 공개본(preprint) | arXiv 번호 + 판 번호(`v1`, `v2`) | 논문 검색·열람 | 2교시 확장에서 모델 카드에 연결된 논문을 찾는다 | 동료심사를 거치지 않은 논문도 올라온다. CS 분야의 리뷰·포지션 논문은 2025-10-31부터 동료심사 증빙을 요구한다([arXiv 블로그](https://blog.arxiv.org/2025/10/31/attention-authors-updated-practice-for-review-articles-and-position-papers-in-arxiv-cs-category/)). 처음 올리는 사람은 추천(endorsement)이 필요할 수 있다([추천 안내](https://info.arxiv.org/help/endorsement.html)) |
| [Hugging Face Papers](https://huggingface.co/papers) | arXiv 논문 페이지, 토론, 연결된 모델·데이터·Space | arXiv 번호(arXiv와 같은 번호) | 열람 | 모델 카드에 연결된 논문을 같은 번호로 연다 | 카드에 arXiv 링크가 있으면 논문 페이지와 자동으로 이어진다([Paper pages 문서](https://huggingface.co/docs/hub/paper-pages)). 업보트는 관심의 표시이지 검증이 아니다 |
| [alphaXiv](https://www.alphaxiv.org/) | arXiv 논문에 붙는 토론 | arXiv 번호 | 열람 | 같은 번호의 논문 토론을 HF Papers와 비교한다 | 글쓰기와 투표에는 계정이 필요하다 |
| [Arena](https://arena.ai/)(옛 이름 LMArena) | 사람이 두 모델의 답을 비교해 투표한 순위 | 모델 이름 + 순위 확인 시점 | 순위표 열람 | 순위표마다 무엇을 재는지 비교할 때 쓴다 | 사람의 선호 순위이고 정확도 순위가 아니다. 2026-01-28 LMArena에서 이름을 바꿨다([공지](https://arena.ai/blog/lmarena-is-now-arena/)). 투표에 계정이 필요한지는 확인하지 못했다 |

Papers with Code는 종료되었다. 옛 자료에서 그 링크를 만나면 같은 논문을 arXiv 번호로 Hugging Face Papers나 arXiv에서 찾는다.

## 대화·국내

| 커뮤니티 | 무엇이 모이나 | 식별자·고정 수단 | 계정 없이 할 수 있는 것 | 이 과목에서 쓰는 법 | 주의 |
|---|---|---|---|---|---|
| Discord·Reddit(예: [Ollama Discord](https://discord.com/invite/ollama), r/LocalLLaMA) | 실사용 경험, 새 소식, 질문 | 글 주소 | Reddit 공개 글 열람. Discord는 계정이 필요하다 | 새 소식을 처음 접하는 곳으로만 쓴다 | 소문과 추측이 빨리 퍼진다. 모델 카드, 릴리스 노트, 공식 블로그 같은 1차 출처로 다시 확인한 뒤 기록한다 |
| [오픈소스 컨트리뷰션 아카데미](https://oss.kr/) | 멘토와 함께 실제 오픈소스 프로젝트에 기여하는 국내 프로그램 | 해당 없음 | 모집 공고 열람 | 이 특강 다음 단계로 실제 기여를 해 보고 싶을 때 지원한다 | 정보통신산업진흥원(NIPA)이 주관한다(기사 기준, [기사](https://www.digitaltoday.co.kr/en/view/81047/nipa-launches-2026-open-source-contribution-academy-joining-global-projects)). 모집 시기와 대상은 oss.kr 공고로 확인한다 |

## 참여할 때 지킬 것

- 이슈를 쓰기 전에 같은 내용이 있는지 검색한다. 이미 있으면 「+1」 댓글 대신 반응(이모지)을 누르고, 새 정보가 있을 때만 댓글을 단다.
- 질문은 Discussions나 프로젝트가 안내한 대화 채널에, 재현되는 버그는 Issue에, 보안 문제는 SECURITY 파일이 안내한 비공개 경로에 쓴다.
- 기여하기 전에 CONTRIBUTING과 행동 강령을 읽는다. AI 도구 사용 규칙을 따로 둔 프로젝트도 있다. CPython 개발 안내서는 제출자가 내용에 책임지고 자기 말로 설명할 수 있어야 한다고 정한다([AI 도구 지침](https://devguide.python.org/getting-started/ai-tools/)).
- PR 하나에는 목적 하나만 담는다. 검토하지 않은 대량 기여는 관리자의 시간을 쓴다. curl은 AI가 만든 허위 보고가 늘자 버그 바운티를 끝냈고([curl 블로그](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/)), GitHub는 관리자가 PR을 열 수 있는 사람을 제한하는 저장소 설정을 더했다([GitHub 블로그](https://github.blog/open-source/maintainers/welcome-to-the-eternal-september-of-open-source-heres-what-we-plan-to-do-for-maintainers/)).
- 실제 프로젝트에 연습 이슈·PR을 열지 않는다. 연습은 내 연습 저장소와 2주차 짝 저장소에서 한다.

## 수업 전날 다시 확인할 것

- 실습 PC의 `ollama list`에 `qwen3.5:2b`가 있다.
- 실습 PC의 `uv --version`이 0.9.17 이상이다. 예제의 `exclude-newer = "7 days"`를 그보다 오래된 uv는 읽지 못하고 lock을 다시 만든다.
- 실습실 네트워크에서 github.com, huggingface.co, pypi.org, ollama.com, choosealicense.com, spdx.org가 열린다.
- 실습 PC의 작업 폴더에 앞 분반이 남긴 `osa-community-student01`이 없다.
- `examples`에서 `uv lock --dry-run --upgrade --exclude-newer "0 days"`를 한 번 돌려 3교시 확장에서 보일 `Update` 줄이 있는지 본다.
- 2교시의 네 저장소(`Qwen/Qwen3.5-2B`, `unsloth/Qwen3.5-2B-GGUF`, `meta-llama/Llama-3.2-1B-Instruct`, `bartowski/Llama-3.2-1B-Instruct-GGUF`)가 그대로 열리고 게이트 설정이 바뀌지 않았다.
- `https://pypi.org/pypi/reqeusts/json`이 여전히 404다.
- 이 지도의 요금·한도 링크가 그대로 열린다.
- 실습 PC에서 리셋 도구의 `Preview-Reset.bat`이 실행된다.
