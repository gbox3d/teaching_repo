# 오픈소스 커뮤니티 특강 3교시 — 패키지 판단 카드와 lock 항목

실습 순서와 시간은 실습지의 [3교시 실습 — 패키지 판단 카드와 내 패키지 빌드](../../lab.md#3교시-실습--패키지-판단-카드와-내-패키지-빌드)에 있다. 실행 위치는 복사한 `examples` 루트이고, 이 `period3` 폴더는 설명을 읽는 곳이다.

읽을 코드: [ex05_pypi_card](../src/ex05_pypi_card/__init__.py) · [ex06_lock_entry](../src/ex06_lock_entry/__init__.py)

기록 양식: [패키지 판단 카드](../package_card_template.md)를 연습 저장소의 `notes/package_card.md`로 복사해 채운다.

## 1. ex05 — PyPI JSON API로 판단 카드 만들기

```powershell
uv run ex05
```

`패키지>`에 PyPI 프로젝트 이름을 넣는다. 예제는 `INDEX_URL`의 주소(`https://pypi.org/pypi/<이름>/json`)로 요청을 한 번 보내고, 패키지를 설치하지 않는다. `USER_AGENT`는 요청 머리글에 수업 예제가 보낸 요청이라고 밝힌다.

```text
PyPI 패키지 이름을 입력하세요. 예: ollama  종료: /bye
패키지> ollama
```

| 출력 줄 | 뜻 |
|---|---|
| `이름:` | PyPI에 등록된 프로젝트 이름 |
| `최신 버전:` | PyPI가 최신으로 보이는 버전 |
| `올린 시각:` | 그 버전의 파일 중 가장 먼저 올린 파일의 시각(UTC) |
| `라이선스:` | `license_expression`(SPDX 식) → `license` 글의 첫 줄 → `License ::` 분류자 순으로 처음 있는 값 |
| `Python 요구:` | `requires_python`. 이 패키지가 지원한다고 밝힌 Python 버전 범위 |
| `저장소 링크:` | `project_urls`에서 이름이 Source, Source Code, Repository, Code인 링크. 없으면 github.com이나 gitlab.com 주소 |
| `소유자:` | `ownership`의 조직 이름과 Owner·Maintainer 수. 조직이 없으면 `조직 없음`으로 나온다. 사람 이름은 보이지 않는다 |
| `릴리스 수:` | `releases`에 든 버전 수 |
| `알려진 취약점:` | `vulnerabilities`에 든 취약점 수와 ID |

응답에 값이 비어 있으면 `표시 없음`이 나온다. 최신 버전에 올린 파일이 없으면 `올린 시각: 파일 없음`, `ownership` 키가 없으면 `소유자: ownership 정보가 없습니다`가 나온다.

### JSON만으로 알 수 없는 것

- `저장소 링크`는 올린 사람이 적은 값이다. JSON 응답에는 PyPI가 그 링크를 검증했는지 알려 주는 값이 없다. 검증 여부는 PyPI 프로젝트 페이지에서 확인한다. 페이지는 PyPI가 검증한 정보와 그렇지 않은 정보를 나눠 보인다.
- `releases`는 PyPI 문서가 deprecated로 표시한 키다. 이 키가 없어지면 `릴리스 수: 확인 불가`가 나온다. 그때는 프로젝트 페이지의 릴리스 기록에서 센다.
- `알려진 취약점: 0건`은 알려진 취약점이 없다는 뜻이지 안전하다는 뜻이 아니다.
- PyPI에 있다는 것과 오픈소스라는 것은 다르다. 판단은 `라이선스` 줄과 라이선스 원문으로 한다.

| 메시지 | 뜻과 할 일 |
|---|---|
| `PyPI에 없는 이름입니다. …` | PyPI가 404로 답했다. 철자를 확인한다. AI가 추천한 이름도 설치하기 전에 이 방법으로 있는지부터 확인한다 |
| `PyPI가 오류로 응답했습니다(HTTP …). …` | 404가 아닌 오류 응답이다. 잠시 뒤 다시 입력한다 |
| `PyPI에 연결하지 못했습니다. …` | 망 연결에 실패했거나 `TIMEOUT`초 안에 답이 없었다. 인터넷 연결을 확인한다 |

## 2. ex06 — uv.lock 항목 읽기

```powershell
uv run ex06
```

시작할 때 `LOCK_FILE`(기본값: 이 `examples`의 `uv.lock`)을 읽고 든 패키지 수를 알려 준다. `패키지>`에 이름을 넣으면 그 항목을 보인다. 이름은 PEP 503 규칙으로 맞춰 찾으므로 대소문자와 `-`·`_`·`.`의 차이는 무시한다.

```text
패키지> huggingface-hub
```

| 출력 줄 | 뜻 |
|---|---|
| `이름:` | lock에 적힌 이름 |
| `버전:` | lock이 고정한 버전 |
| `받는 곳:` | lock의 `source`. `registry <주소>`는 그 인덱스에서 받는다는 뜻이고, `editable .`은 이 예제 프로젝트 자신이다 |
| `sdist:` | 소스 배포 파일 이름. 없으면 `없음` |
| `wheel 수:` | lock에 적힌 wheel 파일 수 |
| `첫 wheel:` | wheel 중 첫 파일 이름. 없으면 `없음` |
| 들여 쓴 `hash:` | 바로 위 파일의 sha256 앞 `HASH_CHARS`자리 |
| 들여 쓴 `올린 시각:` | 레지스트리가 기록한 바로 위 파일의 업로드 시각 |

lock에 값이 없으면 `기록 없음`이 나온다.

PyPI와 대조할 때는 lock과 같은 버전의 페이지(`https://pypi.org/project/<이름>/<버전>/`)를 연다. Release files 탭에서 같은 파일 이름을 찾아 Details를 열고 SHA-256의 앞부분을 비교한다. 최신 버전 페이지를 열면 lock의 버전과 다를 수 있다.

| 메시지 | 뜻과 할 일 |
|---|---|
| `uv.lock에 없는 이름입니다. lock에 든 이름: …` | 이 lock에 없는 패키지다. 이름 순으로 앞 `SHOW_NAMES`개와 남은 수를 보인다 |
| `uv.lock 파일이 없습니다: …` | `LOCK_FILE` 위치에 파일이 없다. `examples` 폴더를 통째로 복사했는지 확인한다 |

## 3. 내 패키지 빌드

4번 문제(내 패키지 빌드)와 5번 문제(`authors` 확인)는 예제 없이 연습 저장소에서 실습지의 명령으로 한다. 빌드 결과는 패키지 판단 카드의 4·5절에 적는다.
