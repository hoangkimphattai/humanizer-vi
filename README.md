# Humanizer VI (`v4.3.0-vi`)

[![Check package](https://github.com/hoangkimphattai/humanizer-vi/actions/workflows/validate.yml/badge.svg)](https://github.com/hoangkimphattai/humanizer-vi/actions/workflows/validate.yml)

Khử dấu vết AI cho văn bản tiếng Việt và tiếng Anh, giữ nguyên dữ kiện gốc.

Repo này fork từ [blader/humanizer](https://github.com/blader/humanizer) (MIT License, Siqi Chen). Ngoài 26 dấu hiệu AI gốc (`§1-§26`), bản Việt hóa thêm **Nhóm G (`§27-§32`)** cho tiếng Việt và chia theo **6 thể loại thực tế**: blog, tài liệu kỹ thuật, luận văn học thuật, văn nói thường ngày, email/báo cáo công sở và văn bản Hành chính / Quy phạm pháp luật / khối Đảng.

```bash
npx skills add hoangkimphattai/humanizer-vi
```

[Cài đặt](#cài-đặt) · [6 thể loại hỗ trợ](#6-thể-loại-thực-chiến) · [Ví dụ Trước / Sau](#ví-dụ-trước--sau) · [Đủ 32 dấu hiệu (`§1-§32`)](#đủ-32-dấu-hiệu-ai-1-32) · [Cách dùng](#cách-dùng) · [Cấu trúc gói](#cấu-trúc-gói)

Không dùng terminal? Mở [`SKILL.md`](SKILL.md), chép vào ChatGPT, Claude hoặc Gemini rồi dán đoạn văn cần sửa ở dưới. Khi sửa văn nói, công sở hoặc văn bản công vụ, gửi kèm tệp tương ứng trong thư mục `references/`.

## Vì sao có bản Việt hóa này

`blader/humanizer` viết riêng cho tiếng Anh. Đem sang tiếng Việt, nháp AI vẫn dính 4 bệnh rõ nhất: mở bài vĩ mô (*"Trong thời đại công nghệ số..."*), từ nối trơn tuột đầu câu (*"Hơn thế nữa, Bên cạnh đó, Tóm lại là"*), kết luận nước đôi 50/50 (*"vừa mang lại cơ hội, vừa đặt ra thách thức"*), và câu dịch sát cú pháp tiếng Anh (*"được thiết kế để cho phép bạn tối ưu hóa một cách liền mạch"*).

Bản `v4.3.0-vi` khóa chặt 4 nguyên tắc khi viết lại:

1. **Không bịa dữ kiện hay lập trường (Zero-Fabrication).** Giữ nguyên tên riêng, số liệu, ngày tháng, trích dẫn, code, lệnh CLI, đường dẫn và mức độ chắc chắn (*"có thể"* không đổi thành *"sẽ"*). Khi bỏ kết luận 50/50, skill không tự chế thêm quan điểm hay hạn chót chưa có trong bản gốc.
2. **Giữ đúng nấc nghĩa vụ pháp lý ở `§32` (Zero Legal-Drift).** Không tự làm mạnh hay nhẹ động từ quy phạm (*phải* khác *có trách nhiệm*, khác *được phép*, khác *khuyến khích*, khác *nghiêm cấm*).
3. **Cách ly thanh ghi.** Sắc thái văn nói miền Nam bị khóa hẳn ở nhánh Học thuật (`§31`), Email công sở và Công vụ (`§32`). Đoạn gốc dán vào đã mang giọng Bắc (*nhé, vâng, thế à, bảo*) thì giữ nguyên giọng Bắc, không đổi sang Nam.
4. **Nạp tài liệu theo nhánh.** Lõi [`SKILL.md`](SKILL.md) giữ dưới `24 KiB` (`23,791 B`). Bảng từ điển, quy tắc vùng miền và quy chuẩn pháp lý tách sang 4 tệp trong `references/`, chỉ nạp đúng tệp khớp thể loại để khỏi tốn token.

## 6 thể loại thực chiến

| # | Thể loại | Giọng văn đích | Giới hạn bảo vệ & Tệp tham chiếu |
| :-: | :--- | :--- | :--- |
| 1 | **Blog, góc nhìn, bài viết cá nhân** | Có chính kiến, thẳng thắn, bỏ vế *"tuy nhiên"* xoa dịu cuối đoạn. | Cắt keo nối thừa, giữ giọng riêng ([`vietnamese-lexicon.md`](references/vietnamese-lexicon.md)). |
| 2 | **README, tài liệu kỹ thuật, đặc tả** | Trực diện, chuẩn xác, bỏ lời PR và emoji thừa. | Giữ nguyên code block, lệnh CLI, YAML, bảng thông số, thuật ngữ chuẩn (`cache`, `pipeline`). |
| 3 | **Luận văn, báo cáo học thuật (`§31`)** | Khách quan, trang trọng, ngôi thứ ba. | Giữ nguyên trích dẫn `(Author, Year)`, công thức, `p-value`, rào khoa học và câu bị động hợp lệ. |
| 4 | **Văn nói, chat, bình luận, kịch bản nói** | Tự nhiên, đúng vai vế; mặc định trung tính, nghiêng nhẹ giọng miền Nam phổ thông. | Ưu tiên lệnh người dùng -> mẫu văn -> giọng Bắc có sẵn; cấm trộn Bắc/Nam trong cùng đoạn ([`vietnamese-registers.md`](references/vietnamese-registers.md)). |
| 5 | **Email, báo cáo tuần, biên bản công sở** | Trung tính toàn quốc, gọn, lịch sự, đưa mục đích và hạn lên đầu (**BLUF**). | Bỏ lời chào/chốt kiểu dịch từ tiếng Anh; tách `Đầu việc \| Phụ trách \| Hạn`, thiếu hạn thì ghi `[Chưa chốt]`. |
| 6 | **Hành chính, VBQPPL, khối Đảng (`§32`)** | Nghiêm trang, đơn nghĩa, theo **NĐ 30/2020/NĐ-CP**, **Luật 64/2025/QH15**, **NĐ 78 & 187/2025/NĐ-CP**, **HD 05-HD/VPTW (27/05/2026)**. | Sửa viết hoa (`điểm a khoản 2 Điều 5`, `Đảng ủy phường Tân Định`, `quản lý nhà nước`), quy tắc số `0` ngày tháng (`ngày 05 tháng 02 năm 2026`, `tháng 4 năm 2025`), khóa thang nghĩa vụ pháp lý ([`vietnamese-administrative.md`](references/vietnamese-administrative.md)). |

Ở Thanh ghi 6, skill chỉ chuẩn hóa tầng ngôn ngữ, chính tả, viết hoa, ngày tháng và chữ viết tắt, không dàn trang `.docx`.

## Ví dụ Trước / Sau

| Thể loại | Nháp AI (Trước) | Sau khi chạy `/humanizer` (`v4.3.0-vi`) |
| :--- | :--- | :--- |
| **Văn nói Zalo** *(mặc định nhẹ giọng Nam)* | Chào bạn, cảm ơn bạn rất nhiều vì đã chủ động rủ mình đi ăn tối vào thứ Năm tuần này. Thật sự mà nói, mình hoàn toàn hiểu mong muốn gắn kết của cả nhóm. Tuy nhiên, mình rất tiếc phải thông báo rằng tối thứ Năm mình phải hoàn thành gấp báo cáo dự án nên không tham gia được. Thay vào đó, chúng ta hoàn toàn có thể gặp vào tối thứ Bảy. Chúc bạn ngày làm việc năng suất nhé! | Tối thứ Năm tuần này mình kẹt làm gấp báo cáo dự án nên không đi ăn tối với nhóm được rồi. Hay tụi mình dời qua tối thứ Bảy nha, bạn thấy ổn không? |
| **Văn nói giọng Bắc** *(giữ nguyên giọng gốc)* | Vâng, thế à anh, cảm ơn anh đã nhắn tin nhắc em về việc này nhé. Thật sự mà nói, em hoàn toàn hiểu sự lo lắng của anh khi khách hàng giục mãi. Như sáng nay em có bảo anh rồi đấy, kỹ thuật họ đang tiến hành việc kiểm tra lỗi nên em chưa gửi ngay được. Có kết quả em sẽ lập tức báo lại anh một cách nhanh chóng nhất nhé! | Vâng, thế à anh. Khách giục mãi nên em cũng hiểu anh lo. Như sáng nay em bảo anh rồi đấy, bên kỹ thuật vẫn đang kiểm tra lỗi nên em chưa gửi ngay được. Lúc nào có kết quả em báo lại anh ngay nhé. |
| **Email công sở** *(BLUF, trung tính)* | Kính gửi chị Hương, hy vọng email này tìm thấy chị đang có một tuần làm việc thật hiệu quả. Em viết email này để cập nhật về phụ lục hợp đồng quý IV với công ty Minh Phát. Mặc dù em đã nỗ lực hết sức rà soát, nhưng đối tác cần nhận bản đã ký trước 16h thứ Sáu để làm thủ tục thanh toán. Vui lòng không ngần ngại liên hệ nếu chị có thắc mắc. Cảm ơn sự thấu hiểu của chị! | Chào chị Hương, em nhờ chị xem xét, ký duyệt phụ lục hợp đồng quý IV với công ty Minh Phát trước 16h thứ Sáu. Bên đối tác cần nhận lại bản đã ký trước mốc này để làm thủ tục thanh toán. Chị cần trao đổi thêm thì nhắn em ạ. Cảm ơn chị. |
| **Công văn NĐ 30** (`§32`) | Trong bối cảnh cải cách hành chính bước vào giai đoạn bản lề, việc kiểm tra văn thư rất quan trọng với Quản Lý Nhà Nước tại Tỉnh Long An. Thực hiện Điểm b, Khoản 1, Điều 8 Kế hoạch năm 2026 — văn bản mang tính định hướng toàn diện — Sở đề nghị các đơn vị tiến hành việc rà soát và gửi báo cáo trước ngày 7/2/2026 (số liệu hết tháng 04 năm 2025 giữ riêng). Rất mong nhận được sự phối hợp nhiệt tình! | Thực hiện quy định tại điểm b khoản 1 Điều 8 Kế hoạch năm 2026, nhằm nâng cao hiệu quả quản lý nhà nước tại tỉnh Long An, Sở đề nghị các đơn vị rà soát và gửi báo cáo trước ngày 07 tháng 02 năm 2026 (số liệu hết tháng 4 năm 2025 giữ riêng). Trân trọng./. |
| **Báo cáo khối Đảng** *(HD 05-HD/VPTW 2026)* | Hơn thế nữa, Đảng Ủy Xã Bình Hưng đã thực hiện việc quán triệt nghị quyết một cách bài bản và toàn diện, tạo tác động tích cực sâu rộng. Tóm lại là, công tác này vừa đạt nhiều thành tựu nổi bật, vừa còn một số thách thức cần khắc phục trong 6 tháng cuối năm. | Đảng ủy xã Bình Hưng đã tổ chức quán triệt nghị quyết. Bên cạnh kết quả đạt được, công tác này còn một số khó khăn cần khắc phục trong 6 tháng cuối năm. |
| **Luận văn học thuật** (`§31`) | Trong bối cảnh AI phát triển như vũ bão, tối ưu học sâu đóng vai trò cực kỳ quan trọng với phân loại ảnh y tế. Hơn thế nữa, nghiên cứu được thiết kế để đánh giá ConvNeXt trên 4.200 ảnh X-quang tại một bệnh viện (Nguyen et al., 2024), đạt độ chính xác 92,4% (p < 0,01), một bước ngoặt đáng kể. Tóm lại là, phương pháp vừa có tiềm năng lớn vừa còn thách thức cần nghiên cứu thêm. | Hiệu suất phân loại ảnh y tế phụ thuộc nhiều vào cách tối ưu mô hình học sâu. Nghiên cứu đánh giá kiến trúc ConvNeXt trên 4.200 ảnh X-quang từ một bệnh viện (Nguyen et al., 2024) và ghi nhận độ chính xác 92,4% (p < 0,01). Vì dữ liệu chỉ đến từ một bệnh viện, kết quả cần được kiểm chứng thêm trên dữ liệu của các cơ sở khác. |

## Cài đặt

### 1. Dùng `skills` CLI (nhanh nhất)

Chạy một lệnh cho Antigravity, Claude Code, Codex, Cursor, OpenCode hoặc agent hỗ trợ Agent Skills:

```bash
npx skills add hoangkimphattai/humanizer-vi
```

### 2. Claude Code (Plugin Marketplace)

```text
/plugin marketplace add hoangkimphattai/humanizer-vi
/plugin install humanizer@humanizer-vi
```

### 3. Cài thủ công qua Git

**macOS / Linux / WSL2:**

```bash
git clone https://github.com/hoangkimphattai/humanizer-vi.git ~/.agents/skills/humanizer

# Tạo symlink cho công cụ bạn đang dùng
mkdir -p ~/.gemini/config/skills ~/.claude/skills ~/.codex/skills
ln -sfn ~/.agents/skills/humanizer ~/.gemini/config/skills/humanizer
ln -sfn ~/.agents/skills/humanizer ~/.claude/skills/humanizer
ln -sfn ~/.agents/skills/humanizer ~/.codex/skills/humanizer
```

**Windows (PowerShell):**

```powershell
git clone https://github.com/hoangkimphattai/humanizer-vi.git "$env:USERPROFILE\.agents\skills\humanizer"

# Tạo Junction cho công cụ bạn đang dùng
New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills","$env:USERPROFILE\.claude\skills","$env:USERPROFILE\.codex\skills" | Out-Null
New-Item -ItemType Junction -Path "$env:USERPROFILE\.gemini\config\skills\humanizer" -Target "$env:USERPROFILE\.agents\skills\humanizer"
New-Item -ItemType Junction -Path "$env:USERPROFILE\.claude\skills\humanizer" -Target "$env:USERPROFILE\.agents\skills\humanizer"
New-Item -ItemType Junction -Path "$env:USERPROFILE\.codex\skills\humanizer" -Target "$env:USERPROFILE\.agents\skills\humanizer"
```

### 4. Cài bằng `pi`

```bash
pi install git:github.com/hoangkimphattai/humanizer-vi
```

## Cách dùng

Gọi `/humanizer` (hoặc `$humanizer` trên Codex) kèm đoạn văn, đường dẫn tệp, hoặc mô tả ngắn về người đọc:

```text
/humanizer Viết lại đoạn tin nhắn này cho tự nhiên:
[dán văn bản]
```

Mặc định khi bạn dán văn bản trực tiếp, skill chỉ trả về **bản viết lại hoàn chỉnh** để sao chép ngay (chỉ thêm tối đa 1 dòng `Lưu ý:` ở cuối khi có `[Chưa chốt]`, dữ kiện hoặc trích dẫn gốc mâu thuẫn, hay tin nhắn đời thường được giữ nguyên).

Các chế độ và tùy chọn khác:

- Muốn xem ngắn gọn lý do sửa, thêm *"giải thích chỗ sửa"* hoặc *"show edits"* (trả bản hoàn chỉnh kèm 3 đến 5 gạch đầu dòng).
- Muốn nhận xét lỗi mà không viết lại hay ghi tệp, thêm *"chỉ nhận xét"* hoặc *"review only"*.
- Muốn xem đủ báo cáo 3 vòng, thêm *"phân tích chi tiết"* hoặc *"audit"*.
- Tin nhắn chat, bình luận hay bài bức xúc đời thường của người viết có chữ thường hoặc viết tắt (`ko`, `đc`, `r`, `j`, `vs`, `lmk`) được giữ nguyên nếu chưa đủ 2 dấu hiệu AI độc lập (ngoại trừ rác chatbot `§22`).
- Cần đổi giọng vùng miền ở Thanh ghi 4, ghi thẳng *"viết giọng Bắc"*, *"giữ trung tính"* hoặc *"gửi khách Hà Nội"* ở đầu lệnh.
- Muốn khớp giọng cá nhân (Writing Sample), dán 1 đến 2 đoạn bạn từng viết kèm câu *"bám theo mẫu văn này"*. Skill mượn nhịp và giọng từ mẫu nhưng cách ly hoàn toàn chi tiết câu chuyện mẫu khỏi bài đích.
- Cần sửa tệp trên đĩa (File mode), nêu rõ yêu cầu sửa như `/humanizer sửa văn xuôi trong README.md` (chỉ nhắc tên tệp không tự kích hoạt ghi tệp). Skill đọc trọn tệp, chỉ biên tập văn xuôi và giữ nguyên code block, lệnh CLI, YAML, bảng và liên kết.
- Khi sửa văn bản công vụ (`§32`), nói rõ loại văn bản (*Công văn*, *Tờ trình*, *Báo cáo khối Đảng*, *dự thảo Thông tư*) để skill nạp ngay [`references/vietnamese-administrative.md`](references/vietnamese-administrative.md).

## Đủ 32 dấu hiệu AI (`§1-§32`)

Chi tiết định nghĩa và ví dụ Anh/Việt cho `§1-§26` nằm tại [`references/patterns-full.md`](references/patterns-full.md). Các mục `§27-§32` nằm trong [`SKILL.md`](SKILL.md) cùng 3 tệp tham chiếu tiếng Việt.

| # | Tên dấu hiệu | Nhóm |
| :-: | :--- | :--- |
| 1 | **Không phải X mà là Y (*Not X but Y*, đuôi cụt)** | A. Dàn cảnh |
| 2 | **Câu kết 1 dòng kịch tính, chuỗi câu cụt** | A. Dàn cảnh |
| 3 | **Châm ngôn tỏ vẻ sâu (*cốt lõi là, ngôn ngữ của*)** | A. Dàn cảnh |
| 4 | **Dạo đầu (*Hãy cùng khám phá, phần khó nhất là*)** | A. Dàn cảnh |
| 5 | **Tự tranh luận với người vô hình (*Tôi không nói*)** | A. Dàn cảnh |
| 6 | **Bộ ba ép buộc (*đổi mới, sáng tạo và bền vững*)** | B. Nhịp điệu |
| 7 | **Lặp cùng chủ ngữ ở đầu nhiều câu liền** | B. Nhịp điệu |
| 8 | **Dấu gạch ngang (`—`, `–`, ` -- `) thay mọi dấu câu** | B. Nhịp điệu |
| 9 | **Rào đón xếp chồng (*có thể phần nào cho thấy*)** | B. Nhịp điệu |
| 10 | **Gạch nối sai vị trí sau danh từ (`is high-quality`)** | B. Nhịp điệu |
| 11 | **Bị động vô cớ, khuyết chủ ngữ** | B. Nhịp điệu |
| 12 | **Từ vựng AI Anh/Việt (*delve, crucial, tapestry, bản lề*)** | C. Thổi phồng |
| 13 | **Thổi phồng tầm vóc (*bước ngoặt, tương lai sáng*)** | C. Thổi phồng |
| 14 | **Liên hệ mơ hồ (*gắn liền với, có liên quan đến*)** | C. Thổi phồng |
| 15 | **Cụm phân từ `-ing` dán đuôi (*highlighting...*)** | C. Thổi phồng |
| 16 | **Văn PR (*tọa lạc giữa, choáng ngợp, đẳng cấp*)** | C. Thổi phồng |
| 17 | **Mượn uy tín vô danh (*chuyên gia cho rằng*)** | C. Thổi phồng |
| 18 | **Né *is, are, has* / *là, có* (*serves as, sở hữu đầy tự hào*)** | C. Thổi phồng |
| 19 | **In đậm làm cảnh & danh sách nhãn in đậm** | D. Trang trí |
| 20 | **Tiêu đề viết hoa mọi từ, emoji, vạch ngang dày** | D. Trang trí |
| 21 | **Ngoặc kép cong (`“...”`) lệch định dạng đích** | D. Trang trí |
| 22 | **Rác chatbot (*Hy vọng giúp ích, Câu hỏi rất hay!*)** | E. Rác nháp |
| 23 | **Rào giới hạn kiến thức & đoán mò lấp chỗ trống** | E. Rác nháp |
| 24 | **Câu đầu lặp nguyên tiêu đề ngay trên** | E. Rác nháp |
| 25 | **Kể chuyện về tài liệu (*Bảng dưới đây so sánh*)** | E. Rác nháp |
| 26 | **Giảng lại bối cảnh người đối diện đã biết** | F. Độc giả |
| 27 | **Cắt giải thích thừa và rào đón bối cảnh hiển nhiên** | G. Tiếng Việt & Công vụ |
| 28 | **Phá độ mượt giả tạo và nhịp câu đều tăm tắp** | G. Tiếng Việt & Công vụ |
| 29 | **Bỏ kết luận nước đôi 50/50 rập khuôn (và khóa cấm bịa lập trường)** | G. Tiếng Việt & Công vụ |
| 30 | **Dọn sạch bẫy "văn dịch máy" tiếng Việt** | G. Tiếng Việt & Công vụ |
| 31 | **Bảo toàn chuẩn Học thuật, Luận văn & Tài liệu kỹ thuật** | G. Tiếng Việt & Công vụ |
| 32 | **Chuẩn ngôn ngữ Văn bản Hành chính, Quy phạm & khối Đảng** | G. Tiếng Việt & Công vụ |

## Cấu trúc gói

```text
humanizer-vi/
├── SKILL.md                                   # Lõi điều phối (< 24 KiB): 6 thể loại, bảng ghi đè, §1-§32
├── references/
│   ├── patterns-full.md                       # 26 dấu hiệu gốc (§1-§26, Anh/Việt)
│   ├── vietnamese-lexicon.md                  # Từ điển & ví dụ Blog, Luận văn (§31), README (§27-§31)
│   ├── vietnamese-registers.md                # Thanh ghi 4 (Văn nói ưu tiên nhẹ giọng Nam) & Thanh ghi 5 (Công sở BLUF)
│   └── vietnamese-administrative.md           # Thanh ghi 6 (§32): NĐ 30/2020, Luật 64/2025, NĐ 78 & 187/2025, HD 05-HD/VPTW (2026)
├── skills/humanizer/                          # Bản đồng bộ cho `npx skills add` và GitHub CLI
├── .claude-plugin/                            # Manifest & marketplace cho Claude Code
├── .codex-plugin/                             # Manifest cho OpenAI Codex
├── .cursor-plugin/                            # Manifest cho Cursor
├── scripts/validate-package.py                # Kiểm tra đồng bộ gói, liên kết và định dạng (CI)
├── tests/edits.md                             # Bộ kiểm thử song ngữ Việt + Anh (Zero-Fabrication & 6 thanh ghi)
├── CHANGELOG.md
└── LICENSE                                    # MIT License gốc của Siqi Chen
```

Kiểm tra gói sau khi chỉnh sửa:

```bash
python3 scripts/validate-package.py
```

## Nguồn gốc & Giấy phép

- Fork từ [blader/humanizer](https://github.com/blader/humanizer) của **Siqi Chen** (đồng bộ chọn lọc mốc `v5.0.2`), giữ nguyên **MIT License** ([`LICENSE`](LICENSE)).
- 26 dấu hiệu gốc tổng hợp từ [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), khảo sát trên 30 LLM của El Attar, Dönmez, Maurer và Falenska ([arXiv:2606.04177](https://arxiv.org/abs/2606.04177), 2026) và [Rallapalli et al.](https://aclanthology.org/2026.findings-emnlp.1375/) (EMNLP Findings 2026).
- Quy chuẩn công vụ `§32` đối chiếu theo Nghị định 30/2020/NĐ-CP, Luật Lưu trữ 33/2024/QH15, Luật Ban hành văn bản quy phạm pháp luật 64/2025/QH15, Nghị định 78/2025/NĐ-CP, Nghị định 187/2025/NĐ-CP và Hướng dẫn 05-HD/VPTW (ngày 27/05/2026 của Văn phòng Trung ương Đảng).
