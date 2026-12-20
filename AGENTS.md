# AGENTS.md

## Project

Jekyll 4.3 bilingual (Vietnamese/English) course site: **Mật mã học tự học / Cryptography Self-Learning**, 9 parts, 16 chapters (00–15). Default language `vi`.
Textbook-style layout ported from the Discrete Mathematics course: chapter/lesson headers, automatic section
numbering, definition/theorem/lemma/proof blocks, collapsible chapter menu ordered by `order`, "Minh hoạ"
interactives in iframes, vertical Manim reels. Deployed to Cloudflare Pages (Login with Mezon) by GitHub Actions.

The course plan is in `PLAN.md` and the writing conventions are in `.cursor/rules/cryptography-lessons.mdc`. Read both before writing lessons.

## Commands

```bash
bundle install
bundle exec jekyll build -d /tmp/<repo>-site     # build check
bundle exec jekyll serve --port 4002             # preview; never use ports 4000/4001
```

After changing `_config.yml`, restart Jekyll.

## Layout

```
_config.yml                    title, url, UI strings t.vi / t.en (`_config.cloudflare.yml` = Cloudflare Pages build)
_data/course_parts.yml         optional: group chapters into parts in the sidebar
_includes/head.html            CSS, MathJax (config in public/js/mathjax-config.js)
_includes/sidebar.html         chapter menu; sidebar-chapters.html / sidebar-chapter.html render the chapter rows + lessons
_plugins/site_indexes.rb       chapter/lesson indexes computed once per build (site.data.*), plus .jekyll-cache/source_map.json for incremental LaTeX checks
labs/                          Python labs (pytest, SymPy), run by CI
_includes/reel.html            {% include reel.html src="x.mp4" caption="..." %}
_includes/interactive-frame.html  {% include interactive-frame.html path="interactives/chapterCC/x.html" title="..." %}
_layouts/page.html             chapter landing page: header, summary, body, generated lesson list
_layouts/post.html             lesson: "Chương N" header, N.L title, section numbering, prev/next, back link
contents/{vi,en}/chapterCC/    index.html + _posts/YYYY-MM-DD-CC_LL_Name.md
interactives/chapterCC/        self-contained HTML interactives (Minh hoạ)
public/videos/reels/           compressed reel mp4 files (committed)
manim/reels/                   reel sources, common.py, fx_glow.py, vo/ voice-over pipeline (excluded from the site)
```

## Lessons

Front matter:

```yaml
---
layout: post
title: "Tên bài"
chapter: 'CC'          # two digits
order: LL              # order inside the chapter: menu, chapter TOC, prev/next
lang: vi               # or en
categories:
- chapterCC
excerpt: "One sentence for the chapter TOC."
---
```

- The vi and en versions of a lesson share `chapter` and `order`; the language switch matches on them.
- Chapter pages: `contents/{lang}/chapterCC/index.html` with `layout: page`, `lang`, `title`, `chapter: "CC"`, optional `summary`.
- Structure of a lesson: objectives, short motivation, key ideas, definitions/theorems/proofs, worked examples with
  checked numbers, Minh hoạ, short video (if any), exercises with answers in `<details>`, summary.
- The syntax of every block is in `.cursor/rules/cryptography-lessons.mdc` (section 3) and `README.md`.

## Conventions

- **Language**: natural, direct Vietnamese with correct mathematical terms. No flowery or promotional wording.
- **Math**: `$...$` inline, `$$...$$` display (MathJax 3, `processEscapes`, write `\$` for a dollar sign).
  In markdown tables avoid a bare `|`; use `\lvert`, `\rvert`, `\mid`.
- **Blocks**: `<div class="textbook-definition|textbook-theorem|textbook-lemma|textbook-proof" markdown="1">`,
  first line a bold label (`**Định nghĩa 2 (Tên).**`). Corollary/proposition use `textbook-theorem`.
  Proofs end with ∎ automatically; add `textbook-proof-marked` if the text already has one.
  Unproved statements (conjecture, open problem, e.g. `**Giả thuyết Riemann.**`, `**Bài toán mở.**`) use
  `textbook-statement` (same frame, purple). No bold label → auto label "Phát biểu"/"Statement";
  or set one with `data-title="Giả thuyết"`. Also use it for principles, rules and key takeaways
  (`**Nguyên lý ...**`, `**Quy tắc ...**`, `**Ghi nhớ:**`). Proved results go in `textbook-theorem`.
  Box every statement a student should remember or cite; keep narrative as prose around the box.
  Also: `textbook-objectives`, `textbook-example`, `textbook-equation` (+ `<span class="textbook-equation-number">`),
  `content-box insight-box|warning-box|summary-box|note-box textbook-block`.
- **Numbering**: `##` → 1., `###` → 1.1, `####` → 1.1.1, without the lesson prefix. Do not type numbers in headings.
- **Interactives** are called "Minh hoạ" (not "Explainer"). Self-contained HTML under `interactives/chapterCC/`;
  no `polyfill.io` or other unneeded third-party loaders.
- **Reels** (`manim/reels/README.md`): about 3 minutes, simulation/animation first, formulas only briefly at the end;
  glow-pen style from `fx_glow.py`; `Text` only (no MathTex: the render Mac has no LaTeX/dvisvgm);
  ship silent first, narration in `vo_scripts_<name>.py` (6–10 segments with timestamps);
  render only on the course author's Mac; the bloom filter must start with `format=gbrp,`.
- **Voice-over**: ElevenLabs while credits last, then Gemini TTS. The Gemini key lives in
  `~/.config/gemini/tts.env` on the render machine: never print it, never commit it.

## Safety

- Never commit student data (grades, attendance, student codes, class lists). Keep it in `2026/`-style year
  folders or `private/` (gitignored, excluded from Jekyll).
- Never commit `media/` or `manim/**/media/` (raw recordings and render output).
- Commit only the files of the change you made. `git pull --rebase --autostash` before push. Never force-push.
- Student project repos are read-only (pull only).

## Plugins

| Plugin | Purpose |
|---|---|
| `multilang.rb` | `{% t key %}` UI string for the page language; `{% language_switch %}`; `{% lang en %}` |
| `multilang_post_url.rb` | `{% multilang_post_url contents/chapterXX/post-name %}` |
| `redirect_generator.rb` | redirects legacy `/contents/chapterXX/...` URLs to `/contents/en/...` |
| `site_indexes.rb` | chapter/lesson indexes in `site.data` computed once per build (do not replace with per-page scans) |

Custom plugins run in the Actions build (`.github/workflows/cloudflare-pages.yml`), which deploys to Cloudflare Pages.

## Course conventions (cryptography)

- Plan: `PLAN.md` (9 parts, 16 chapters, about 95 core lessons + 3 end-of-chapter lessons per chapter: Thư viện Minh hoạ, Lịch sử, Ứng dụng hiện đại).
- Rigor: balanced applied + core reduction proofs (Katz–Lindell, Paar–Pelzl); security definitions as games.
- vi and en versions share `chapter` and `order` and are edited in the same commit.
- Python labs in `labs/chapterCC/` (Cryptopals style, toy parameters, SymPy-checked); `pytest labs/` runs in CI.
- No personal information, no GitHub links on the site; no "Bắt buộc"/"Tuỳ chọn" badges, no chapter-progress or bilingual-status UI.
- LaTeX: `$...$` in raw HTML blocks, `$$...$$` in markdown paragraphs and tables; `tools/check_latex.py` must report 0 errors.

## University Exams / Đề thi các trường

Xem `.cursor/rules/university-exams-rule.mdc`. Khi tìm thấy đề thi đại học phù hợp với môn học, thu thập ảnh đề gốc và đăng vào mục **Đề thi** (`Exam Problems`) của khóa học: ảnh đề gốc dạng lưới 2×2, bảng đáp án nhanh kèm bài học tham chiếu, lời giải ngắn gom theo chủ đề có link bài học, song ngữ Việt – Anh.
Nếu đề mới gặp khi duyệt Facebook, gửi giảng viên duyệt trước. Rà soát độ phủ bài học và đề xuất mục cần bổ sung; kiểm tra tính toán, LaTeX và link trước khi đăng.
