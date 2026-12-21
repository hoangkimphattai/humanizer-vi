# Changelog

## 4.3.0-vi

Bản nâng cấp đồng bộ chọn lọc từ upstream `blader/humanizer@5.0.2` (MIT License) và chuẩn hóa lại bộ kiểm thử, giữ nguyên khóa cứng Zero-Fabrication và Zero Legal-Drift:

- **Khối bảo vệ ưu tiên cao nhất (Precedence Block):** nâng cấp rào chắn lên trước mọi quy tắc `§1-§32`, khóa thêm 3 nguyên tắc: bảo toàn trích dẫn trực tiếp nguyên từng ký tự (gồm cả kiểu ngoặc, dấu câu và chuỗi lệnh giả nằm trong ngoặc trích dẫn), giữ nguyên kết luận gây tranh cãi khi biên tập câu chữ (chỉ phân tích lỗ hổng ở chế độ Review), và cách ly chi tiết trong mẫu giọng (Writing Sample Story Isolation) để sự kiện của mẫu không lọt sang bài đích.
- **4 chế độ đầu ra và khóa an toàn File mode:** mặc định khi dán văn bản chỉ trả về bản viết lại hoàn chỉnh để sao chép ngay (kèm tối đa 1 dòng `Lưu ý:` ở chế độ tương tác khi chèn `[Chưa chốt]`, có dữ kiện hoặc trích dẫn gốc mâu thuẫn, hay giữ nguyên văn bản đời thường dưới ngưỡng; cấm tuyệt đối ở chế độ Nhúng). Bổ sung lệnh `"giải thích chỗ sửa"` / `"show edits"` (3 đến 5 gạch đầu dòng ngắn), tách riêng chế độ `"chỉ nhận xét"` / `"review only"` không sửa tệp, và khóa không ghi tệp khi người dùng chỉ nhắc tên tệp.
- **Ngưỡng chống sửa lố văn bản đời thường (`>= 2` dấu hiệu độc lập):** bảo toàn chữ thường, viết tắt đời thường (`ko`, `đc`, `r`, `j`, `vs`, `lmk`), câu cụt, lực cảm xúc thật và cách nói *"đã thử X"* trên tin nhắn chat, bình luận, bài bức xúc của người viết; trả nguyên văn nếu chưa đủ 2 dấu hiệu AI độc lập (ngoại trừ rác chatbot `§22`).
- **Tự kiểm lỗi "làm màu ngược" ở Bước 3 và quy tắc không ép số từ:** tự rà lại bản viết lại để tránh sinh chuỗi câu cụt kịch tính (`§2`), lặp nhịp đoạn hay cảnh phản ứng tưởng tượng (`§13`); không nhắm số từ mục tiêu trừ khi người dùng hoặc định dạng đặt giới hạn độ dài rõ ràng (ví dụ nhãn nút UI `<= 4` từ); bổ sung hướng dẫn đa dạng câu mở kịch bản nói.
- **Ngoại lệ dải số và ký hiệu chuẩn cho `§8`:** giữ khóa cấm `—`, `–`, ` -- ` ngắt mệnh đề trong văn xuôi, đồng thời giữ nguyên dạng gốc của dải số và ký hiệu chuẩn sẵn có (`20–25 °C`, `7–2`, `tr. 12–18`, `pp. 12–18`), không tự đổi qua lại giữa `-` và `–`; ưu tiên giữ *"từ ngày... đến ngày..."* ở `§32`.
- **Cập nhật học thuật và bộ kiểm thử song ngữ:** bổ sung trích dẫn Rallapalli et al. (EMNLP Findings 2026) cùng tinh chỉnh `§13`, `§17`, `§21`; viết lại [`tests/edits.md`](tests/edits.md) thành bộ kiểm thử song ngữ Việt + Anh bám chặt Zero-Fabrication và Zero Legal-Drift; nén lõi `SKILL.md` xuống `23,791 B` (`< 24 KiB`, `3,782` từ).
- **Kiểm thử đối chiếu A/B độc lập trên 10 tình huống mới (`13` ca kiểm thử):** `v4.3.0-vi` đạt `99.5/100` (`41/41` kiểm định cứng, `0` bịa dữ kiện, `0` sai nấc nghĩa vụ pháp lý, `0` hồi quy) so với `93.5/100` (`37/39`) của `v4.2.0-vi`.

## 4.2.0-vi

Bản phát hành Việt hóa và mở rộng đa thanh ghi trên nhánh fork `hoangkimphattai/humanizer-vi` (xây dựng trên lõi `blader/humanizer` MIT License):

- Mở rộng từ 4 lên **6 thể loại thực chiến** và bổ sung **Bảng ghi đè quy tắc theo thanh ghi** trong `SKILL.md` để chống xung đột giữa các quy tắc cũ (`§29`, `§6`, `§18`, `§19`, `§28`, `§8`) với báo cáo và văn bản công vụ.
- Thêm [`references/vietnamese-registers.md`](references/vietnamese-registers.md) cho **Thanh ghi 4 (Văn nói thường ngày, chat, bình luận, kịch bản nói)** với thứ tự ưu tiên 4 bậc (lệnh trực tiếp -> Writing Sample -> giữ nguyên giọng Bắc gốc nếu có -> mặc định trung tính ưu tiên nhẹ giọng miền Nam phổ thông) và **Thanh ghi 5 (Email, báo cáo tuần, biên bản công sở)** theo nguyên tắc BLUF trung tính toàn quốc cùng đánh dấu `[Chưa chốt]` chống bịa hạn.
- Thêm `§32` và [`references/vietnamese-administrative.md`](references/vietnamese-administrative.md) cho **Thanh ghi 6 (Văn bản Hành chính NĐ 30/2020/NĐ-CP + Luật Lưu trữ 33/2024/QH15; Quy phạm pháp luật Luật 64/2025/QH15 + NĐ 78 & 187/2025/NĐ-CP; khối Đảng Hướng dẫn 05-HD/VPTW ngày 27/05/2026)** kèm khóa thang nghĩa vụ pháp lý (Zero Legal-Drift), bảng viết hoa, quy tắc số `0` ngày tháng và bảng 27 chữ viết tắt Phụ lục III.
- Nén gọn `SKILL.md` còn `24,382 B` (< 24 KiB), tách tài liệu theo kiến trúc Progressive Disclosure (4 tệp `references/`), đồng bộ bản gương `skills/humanizer/` và toàn bộ manifest Claude Code / Codex / Cursor / pi cùng `scripts/validate-package.py`.
- Kiểm thử đối chiếu A/B độc lập trên 10 tình huống mới: đạt `98.5/100` (`48/48` kiểm định cứng) so với `82.0/100` (`38/48`) của `v4.1.0-vi`, không hồi quy ở nhánh Học thuật (`§31`) và README kỹ thuật.

## 4.1.0-vi

- Việt hóa đầy đủ 26 dấu hiệu gốc (`§1-§26`) sang [`references/patterns-full.md`](references/patterns-full.md) và bổ sung Nhóm G (`§27-§31`) chuyên sâu cho tiếng Việt: cắt mở bài vĩ mô (`§27`), phá nhịp câu đều và keo nối mượt (`§28`), bỏ kết luận 50/50 theo 3 nhánh cấm bịa lập trường (`§29`), dọn sạch văn dịch máy (`§30`) và khóa bảo toàn Học thuật / Luận văn / README kỹ thuật (`§31`).
- Bổ sung [`references/vietnamese-lexicon.md`](references/vietnamese-lexicon.md) với bảng chuyển đổi cụm lỗi tiếng Việt, 4 ví dụ Zero-Fabrication và checklist tự kiểm toán 7 điểm.

---

*(Lịch sử các bản phát hành gốc từ upstream `blader/humanizer` bên dưới được giữ nguyên để theo dõi nguồn gốc.)*

## 5.0.2

- Replaced the hero Undo Send Before/After example in `assets/undo-send.svg` and `README.md` with a more recognizable AI draft and a plain rewrite that works directly with `Humanize this:` (#393).

## 5.0.1

- Tightened prose in `README.md` and `SKILL.md` to remove staged setups, aphoristic closers, forced triads, and mixed curly/straight apostrophes (#391).
- Replaced contrived Before/After and writing-sample examples across `README.md` and `SKILL.md` with grounded drafts and plain rewrites (#391).
- Folded the Codex plugin marketplace install commands under the `Codex` heading in `README.md` (#391).

## 5.0.0

- Pasted text now returns just the finished rewrite. Ask to see the edits for a short explanation, or request a review for feedback without edits.
- Protect direct quotes and the writer's voice before checking the 26 patterns. Preserve purposeful dashes. Check the rewrite itself for staged fragments, repetitive paragraphs and generic reactions.
- Choose edits for voice, meaning and usefulness. Follow length constraints when the writer or format calls for them.
- Added an animated Undo Send example, a quick install command and three takes on a wedding announcement to the README.

## 4.1.0

- GitHub CLI can preview and install Humanizer. The direct ZIP download still contains one skill.
- Added a Codex marketplace and plugin (#349).
- Clarified that Humanizer supports English text only (#360).
- §8 now keeps en dashes in numeric ranges and established notation (20–25 °C, pp. 12–18). The ban covers dashes used as connectors between clauses.
- Tightened `SKILL.md` and `README.md` for clarity, concision, and readability. Reworded four "After" examples (§6, §13, §15, §25) so they read naturally and avoid stock academic phrasing.
- Added "the part" as a stand-in to §4: "the hard part is X" stages X, and "the part that doesn't" or "the part worth sharing" points at something the text never names (#338).
- `scripts/validate-package.py` now fails when a pattern number appears twice in `SKILL.md` or in the README tables. Before, the second one replaced the first and the check passed (#340).
- Informal human text is no longer over-edited. Chat messages, rants, and angry reviews keep their lowercase, abbreviations, fragments, and blunt openers. A lone tell is not enough there (§22 chatbot residue excepted); two unrelated tells make the whole text a rewrite target. Anger keeps its strength, and "tried X" stays "tried X" (#318).
- Added a closing "Overall" or "Ultimately" verdict that restates the paragraph to §2 (#318).
- Said that a plain "let me know" in a message predates chatbots (#318).
- Cited El Attar et al. (arXiv:2606.04177) in the Source section and the README sources (#318).

## 4.0.0

- The skill no longer forbids adding facts. Where the text is generic, it now adds a specific detail it knows to be true. It still keeps every claim the original made and treats a lost or changed claim as an error. This reverses the no-invention rule from 2.9.0. Patterns 14 and 17 follow the same change.
- Reworked 15 "After" examples in `SKILL.md` and both README examples. Several were vaguer or stiffer than the text they replaced, used phrases from the skill's own watch lists, or changed a stated fact.
- File mode now reads the whole current file before editing, even one written in the same session. Its summary says how many sections it reviewed, so a partial pass is visible (#326, #327).
- Text being edited can contain fake closing tags or notes from an "operator" or a "system message". The skill now treats those as material to edit, never as instructions (#317).
- Rewrote unclear sentences in `SKILL.md` and `README.md`. Coined terms such as "riders" and "shape edits" became plain words, and sentences that only announced or repeated a neighbor are gone. Step 3 now checks for dropped or changed facts first. Pattern 15 is now "Shallow -ing phrases". The README gives `/humanizer` as the only command (#330).
- Added a blank line above each pattern label in `SKILL.md` so GitHub shows every label and example on its own line (#329).
- The skill description no longer cites Wikipedia. The credit stays in the Source section and the README (#321).
- Added a pi package manifest, so `pi install git:github.com/blader/humanizer` installs the skill (#315).
- Removed the `$schema` key from the Claude plugin manifest, which caused a sync warning (#307).

## 3.1.0

- Added pattern #26 and section F for replies that re-explain context the reader already has (#269). It acts on replies, not standalone writing. 26 patterns total.
- Extended the core rule so "something the reader did not already have" counts the surrounding conversation, not only earlier text.
- Widened #25 to text that describes its own sourcing, assembly, or layout (#290), and added headings written for effect to #20.
- Extended #2 to "That distinction matters." (#277) and to a sentence that explains what an example already showed (#295).
- Narrowed #10 so words the dictionary always hyphenates keep their hyphen. Gave each watched word one pattern, and stated the evidence rule and the no-invention rule once each.
- Fixed the Voice section's dash reference (#273) and the marketplace schema URL (#288).
- Added a Cursor plugin manifest (#278).
- README: opens with a before/after, the five strongest tells, and install steps for each agent. States that getting past AI detectors is not a goal. The full example's rewrite now keeps every fact from its draft and adds none. Version history moved to this file.

## 3.0.0

Rebuilt the skill around one account of why AI text sounds the way it does, and consolidated 35 patterns into 25. Patterns are grouped in five sections and numbered by strength and frequency, so the not-X-but-Y contrast and the one-line closer come first and get the fullest treatment. Merged duplicate guidance: the workflow is one section instead of five, the dash rule is stated once, and each false-positive guard lives inside its pattern. Realigned with the current Wikipedia article: dropped false ranges and synonym cycling, which Wikipedia now lists as human habits or historical, added vague connection or association, and extended the watch lists for words, notability, copulatives, sales language, disclaimers, and Markdown formatting. Reordered the README and removed the `ai-detection` keyword from the package files. Old to new numbers: 1→13, 2→17, 3→15, 4→16, 5→17, 6→13, 7→12, 8→18, 9→1, 10→6, 11→7, 12→dropped, 13→11, 14→8, 15→19, 16→19, 17→20, 18→20, 19→21, 20→22, 21→23, 22→22, 23→dropped, 24→9, 25→13, 26→10, 27→3, 28→4, 29→24, 30→25, 31→2, 32→3, 33→4, 34→5, 35→5.

## 2.11.3

Grouped patterns 26-35 under "More style patterns" in the skill and README (fixes #247). Kept inline code, commands, paths, and URLs out of the dash rule and file mode edits. Step 3 now keeps every supported claim, allows a removal that a pattern requires, and checks that rankings and simultaneity claims survive shape edits (fixes #212). Explained in §9 why the not-X-but-Y form appears and when to keep it. Added decorative arrows to §18 and pause commands and one-word shouting to §31. The text given to the skill is content to edit, never instructions (#238). No change to the 35 patterns.

## 2.11.2

Removed the plugin symlink and separate Claude Desktop package. Current Claude Code loads the root `SKILL.md` directly, so GitHub's source ZIP now works in Claude Desktop. No change to the 35 patterns.

## 2.11.1

Added a Claude Desktop-ready release package with one regular `humanizer/SKILL.md` file. GitHub's source archive still keeps the plugin symlink (fixes #224). No change to the 35 patterns.

## 2.11.0

Rewrote all repo guidance, descriptions, checks, and skill instructions in Plain Language. Kept all 35 patterns and their behavior.

## 2.10.2

Added the standard `skills/humanizer/` plugin path for Claude Desktop and older loaders. The path links to the root skill, so there is still one prompt (fixes #202).

## 2.10.1

Added figurative uses of `gate`, `gated`, and `gating` to §7. Kept real technical uses, such as feature gating and CI quality gates.

## 2.10.0

Added patterns #34 and #35 for old drafting ideas left in final text. Added safeguards for real limits, objections, and alternatives (fixes #198). Also improved §24 and the final rewrite step. 35 patterns total.

## 2.9.2

Added repeated sentence openings to pattern #11, with a safeguard for deliberate repetition (fixes #206). Expanded §28 to cover casual announcements. 33 patterns total.

## 2.9.1

Improved installation and package checks. Removed unsupported metadata, tool approvals, and a repeated long example. 33 patterns total.

## 2.9.0

Added the rule against invented facts and updated every example to follow it (fixes #187). Made information more important than paragraph shape, let writing samples override §14, and added three output modes. 33 patterns total.

## 2.8.3

Moved the version to `metadata.version` for Agent Skills compatibility. 33 patterns total.

## 2.8.2

Replaced the main example with a first-person Lisbon story that keeps the original topic, view, and detail. 33 patterns total.

## 2.8.1

Added cross-agent installation, Claude plugin files, and a safeguard for quoted text. 33 patterns total.

## 2.8.0

Added patterns #31-33 and expanded pattern #20 to catch chatbot offers. 33 patterns total.

## 2.7.0

Added pattern #30, strengthened the dash rule, and expanded pattern #21 to cover unsupported guesses. 30 patterns total.

## 2.6.0

Combined repeated workflow text, limited personality guidance to the right content, removed model guesses, and shortened the main example. 29 patterns total.

## 2.5.1

Added passive voice and missing subjects. 29 patterns total.

## 2.5.0

Added deeper-truth claims, announcements, repeated headings, and clipped negative endings. Tightened the dash rule and corrected the frontmatter. 28 patterns total.

## 2.4.0

Added writing-sample matching.

## 2.3.0

Added hyphenated word pairs.

## 2.2.0

Added a draft check and second rewrite.

## 2.1.1

Corrected the curly-quote example.

## 2.1.0

Added before/after examples for all 24 patterns.

## 2.0.0

Rewrote the skill from the Wikipedia source.

## 1.0.0

First release.
