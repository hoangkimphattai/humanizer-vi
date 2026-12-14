# Hướng dẫn chỉnh sửa repo `humanizer-vi`

Giữ gói đồng bộ giữa bản gốc, bản gương CLI và manifest đa nền tảng để không làm hỏng CI hay lệnh cài đặt.

## Tệp chính

- `SKILL.md` (gốc repo): prompt điều phối gồm YAML frontmatter, Ma trận 6 thể loại, Bảng ghi đè, bảng tra nhanh 32 dấu hiệu (`§1-§32`) và chi tiết Nhóm G (`§27-§32`).
- `references/`: 4 tệp nạp theo nhánh: `patterns-full.md` (`§1-§26`), `vietnamese-lexicon.md` (`§27-§31`), `vietnamese-registers.md` (Thanh ghi 4 & 5) và `vietnamese-administrative.md` (Thanh ghi 6 / `§32`).
- `skills/humanizer/`: bản sao khớp từng byte của `SKILL.md` và `references/*.md` cho `npx skills add` và GitHub CLI (bản ZIP tự loại bỏ qua `.gitattributes`).
- Manifest đa nền tảng: `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `.agents/plugins/marketplace.json`, `agents/openai.yaml`, `package.json`.
- `scripts/validate-package.py`: script kiểm định không dùng thư viện ngoài, chạy tự động trong `.github/workflows/validate.yml`.

## Ràng buộc bắt buộc

1. Sửa `SKILL.md` hoặc tệp trong `references/` xong phải sao chép lại sang `skills/humanizer/` để giữ khớp từng byte.
2. Giữ cùng một số `version` ở `SKILL.md` (`metadata.version`), mục đầu `CHANGELOG.md`, `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json` và `.codex-plugin/plugin.json`. Không thêm `version` ở cấp gốc YAML của `SKILL.md` hoặc trong `package.json`.
3. Trường `description` trong mọi manifest phải khớp đúng câu đầu tiên của `description` trong `SKILL.md`.
4. Giữ `SKILL.md` dưới `24,576 B` (< 24 KiB) và không quá `5,500` từ; dùng `LF` toàn bộ, không để dấu `—` / `–` ngắt mệnh đề trong văn hướng dẫn, mọi ví dụ Trước/Sau phải tuân thủ Zero-Fabrication và Zero Legal-Drift.
5. Trước khi push, chạy `python3 scripts/validate-package.py`, `npx skills add . --list` và `claude plugin validate .` (nếu có CLI).
