---
marp: true
theme: default
paginate: true
header: "Open Source AI Applications · Open Source Communities Special"
footer: "Using Open Source Communities: GitHub, Hugging Face, Ollama, PyPI"
---

# Open Source Communities Special
## Using GitHub, Hugging Face, Ollama, and PyPI

**3 × 60-minute blocks**<br>
Each block: 20 min explanation & demo + 30 min hands-on lab + 10 min break (block 3: 5 min shared-PC cleanup)

---

## This Special's Three Blocks

| Block | 20 min explanation & demo | 30 min hands-on lab |
|---|---|---|
| Block 1 | GitHub: community files, issues, contribution etiquette, undoing | Community files and undoing in a practice repo |
| Block 2 | Hugging Face and Ollama: names, pinning, lineage, licenses, rankings | A lineage table for one model |
| Block 3 | PyPI and registries: pages, lock files, supply chain, builds | A package assessment card and building your own package |

This special's question: **where do you find code, models, and packages in open source communities, what do you base your trust on, and how do you take part with good manners?**

---

<!-- _class: lead -->

# Block 1 · 20 min explanation
## GitHub: Taking Part in a Code Community

---

## 0–3 min · Carrying Over: The Week 2 Fork→PR Flow

Today we add four things to the flow you tried with a partner's repo in [Week 2](../../weeks/week02_git_github_license/README.md).

```text
Fork ──▶ Issue ──▶ Branch ──▶ PR ──▶ Review ──▶ Merge
Added: reading community files · good issues · undoing · shared-PC cleanup

Code: GitHub │ Models: Hugging Face │ Running: Ollama │ Packages: PyPI
```

- All four publish work under a name and a version, and people gather there to ask and fix
- Practice only in your own repo and your Week 2 partner's repo. Never open practice issues or PRs on real projects

**Question:** Before contributing to a repository you have never seen, which files do you read before the code?

---

## 3–6 min · A Repository's Community Files

| File | Question it answers |
|---|---|
| README · LICENSE | What is it, and may I use it? |
| CONTRIBUTING · CODE_OF_CONDUCT | How do I contribute, and how do we treat each other? |
| `SECURITY.md` | Where do I report a vulnerability? |
| `.github/ISSUE_TEMPLATE/` · PR template | What goes into an issue or a PR? |

- GitHub finds CONTRIBUTING, CODE_OF_CONDUCT, and SECURITY in the root, `docs/`, or `.github/`
- Checklist page, Community Standards: `https://github.com/<owner>/<repo>/community`
- With no LICENSE, the author keeps all rights; others can only view and fork it: **public ≠ open source**
- `uv run ex01` → `폴더>` (folder): `있음 (경로)`·`없음` (found (path), missing) per item, then `LICENSE 첫 줄:` (first line), `pyproject license:`

---

## 6–9 min · Writing Issues and Questions

```text
1. Search first     If it already exists, leave a reaction instead of a "+1" comment
2. Environment      OS · Python · tool versions
3. Minimal repro    The shortest steps that still fail in a fresh folder
4. Expected/actual  What you expected, and what happened
5. Logs             The full error. Hide home paths · accounts · tokens
```

- Questions and ideas go in Discussions, bugs and tasks in Issues. Discussions exist only where a maintainer turned them on
- Don't report a security problem in a public issue. Follow the private reporting path that `SECURITY.md` gives
- `uv run ex02` → a Markdown list: `- OS:` · `- Python:` · … · `- 작업 폴더:` (working folder). Home paths are hidden as `~`

**Key point:** a good issue lets readers see the same error without your PC.

---

## 9–12 min · Contribution Etiquette and Noise in the AI Era

- Issues labeled `good first issue` gather on the repo's `/contribute` page
- Read CONTRIBUTING (AI-use rules included) first, and claim the issue in a comment before you start
- One purpose per PR. The submitter must be able to explain all of it in their own words (CPython devguide)
- After AI-made false vulnerability reports piled up, curl ended its bug bounty ([2026-01](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/))
- GitHub added settings that limit PRs to collaborators or turn PRs off ([2026-02](https://blog.github.com/open-source/maintainers/welcome-to-the-eternal-september-of-open-source-heres-what-we-plan-to-do-for-maintainers/))

| Signing | What the contributor does |
|---|---|
| DCO | `git commit -s` adds a `Signed-off-by:` line. Name and email stay in the public record |
| CLA | Signs a separate agreement granting the project (company) a copyright license |

**Key point:** making a PR got cheaper; reviewing it did not. Never send practice PRs to real projects.

---

## 12–15 min · Undoing: Before and After a Push

```powershell
git reset --soft HEAD~1     # undo the last commit; its changes stay staged
git restore --staged .env   # undo only the add of .env; the file stays
git revert HEAD             # make a new commit that undoes it (no editor: --no-edit)
git reflog                  # where HEAD has been; undone commits can be found here too
```

| Where the history is | Command | Why |
|---|---|---|
| My PC only (before push) | `reset --soft`, `restore --staged` | No one else has it yet |
| Remote too (after push) | `revert` | Others have it: add, don't erase |

- `reset --hard` erases local changes, `push --force` remote history. Not used here (Week 2 rule)
- A pushed secret stays in history after undoing. Revoke it and get a new one ([Week 3 lab](../../weeks/week03_reproducible_python/lab.md))

**Key point:** don't rewrite shared history; add to it.

---

## 15–17 min · Releases, Pages, SSH, and Shared PCs

```powershell
git tag -a v0.1.0 -m "first release"   # give the current commit a version name
git push origin v0.1.0                 # tags are pushed separately; make a Release from this tag on the web
```

- GitHub Pages is covered in [Web Programming Week 2](../../../web_programming/weeks/week02_github_pages/README.md)
- Default sign-in: HTTPS + Git Credential Manager in the browser. Make SSH keys (`ssh-keygen -t ed25519`) only on your own laptop
- The same ed25519 public key format is also used to connect a device to Ollama (`ollama signin`) and for Hugging Face SSH keys
- Shared PCs: sign in only in an InPrivate window, and when done, run the [reset tool](../../../tools/github-classroom-pc-reset/README.md): preview → run
- The reset tool deletes SSH keys with standard names and keeps the `credential.helper` setting

---

## 17–20 min · Lab Handoff

[Block 1 Lab — Community Check and Undoing in Your Own Repo](lab.md#1교시-실습--내-저장소-커뮤니티-점검과-되돌리기) · [Block 1 files](examples/period1/README.md)

Completion criteria:

1. You made a practice repo outside the textbook folder and recorded the `ex01` check before and after in `notes/community_check.md`
2. You undid the mistaken `.env` commit with `git reset --soft HEAD~1` and the README commit with `git revert HEAD`, and recorded `git reflog`
3. From the `ex02` output, you wrote `notes/issue_draft.md` with repro steps, the expected result, and the actual result

30-minute lab, then a 10-minute break. Block 2 after the break.

---

<!-- _class: lead -->

# Block 2 · 20 min explanation
## Hugging Face and Ollama: Reading Model Communities

---

## 0–3 min · Carrying Over: From Code to Models

A Hugging Face model repo is a Git repository too. Its Community tab takes the place of issues and PRs.

```text
GitHub                    Hugging Face
Issues · Discussions  ↔   Discussions in the Community tab
Fork → Branch → PR    ↔   PRs pushed to refs/pr/N, with no fork
commit hash           ↔   revision (commit)
README · LICENSE      ↔   license · base_model in the model card YAML
```

- Model cards, revisions, and the cache are covered in detail in the [Hugging Face special](../huggingface_hub/README.md)
- No model files are downloaded today: only metadata APIs and the pre-downloaded `qwen3.5:2b`

**Question:** With only the name on record, can you get the same model again months later?

---

## 3–6 min · Names and How to Pin Them

| Community | Name | Pinned by |
|---|---|---|
| Hugging Face | `org/name` | commit hash (revision) |
| Ollama | `name:tag`, `user/name:tag` | digest (ID column of `ollama list`) |
| PyPI (Block 3) | `name==version` | file hash (`uv.lock`) |

- In Ollama, a name with no namespace (`qwen3.5:2b`) is the official library; `user/name` is a model anyone uploaded
- Tags and `main` move. The same name can point to a different file, so check the digest or commit

**Key point:** in any record, write the digest, commit, or hash along with the name.

---

## 6–9 min · Lineage: Original, Redistribution, Ollama

```text
Qwen/Qwen3.5-2B                 original weights (Hugging Face)
 └─ unsloth/Qwen3.5-2B-GGUF     GGUF redistribution. Its card: base_model: Qwen/Qwen3.5-2B
qwen3.5:2b                      a same-family model in Ollama's official library
```

- The card's `base_model` links the lineage, and the model page's model tree shows it
- GGUF repos on HF can also be fetched with `ollama pull hf.co/user/repo`. Not during class
- `uv run ex03` → `모델>` (model): a local model's `digest`, `계열` (family), `양자화` (quantization), `FROM`, `라이선스` (license)
- `uv run ex04` → `저장소>` (repo): `commit`, `라이선스` (license), `게이트` (gate), `원본 모델` (base model), with no token

**Question:** Where do you check that the license shown in all three places is the same?

---

## 9–12 min · Check the License Again for Each Version

| Repository | license | Gate |
|---|---|---|
| `google/gemma-3-1b-it` | `gemma` | manual approval |
| `google/gemma-4-E4B-it` | `apache-2.0` | none |
| `meta-llama/Llama-3.2-1B-Instruct` | `llama3.2` | manual approval |
| `bartowski/Llama-3.2-1B-Instruct-GGUF` | `llama3.2` | none |

- Even within one company, terms differ by version. Values change, so check again with `ex04`
- With `license: other`, the repo's LICENSE text is what counts
- An ungated redistribution still follows the original model's license. A gate is only a download step
- Open weights ≠ open source (OSAID in [Week 1](../../weeks/week01_oss_ai_ecosystem/README.md))

---

## 12–15 min · Reading Popularity and Rankings

| Ranking | Shows | Doesn't show |
|---|---|---|
| Trending | Recent attention | Long-term use, quality |
| Downloads · Likes | Download count, bookmarks | Whether it fits my use |
| Card benchmark scores | The author's own numbers (self-reported) | Same-condition comparison |
| Arena | Preferences from human votes | Accuracy, performance on my data |

- Open LLM Leaderboard archived v1 in 2024-06 and moved to v2; v2 [retired in 2025-03](https://huggingface.co/posts/burtenshaw/596060753193040)
- Papers with Code ended in 2025-07; its address redirects to HF Trending Papers
- arXiv papers are preprints, not yet peer-reviewed. Read paper links on cards the same way

---

## 15–17 min · Other AI Communities and Account Cleanup

| Place | What gathers there |
|---|---|
| Kaggle | Datasets, notebooks, competitions. Its Models link with Hugging Face |
| [ModelScope](https://github.com/modelscope/modelscope) | Alibaba's model and dataset hub |
| arXiv · HF Papers · alphaXiv | Under one arXiv ID: the paper, its discussion, linked models |
| llama.cpp (ggml-org) | The GGUF format, conversion and quantization tools |
| Discord · Reddit | Fast rumors. Confirm them in cards and release notes |

- Addresses, identifiers, and what works without an account: [Community Map](community_map.md)
- If you signed in on a shared PC, run `hf auth logout` and `ollama signout` when you finish

---

## 17–20 min · Lab Handoff

[Block 2 Lab — A Lineage Table for One Model](lab.md#2교시-실습--한-모델의-족보-추적표) · [Block 2 files](examples/period2/README.md)

Completion criteria:

1. With `ex03` and `ex04`, you filled in the lineage of `qwen3.5:2b`, `Qwen/Qwen3.5-2B`, and `unsloth/Qwen3.5-2B-GGUF` in `notes/lineage.md`
2. You wrote one sentence on how the original Llama and its GGUF redistribution differ in gate and license
3. You recorded the top 3 under Trending, Most downloads, and Most likes with the time you checked, and one sentence on why they differ

30-minute lab, then a 10-minute break. Block 3 after the break.

---

<!-- _class: lead -->

# Block 3 · 20 min explanation
## PyPI and Package Registries: Finding Grounds for Trust

---

## 0–3 min · Carrying Over: From Tag·Digest to Version·Hash

The httpx entry in the `uv.lock` of the [Week 3](../../weeks/week03_reproducible_python/README.md) examples (shortened):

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

- On PyPI, the version and file hash do the job of Block 2's digest and commit
- Commit `uv.lock`, and other PCs get the same files with `uv sync --locked`
- `uv run ex06` → `패키지>` (package): `받는 곳` (source), `sdist`, `첫 wheel` (first wheel) of `examples/uv.lock`

**Question:** Which value on the PyPI page do you compare with this hash?

---

## 3–6 min · Reading a PyPI Project Page

| Value on the page | Comes from | Examples |
|---|---|---|
| PyPI data | PyPI accounts and settings | Owner org, maintainers, releases |
| Data verified by PyPI | Author; PyPI checks it once at upload | Repo link via Trusted Publishing |
| Other values | Author, as written | License, classifiers, description |

- Licenses are SPDX expressions (`License-Expression: MIT`). PyPI does not check them
- A yanked release installs only when pinned exactly with `==`
- The same data as JSON: `https://pypi.org/pypi/<name>/json`
- On PyPI ≠ open source: the course package `wleno` is `LicenseRef-Proprietary`
- `uv run ex05` → `패키지>`: a card of `라이선스`·`소유자`·`릴리스 수`·`알려진 취약점` (license, owner, releases, known vulnerabilities)

---

## 6–9 min · Evidence to Trust, and Its Limits

| Evidence | Tells you | Limit |
|---|---|---|
| Owners, org (`ownership`) | Who maintains it | Can't stop a hijacked account |
| Verified repo link | Matches the uploading repo | Checked only once, at upload |
| Provenance (Security tab) | Who uploaded, and how | Not proof that the code is safe |
| Download count | Times downloaded | Suggests wide usage, not quality |
| Known vulnerabilities | Reported ones (`vulnerabilities`) | Not-yet-known ones are missing |

- Release history: check it is still maintained and whether a new version's provenance changed
- No provenance doesn't mean malicious. Each has limits, so don't judge by one alone

---

## 9–12 min · What Supply Chain Attacks Look Like

| Pattern | Example | Habit that blocks it |
|---|---|---|
| Typosquat (look-alike name) | `requests` ↔ `reqeusts` | Copy names from official docs or the PyPI page |
| Slopsquat (claiming AI-invented names) | A name an AI suggested that never existed | Check with the JSON API that it exists, and its owner |
| Account or CI takeover | A malicious version in a real project | Lock pinning, a cooldown for new releases |

- 2026-03: a stolen token put malicious versions of litellm (an LLM-calling library) on PyPI ([PyPI incident report](https://blog.pypi.org/posts/2026-04-02-incident-report-litellm-telnyx-supply-chain-attack/))
- npm's Shai-Hulud worm (2025-09) spread itself to other packages with stolen tokens
- "Safe if I never import it" is a myth: `import` lines in a `.pth` file run at Python startup (litellm 1.82.8), and sdist installs run build code

---

## 12–15 min · Protective Habits with uv

```powershell
uv add ollama                    # updates pyproject.toml and uv.lock together
uv sync --locked                 # stops without installing if the lock doesn't match
uv pip install --dry-run ollama  # shows what it would install, without installing
uv pip install --dry-run --exclude-newer "7 days" ollama   # resolves without just-uploaded releases
uv pip install --dry-run --only-binary :all: ollama        # wheels only; runs no build code
uv audit --help                  # experimental; check the options first
```

- Commit `uv.lock`. For a standing cooldown in a project, set `exclude-newer = "7 days"` under `[tool.uv]`
- In this course, a registry page's `pip install name` becomes `uv add name` (no global pip)

---

## 15–17 min · Other Registries and the Publishing Side

| Registry | Name | Pinned by |
|---|---|---|
| npm | `name@version` | `package-lock.json` |
| conda-forge | `conda-forge::name` | `name=version=build` |
| Docker Hub · GHCR | `image:tag` | `image@sha256:…` (digest) |
| crates.io | `name = "version"` in `Cargo.toml` | `Cargo.lock` |
| Maven Central | `group:artifact:version` | exact version, `gradle.lockfile` |

- Student PCs have no Node or Docker, so we only read these. Full table: [Community Map](community_map.md)
- Publishing side: `uv build` → `uv publish --dry-run` → (optional, own laptop) TestPyPI
- Real releases use Trusted Publishing: CI gets a short-lived token per upload. Read the textbook repo's `.github/workflows/publish-wleno.yml` (`id-token: write`)

---

## 17–20 min · Lab Handoff

[Block 3 Lab — A Package Assessment Card and Building Your Own Package](lab.md#3교시-실습--패키지-판단-카드와-내-패키지-빌드) · [Block 3 files](examples/period3/README.md)

Completion criteria:

1. With `ex05`, you made cards for `ollama`, `huggingface-hub`, and `wleno` and wrote them in `notes/package_card.md` with the message for a misspelled name
2. You compared the `huggingface-hub` hash from `ex06` with the SHA-256 under Release files (Details) on the PyPI page
3. In the wheel built by `uv build`, you found `licenses/LICENSE` and `METADATA`, and ran up to `uv publish --dry-run`

30-minute lab, then 5 minutes of shared-PC cleanup to finish.

---

## This Special's Summary

```text
GitHub      community files → good issues → small PRs → reset before push · revert after
HF·Ollama   org/name + commit · name:tag + digest → base_model lineage → license per version
PyPI        page · JSON API → owners · verified link · provenance → uv.lock hash → uv build
Shared PC   reset tool (preview → run) · hf auth logout · ollama signout · close InPrivate
```

There are four places to look, but the grounds for trust are the same. Look past the name to the **commit, digest, hash, and original license text**.
