---
marp: true
theme: default
paginate: true
header: "오픈소스 AI 응용 · 오픈소스 커뮤니티 특강"
footer: "오픈소스 커뮤니티 활용: GitHub·Hugging Face·Ollama·PyPI"
---

# 오픈소스 커뮤니티 특강
## GitHub·Hugging Face·Ollama·PyPI 활용

**60분 블록 × 3**<br>
매 블록 설명·시연 20분 + 직접 해결 실습 30분 + 휴식 10분(3교시는 공용 PC 정리 5분)

---

## 이 특강 세 블록

| 교시 | 설명·시연 20분 | 직접 해결 실습 30분 |
|---|---|---|
| 1교시 | GitHub: 커뮤니티 파일·이슈·기여 예절·되돌리기 | 연습 저장소의 커뮤니티 파일과 되돌리기 |
| 2교시 | Hugging Face·Ollama: 이름·고정·족보·라이선스·순위 | 한 모델의 족보 추적표 |
| 3교시 | PyPI와 레지스트리: 페이지·lock·공급망·빌드 | 패키지 판단 카드와 내 패키지 빌드 |

이 특강 질문: **오픈소스 커뮤니티에서 코드·모델·패키지를 어디서 찾고, 무엇을 근거로 믿고, 어떻게 예의 있게 참여하는가?**

---

<!-- _class: lead -->

# 1교시 · 설명 20분
## GitHub: 코드 커뮤니티에 참여하기

---

## 0–3분 · 이어받는 것: 2주차 Fork→PR 흐름

[2주차](../../weeks/week02_git_github_license/README.md)에서 짝 저장소로 해 본 흐름에 오늘 네 가지를 더한다.

```text
Fork ──▶ Issue ──▶ Branch ──▶ PR ──▶ Review ──▶ Merge
더하는 것: 커뮤니티 파일 읽기 · 좋은 이슈 · 되돌리기 · 공용 PC 정리

코드 GitHub │ 모델 Hugging Face │ 실행 Ollama │ 패키지 PyPI
```

- 네 곳 모두 이름과 버전을 붙여 공개하고, 사람이 모여 묻고 고친다
- 연습은 내 저장소와 2주차 짝 저장소에서만 한다. 실제 프로젝트에는 연습 이슈·PR을 열지 않는다

**질문:** 처음 보는 저장소에 기여하기 전에 코드보다 먼저 읽을 파일은 무엇인가?

---

## 3–6분 · 저장소의 커뮤니티 파일

| 파일 | 답하는 질문 |
|---|---|
| README · LICENSE | 무엇이고, 내가 써도 되는가 |
| CONTRIBUTING · CODE_OF_CONDUCT | 어떻게 기여하고, 서로 어떻게 대하는가 |
| `SECURITY.md` | 취약점은 어디로 알리는가 |
| `.github/ISSUE_TEMPLATE/` · PR 템플릿 | 이슈·PR에 무엇을 적는가 |

- CONTRIBUTING·CODE_OF_CONDUCT·SECURITY는 루트·`docs/`·`.github/` 어디에 두어도 GitHub가 찾는다
- 점검 화면 Community Standards: `https://github.com/<owner>/<repo>/community`
- LICENSE가 없으면 저작자가 모든 권리를 가진다. 다른 사람은 보고 fork만 할 수 있다: **공개 ≠ 오픈소스**
- `uv run ex01` → `폴더>`: 항목마다 `있음 (경로)`·`없음`, 이어서 `LICENSE 첫 줄:`·`pyproject license:`

---

## 6–9분 · 이슈와 질문 쓰기

```text
1. 중복 검색     같은 이슈가 있으면 「+1」 댓글 대신 반응만 남긴다
2. 환경 정보     OS · Python · 도구 버전
3. 최소 재현     새 폴더에서도 다시 일어나는 가장 짧은 절차
4. 기대와 실제   무엇을 기대했고 무엇이 일어났나
5. 로그          오류 전문. 홈 경로 · 계정 · 토큰은 가린다
```

- 질문·아이디어는 Discussions, 버그·작업은 Issues. Discussions는 관리자가 켠 저장소에만 있다
- 보안 문제는 공개 이슈로 쓰지 않는다. `SECURITY.md`가 안내하는 비공개 보고 경로를 따른다
- `uv run ex02` → `- OS:`·`- Python:`·…·`- 작업 폴더:` 마크다운 목록. 홈 경로는 `~`로 가린다

**핵심:** 읽는 사람이 내 PC 없이 같은 오류를 볼 수 있어야 좋은 이슈다.

---

## 9–12분 · 기여 예절과 AI 시대의 소음

- `good first issue` 라벨이 붙은 이슈는 저장소의 `/contribute` 페이지에 모인다
- CONTRIBUTING(AI 사용 규칙 포함)을 먼저 읽고, 작업 전에 이슈 댓글로 맡겠다고 알린다
- PR 하나에 목적 하나. 제출자는 내용 전체를 자기 말로 설명할 수 있어야 한다(CPython 기여 안내)
- AI로 만든 허위 취약점 보고가 늘자 curl은 버그 바운티를 끝냈다([2026-01](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/))
- GitHub는 PR을 협업자로 제한하거나 끄는 저장소 설정을 냈다([2026-02](https://blog.github.com/open-source/maintainers/welcome-to-the-eternal-september-of-open-source-heres-what-we-plan-to-do-for-maintainers/))

| 서명 | 기여자가 하는 일 |
|---|---|
| DCO | `git commit -s`로 `Signed-off-by:` 줄을 붙인다. 이름·이메일이 공개 기록에 남는다 |
| CLA | 프로젝트(회사)에 저작권 라이선스를 주는 별도 계약에 서명한다 |

**핵심:** 만드는 비용은 줄었어도 리뷰하는 비용은 그대로다. 연습 PR은 실제 프로젝트에 보내지 않는다.

---

## 12–15분 · 되돌리기: push 전과 push 뒤

```powershell
git reset --soft HEAD~1     # 마지막 커밋을 취소한다. 변경은 stage에 남는다
git restore --staged .env   # .env의 add만 취소한다. 파일은 그대로 있다
git revert HEAD             # 되돌리는 새 커밋을 만든다(편집기 없이: --no-edit)
git reflog                  # HEAD가 지나온 자리. 취소한 커밋도 여기서 찾는다
```

| 기록이 있는 곳 | 쓰는 명령 | 까닭 |
|---|---|---|
| 내 PC에만(push 전) | `reset --soft`, `restore --staged` | 아무도 받지 않은 기록이다 |
| 원격에도(push 뒤) | `revert` | 남이 받은 기록은 지우지 않고 덧붙인다 |

- `reset --hard`는 작업 중인 변경을, `push --force`는 원격 기록을 지운다. 이 특강에서도 쓰지 않는다(2주차 규칙)
- 이미 push한 비밀값은 되돌려도 기록에 남는다. 그 토큰은 폐기하고 새로 발급한다([3주차 실습](../../weeks/week03_reproducible_python/lab.md))

**핵심:** 공유된 기록은 고치지 않고 덧붙인다.

---

## 15–17분 · 릴리스·Pages·SSH와 공용 PC

```powershell
git tag -a v0.1.0 -m "first release"   # 지금 커밋에 버전 이름을 붙인다
git push origin v0.1.0                 # 태그는 따로 올린다. Release는 웹에서 이 태그로 만든다
```

- GitHub Pages는 [웹프로그래밍 2주차](../../../web_programming/weeks/week02_github_pages/README.md)에서 다룬다
- 인증 기본은 HTTPS + Git Credential Manager 브라우저 로그인. SSH 키(`ssh-keygen -t ed25519`)는 개인 노트북에서만 만든다
- 같은 ed25519 공개키 형식이 Ollama 기기 연결(`ollama signin`)과 Hugging Face SSH 키에도 쓰인다
- 공용 PC: 로그인은 InPrivate 창에서 하고, 끝나면 [리셋 도구](../../../tools/github-classroom-pc-reset/README.md)를 미리보기 → 실행
- 리셋 도구는 표준 이름의 SSH 키를 지우고 `credential.helper` 설정은 남긴다

---

## 17–20분 · 실습 인계

[1교시 실습 — 내 저장소 커뮤니티 점검과 되돌리기](lab.md#1교시-실습--내-저장소-커뮤니티-점검과-되돌리기) · [1교시 코드](examples/period1/README.md)

완료 조건:

1. 교재 폴더 밖에 연습 저장소를 만들고 `ex01` 점검 전후를 `notes/community_check.md`에 적었다
2. `.env` 실수 커밋을 `git reset --soft HEAD~1`로, README 커밋을 `git revert HEAD`로 되돌리고 `git reflog`를 기록했다
3. `ex02` 출력으로 재현 절차·기대·실제가 든 `notes/issue_draft.md`를 썼다

실습 30분 뒤 휴식 10분. 휴식 후 2교시.

---

<!-- _class: lead -->

# 2교시 · 설명 20분
## Hugging Face·Ollama: 모델 커뮤니티 읽기

---

## 0–3분 · 이어받는 것: 코드에서 모델로

Hugging Face 모델 저장소도 Git 저장소다. 이슈·PR 자리는 저장소의 Community 탭이 맡는다.

```text
GitHub                    Hugging Face
Issues · Discussions  ↔   Community 탭의 Discussion
Fork → Branch → PR    ↔   fork 없이 refs/pr/N 에 올리는 PR
commit hash           ↔   revision(commit)
README · LICENSE      ↔   모델 카드 YAML의 license · base_model
```

- 모델 카드·revision·캐시는 [Hugging Face 특강](../huggingface_hub/README.md)에서 자세히 다룬다
- 오늘은 모델 파일을 받지 않는다. 메타데이터 API와 미리 받아 둔 `qwen3.5:2b`만 쓴다

**질문:** 이름만 적은 기록으로 몇 달 뒤에도 같은 모델을 받을 수 있는가?

---

## 3–6분 · 이름과 고정 수단

| 커뮤니티 | 이름 | 고정 수단 |
|---|---|---|
| Hugging Face | `조직/이름` | commit hash(revision) |
| Ollama | `이름:태그`, `사용자/이름:태그` | digest(`ollama list`의 ID 열) |
| PyPI(3교시) | `이름==버전` | 파일 hash(`uv.lock`) |

- Ollama에서 네임스페이스가 없는 이름(`qwen3.5:2b`)은 공식 library, `사용자/이름`은 누구나 올린 모델이다
- 태그와 `main`은 움직인다. 같은 이름이 다른 파일을 가리킬 수 있으니 digest·commit으로 확인한다

**핵심:** 기록할 때는 이름과 함께 digest·commit·hash를 적는다.

---

## 6–9분 · 족보: 원본·재배포본·Ollama

```text
Qwen/Qwen3.5-2B                 원본 가중치(Hugging Face)
 └─ unsloth/Qwen3.5-2B-GGUF     GGUF 재배포본. 카드에 base_model: Qwen/Qwen3.5-2B
qwen3.5:2b                      Ollama 공식 library의 같은 계열 모델
```

- 카드의 `base_model`이 족보를 잇고, 모델 페이지의 model tree가 이를 보여 준다
- HF의 GGUF는 `ollama pull hf.co/사용자/저장소`로도 받는다. 수업 중에는 받지 않는다
- `uv run ex03` → `모델>`: 로컬 모델의 `digest`·`계열`·`양자화`·`FROM`·`라이선스`
- `uv run ex04` → `저장소>`: 토큰 없이 `commit`·`라이선스`·`게이트`·`원본 모델`

**질문:** 세 곳의 라이선스 표시가 모두 같은지 어디서 확인하는가?

---

## 9–12분 · 라이선스는 버전마다 다시 본다

| 저장소 | license | 게이트 |
|---|---|---|
| `google/gemma-3-1b-it` | `gemma` | 수동 승인 |
| `google/gemma-4-E4B-it` | `apache-2.0` | 없음 |
| `meta-llama/Llama-3.2-1B-Instruct` | `llama3.2` | 수동 승인 |
| `bartowski/Llama-3.2-1B-Instruct-GGUF` | `llama3.2` | 없음 |

- 같은 회사라도 버전마다 조건이 다르다. 값은 바뀔 수 있으니 `ex04`로 다시 확인한다
- `license: other`면 저장소의 LICENSE 원문이 기준이다
- 게이트 없는 재배포본도 원 모델의 라이선스를 따른다. 게이트는 받는 절차일 뿐이다
- 오픈 웨이트 ≠ 오픈소스([1주차](../../weeks/week01_oss_ai_ecosystem/README.md)의 OSAID)

---

## 12–15분 · 인기와 순위 읽기

| 순위 | 보여 주는 것 | 보여 주지 않는 것 |
|---|---|---|
| Trending | 요즘 몰린 관심 | 오래 쓰인 정도, 품질 |
| Downloads · Likes | 받아 간 횟수, 북마크 | 내 용도에 맞는지 |
| 카드의 벤치마크 점수 | 작성자가 적은 값(자기 신고) | 같은 조건에서 잰 비교 |
| Arena | 사람 투표로 모은 선호 | 정확도, 내 데이터에서의 성능 |

- Open LLM Leaderboard는 v1을 2024-06에 보관하고 v2로 바꿨으며, v2도 [2025-03에 은퇴했다](https://huggingface.co/posts/burtenshaw/596060753193040)
- Papers with Code는 2025-07에 끝났고, 주소는 HF Trending Papers로 넘어간다
- arXiv는 동료심사 전 논문(프리프린트)이다. 카드에 걸린 논문 링크도 같은 눈으로 읽는다

---

## 15–17분 · 그 밖의 AI 커뮤니티와 계정 정리

| 곳 | 무엇이 모이나 |
|---|---|
| Kaggle | 데이터셋·노트북·대회. Models는 Hugging Face와 연동된다 |
| [ModelScope](https://github.com/modelscope/modelscope) | 알리바바의 모델·데이터 허브 |
| arXiv · HF Papers · alphaXiv | 같은 arXiv ID의 논문과 토론, 연결된 모델 |
| llama.cpp(ggml-org) | GGUF 형식과 변환·양자화 도구 |
| Discord · Reddit | 빠른 소문. 카드·릴리스 노트로 다시 확인한다 |

- 주소·식별자·계정 없이 할 수 있는 일을 묶은 표: [커뮤니티 지도](community_map.md)
- 공용 PC에서 로그인했다면 끝날 때 `hf auth logout`, `ollama signout`

---

## 17–20분 · 실습 인계

[2교시 실습 — 한 모델의 족보 추적표](lab.md#2교시-실습--한-모델의-족보-추적표) · [2교시 코드](examples/period2/README.md)

완료 조건:

1. `ex03`·`ex04`로 `qwen3.5:2b`·`Qwen/Qwen3.5-2B`·`unsloth/Qwen3.5-2B-GGUF`의 족보를 `notes/lineage.md`에 채웠다
2. Llama 원본과 GGUF 재배포본의 게이트·라이선스 차이를 한 문장으로 적었다
3. Trending·Most downloads·Most likes 위 3개씩을 확인 시점과 함께 적고 왜 다른지 한 문장으로 썼다

실습 30분 뒤 휴식 10분. 휴식 후 3교시.

---

<!-- _class: lead -->

# 3교시 · 설명 20분
## PyPI와 패키지 레지스트리: 믿을 근거 찾기

---

## 0–3분 · 이어받는 것: 태그·digest에서 version·hash로

[3주차](../../weeks/week03_reproducible_python/README.md) 예제 `uv.lock`의 httpx 항목(줄여 적음):

```text
[[package]]
name = "httpx"
version = "0.28.1"
source = { registry = "https://pypi.org/simple" }
wheels = [
    { url = "…/httpx-0.28.1-py3-none-any.whl", hash = "sha256:d909fccc…",
      size = 73517, upload-time = "2024-12-06T15:37:21.509Z" },
]
```

- 2교시의 digest·commit 자리를 PyPI에서는 버전과 파일 hash가 맡는다
- `uv.lock`을 커밋하면 다른 PC도 `uv sync --locked`로 같은 파일을 받는다
- `uv run ex06` → `패키지>`: 이 특강 `examples/uv.lock`에서 `받는 곳`·`sdist`·`첫 wheel`을 읽는다

**질문:** PyPI 페이지의 어떤 값을 이 hash와 대조하는가?

---

## 3–6분 · PyPI 프로젝트 페이지 읽기

| 페이지의 값 | 어디서 오나 | 예 |
|---|---|---|
| PyPI data | PyPI 계정·설정 | 소유 조직, 관리자 목록, 릴리스 기록 |
| Data verified by PyPI | 작성자가 적고, 올릴 때 한 번 PyPI가 확인 | 신뢰 게시로 올린 저장소 링크 |
| 그 밖의 값 | 작성자가 적은 그대로 | 라이선스, 분류자, 설명 |

- 라이선스는 SPDX 식(`License-Expression: MIT`)으로 적는다. PyPI는 맞는지 검사하지 않는다
- yanked 릴리스는 `==`로 정확히 고정했을 때만 설치된다
- 같은 정보를 JSON으로 본다: `https://pypi.org/pypi/<이름>/json`
- PyPI에 있다 ≠ 오픈소스: 과목 패키지 `wleno`의 라이선스는 `LicenseRef-Proprietary`
- `uv run ex05` → `패키지>`: `라이선스`·`소유자`·`릴리스 수`·`알려진 취약점` 카드

---

## 6–9분 · 믿을 근거와 그 한계

| 근거 | 알려 주는 것 | 한계 |
|---|---|---|
| 소유자·조직(`ownership`) | 누가 관리하나 | 계정을 빼앗기면 막지 못한다 |
| 검증된 저장소 링크 | 링크가 실제로 올린 저장소와 같다 | 올릴 때 한 번만 확인한다 |
| provenance(Security 탭) | 누가 어떤 경로로 올렸나 | 코드가 안전하다는 뜻은 아니다 |
| 다운로드 수 | 받아 간 횟수 | 널리 쓰인다는 뜻일 뿐 품질 신호는 아니다 |
| 알려진 취약점(`vulnerabilities`) | 신고된 취약점 | 아직 알려지지 않은 것은 모른다 |

- 릴리스 기록: 최근에도 관리되는지, 새 버전의 provenance가 이전과 달라졌는지 본다
- provenance가 없다고 악성은 아니다. 근거마다 한계가 있으니 하나로 판단하지 않는다

---

## 9–12분 · 공급망 공격의 모양

| 모양 | 예 | 막는 습관 |
|---|---|---|
| typosquat(이름 흉내) | `requests` ↔ `reqeusts` | 이름은 공식 문서·PyPI 페이지에서 복사한다 |
| slopsquat(AI가 지어낸 이름 선점) | AI가 추천한, 원래 없던 이름 | JSON API로 있는지·소유자를 확인한다 |
| 계정·CI 탈취 | 정상 프로젝트에 끼어든 악성 버전 | lock 고정, 새 릴리스 유예 |

- 2026-03 PyPI의 litellm(LLM 호출 라이브러리)에 탈취된 토큰으로 악성 버전이 올라왔다([PyPI 사고 보고](https://blog.pypi.org/posts/2026-04-02-incident-report-litellm-telnyx-supply-chain-attack/))
- npm의 Shai-Hulud 웜(2025-09)은 훔친 토큰으로 다른 패키지에 스스로 퍼졌다
- 「import만 안 하면 안전하다」는 오해다. `.pth` 파일의 `import` 줄은 파이썬이 시작할 때 실행되고(litellm 1.82.8), sdist 설치는 빌드 코드를 실행한다

---

## 12–15분 · uv로 지키는 습관

```powershell
uv add ollama                    # pyproject.toml과 uv.lock을 함께 고친다
uv sync --locked                 # lock과 어긋나면 설치하지 않고 멈춘다
uv pip install --dry-run ollama  # 설치하지 않고 받을 목록만 본다
uv pip install --dry-run --exclude-newer "7 days" ollama   # 막 올라온 릴리스는 빼고 고른다
uv pip install --dry-run --only-binary :all: ollama        # wheel만. 빌드 코드를 실행하지 않는다
uv audit --help                  # 실험 기능. 옵션부터 확인한다
```

- `uv.lock`은 커밋한다. 프로젝트에 늘 유예를 두려면 `[tool.uv]`에 `exclude-newer = "7 days"`
- 레지스트리 페이지의 `pip install 이름`은 이 과목에서 `uv add 이름`으로 옮겨 쓴다(전역 pip 금지)

---

## 15–17분 · 다른 레지스트리와 올리는 쪽

| 레지스트리 | 이름 | 고정 수단 |
|---|---|---|
| npm | `이름@버전` | `package-lock.json` |
| conda-forge | `conda-forge::이름` | `이름=버전=빌드` |
| Docker Hub · GHCR | `이미지:태그` | `이미지@sha256:…`(digest) |
| crates.io | `Cargo.toml`의 `이름 = "버전"` | `Cargo.lock` |
| Maven Central | `group:artifact:version` | 정확한 version, `gradle.lockfile` |

- 학생 PC에는 Node·Docker가 없으니 읽기만 한다. 자세한 표: [커뮤니티 지도](community_map.md)
- 올리는 쪽: `uv build` → `uv publish --dry-run` → (개인 노트북 선택) TestPyPI
- 실제 배포는 Trusted Publishing: CI가 올릴 때마다 짧은 토큰을 받는다. 교재 저장소의 `.github/workflows/publish-wleno.yml`(`id-token: write`)을 읽는다

---

## 17–20분 · 실습 인계

[3교시 실습 — 패키지 판단 카드와 내 패키지 빌드](lab.md#3교시-실습--패키지-판단-카드와-내-패키지-빌드) · [3교시 코드](examples/period3/README.md)

완료 조건:

1. `ex05`로 `ollama`·`huggingface-hub`·`wleno` 카드를 만들고 오타 이름의 메시지와 함께 `notes/package_card.md`에 적었다
2. `ex06`의 `huggingface-hub` hash를 PyPI 페이지 Release files(Details)의 SHA-256과 대조했다
3. `uv build`로 만든 wheel에서 `licenses/LICENSE`와 `METADATA`를 찾고 `uv publish --dry-run`까지 실행했다

실습 30분 뒤 공용 PC 정리 5분으로 마친다.

---

## 이 특강 정리

```text
GitHub      커뮤니티 파일 → 좋은 이슈 → 작은 PR → push 전 reset · push 뒤 revert
HF·Ollama   조직/이름 + commit · 이름:태그 + digest → base_model 족보 → 버전마다 라이선스
PyPI        페이지·JSON API → 소유자·검증 링크·provenance → uv.lock hash → uv build
공용 PC     리셋 도구(미리보기 → 실행) · hf auth logout · ollama signout · InPrivate 닫기
```

찾는 곳은 넷이지만 믿는 근거는 같다. 이름보다 **commit·digest·hash와 원문 라이선스**를 본다.
