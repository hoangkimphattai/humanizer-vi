# Tài liệu tham chiếu đầy đủ: 26 dấu hiệu AI gốc (`§1–§26`)

Bản dịch đầy đủ nhóm A đến F đồng bộ theo `blader/humanizer` v5.0.2 (giữ nguyên khóa Zero-Fabrication của `humanizer-vi`, tuyệt đối không tự thêm dữ kiện ngoài nguồn), giữ nguyên từ khóa nhận diện tiếng Anh (khi sửa văn bản tiếng Anh hoặc song ngữ) và bổ sung cấu trúc tương đương tiếng Việt cho các mẫu phổ quát.

---

## A. Dàn cảnh thay vì nói thẳng (`§1–§5`)

Đây là nhóm dấu hiệu mạnh và phổ biến nhất trong văn bản LLM hiện nay. Đủ căn cứ sửa ngay từ lần xuất hiện đầu tiên.

### 1. Không phải X mà là Y (`Not X but Y`) `[Việt + Anh]`

**Cần soi:** *not X but Y*; *not just / not only / not merely X, but Y*; *it's not X, it's Y*; dạng đảo *X rather than Y*; tương phản tách qua hai câu (*"This does not mean X. It means Y."* / *"Điều này không có nghĩa là X. Nó có nghĩa là Y."*); đuôi phủ định cụt (*"..., no guessing"* / *"..., không cần đoán mò"*). Trong tiếng Việt còn gặp: *"Không chỉ là X, mà còn là Y"*, *"Đây không phải X, đây là Y"*, *"Không đơn thuần là X, mà thực chất là Y"*.

**Vấn đề:** Vế phủ định nêu ra điều chẳng ai từng khẳng định chỉ để đẩy vế khẳng định nghe có vẻ lớn lao hơn. Câu tăng sức nặng giả tạo mà không thêm thông tin. Hãy nói thẳng luận điểm. Chỉ giữ phép tương phản khi vế phủ định thật sự bác bỏ một hiểu lầm phổ biến của người đọc, hoặc khi cả hai vế đều mang thông tin thực.

**Trước:**
> Đây không chỉ đơn thuần là tiếng trống đệm dưới giọng hát; nó là một phần của sự dữ dội và bầu không khí. Đây không chỉ là một bài hát, đây là một tuyên ngôn.

**Sau:**
> Nhịp trống nặng làm bài hát nghe dữ dội hơn.

**Trước (tách qua hai câu):**
> Điều này không có nghĩa là mọi lựa chọn đều như nhau. Nó có nghĩa là không có hệ thống bên ngoài nào xác nhận lựa chọn nào là đúng.

**Sau:**
> Các lựa chọn có khác nhau, nhưng không có hệ thống bên ngoài nào khẳng định đâu là phương án đúng.

**Trước (đuôi phủ định cụt):**
> Các tùy chọn lấy trực tiếp từ mục đang chọn, không đoán mò.

**Sau:**
> Các tùy chọn lấy trực tiếp từ mục đang chọn nên người dùng không phải đoán.

### 2. Câu kết một dòng và chuỗi câu cụt kịch tính `[Việt + Anh]`

**Cần soi:** Đoạn văn chỉ có một câu nhắc lại đúng ý đoạn ngay trước đó; *"Đó mới là chiến thắng thực sự."* (*"That is the real win."*), *"Sự khác biệt đó rất quan trọng."* (*"That distinction matters."*), *"Hãy đọc lại câu đó."* (*"Read that again."*), *"Hãy ngẫm kỹ điều đó."* (*"Let that sink in."*); cùng một kiểu câu chốt lặp lại sau nhiều mục; câu đứng ngay sau ví dụ hoặc số liệu để tự giảng lại bài học (*"Điều này cho thấy tầm quan trọng của..."*, *"Thông điệp đã quá rõ ràng:"*, *"Đó là bài học về sự kiên nhẫn."*); chuỗi câu cụt nối đuôi (*"Không định kiến thẩm mỹ. Không hoài niệm."* / *"No aesthetic prior. No nostalgia."*); nhấn mạnh bằng CHỮ IN HOA cả từ hoặc dấu chấm giữa từng chữ (*mọi. ngày. đều. vậy.*); câu chốt mở bằng *"Nhìn chung"* / *"Cuối cùng thì"* (*"Overall"* / *"Ultimately"*) nhắc lại kết luận đã nói ở trên.

**Vấn đề:** Dòng chữ đó bắt người đọc dừng lại trầm trồ thay vì đưa thêm thông tin. Một câu ngắn chỉ có sức nặng khi nó mang dữ kiện mới. Hãy cắt câu kết lặp ý (gồm cả câu tự diễn giải lại ví dụ người đọc vừa xem). Giữ lại khi câu đó bổ sung hệ quả hoặc chi tiết chưa có trong ví dụ. Gộp chuỗi câu cụt thành một câu mang thông tin cụ thể.

**Trước:**
> Rồi AlphaEvolve xuất hiện. Nó không ưu tiên sự đối xứng. Không định kiến thẩm mỹ. Không hoài niệm gu con người. Luật chơi cũ đã chấm dứt.

**Sau:**
> AlphaEvolve không ưu tiên sự đối xứng hay thiết kế giống con người làm, nên các quy tắc cũ không còn tác dụng.

**Trước (lặp câu kết):**
> Bộ nhớ đệm giúp giảm việc xử lý trùng lặp.
>
> Đó mới là điểm ăn tiền thực sự.
>
> Cơ chế thử lại giúp che đi các đợt gián đoạn ngắn.
>
> Đó mới là điểm ăn tiền thực sự.

**Sau:**
> Bộ nhớ đệm giúp giảm việc xử lý trùng lặp.
>
> Cơ chế thử lại giúp che đi các đợt gián đoạn ngắn.

### 3. Câu châm ngôn nghe có vẻ sâu sắc `[Việt + Anh]`

**Cần soi:** *câu hỏi thực sự là* (*the real question is*), *về bản chất / ở tầng sâu cốt lõi* (*at its core*), *trên thực tế* (*in reality*), *điều thực sự quan trọng* (*what really matters*), *về căn bản* (*fundamentally*), *vấn đề sâu xa hơn* (*the deeper issue*), *trọng tâm của vấn đề* (*the heart of the matter*), *X là Y của Z*, *X trở thành cái bẫy* (*X becomes a trap*), *X không phải công cụ mà là tấm gương*, *ngôn ngữ của* (*the language of*), *đồng tiền của* (*the currency of*), *kiến trúc của* (*the architecture of*).

**Vấn đề:** Một ý bình thường được khoác vỏ chân lý ẩn giấu hay danh ngôn, nhưng lớp vỏ đó không thêm chi tiết nào. Thay câu châm ngôn bằng nhận định cụ thể.

**Trước:**
> Câu hỏi thực sự là liệu các đội ngũ có thích nghi được không. Ở tầng sâu cốt lõi, điều thực sự quan trọng là mức độ sẵn sàng của tổ chức.

**Sau:**
> Vấn đề là nhóm làm việc có thích nghi được hay không, và điều này chủ yếu phụ thuộc vào việc tổ chức có chịu đổi thói quen cũ.

**Trước (kiểu danh ngôn):**
> Sự đối xứng là ngôn ngữ của niềm tin. Hiệu suất trở thành cái bẫy khi các đội ngũ quên mất yếu tố con người.

**Sau:**
> Bố cục đối xứng thường giúp người dùng dễ đoán vị trí thao tác hơn. Khi tối ưu quy trình quá đà, nhóm phát triển dễ bỏ sót cách người dùng thật thao tác.

### 4. Màn dạo đầu trước khi vào ý chính `[Việt + Anh]`

**Cần soi:** *Hãy cùng đi sâu vào* (*Let's dive in*), *hãy cùng khám phá* (*let's explore*), *hãy cùng mổ xẻ* (*let's break this down*), *đây là những gì bạn cần biết* (*here's what you need to know*), *bây giờ hãy xem* (*now let's look at*), *không dài dòng nữa* (*without further ado*), *lưu ý nhanh* (*quick note*), *Thật lòng mà nói?* (*Honestly?*), *Nhìn này* (*Look*), *Vấn đề ở đây là* (*Here's the thing*), *Nói thẳng ra thì* (*Real talk / Let's be honest*); dùng *"phần"* (*"the part"*) thay cho tên gọi cụ thể (*phần khó là*, *phần mới là*, *phần quan trọng là*, *phần đáng chú ý là*).

**Vấn đề:** Người viết bày trò thông báo sắp nói điều hay hoặc dựng cảnh "nói thật lòng" thay vì nói thẳng ý chính. Cắt bỏ hoàn toàn màn dạo đầu. Chữ *"thật lòng"* nằm tự nhiên giữa câu chuyện trò bình thường thì không sao; dấu hiệu AI là dùng nó đứng riêng ở đầu câu trước một nhận định thường. Cụm *"phần..."* cũng tương tự: hãy gọi thẳng tên đối tượng (giữ nguyên khi chỉ một bộ phận vật lý/kỹ thuật đúng nghĩa như một phần của tệp tải lên đa mảnh).

**Trước:**
> Hãy cùng đi sâu vào cách cơ chế cache hoạt động trong Next.js. Đây là những gì bạn cần biết.

**Sau:**
> Next.js lưu đệm dữ liệu ở nhiều lớp, gồm request memoization, data cache và router cache.

**Trước (dựng cảnh chân thành):**
> Món này có đáng tiền không? Thật lòng mà nói? Tùy xem bạn dùng nó thường xuyên đến mức nào.

**Sau:**
> Món này đáng tiền hay không tùy vào tần suất bạn sử dụng.

**Trước (dùng chữ "phần" mơ hồ):**
> Dùng chung một thư mục build gần như chạy ổn. Bài viết này nói về phần không chạy được. Phần chậm nằm ở các gói phụ thuộc.

**Sau:**
> Dùng chung một thư mục build giúp tiết kiệm dung lượng, nhưng một nhánh mã nguồn có thể chạy nhầm bản biên dịch của nhánh khác. Phần lớn thời gian build tốn ở bước cài gói phụ thuộc.

### 5. Tự tranh luận với người vô hình `[Việt + Anh]`

**Cần soi:** *Điều này không (chủ yếu) nói về* (*This isn't mainly about*), *Tôi không nói rằng* (*I'm not saying*), *Nói rõ để khỏi hiểu nhầm* (*To be clear / Don't get me wrong*), *Không phải để nói rằng* (*This is not to say*), *Có người sẽ cho rằng... nhưng* (*Some might say... but*), *Một cách tiếp cận hấp dẫn là* (*A tempting approach would be*), *Một hướng hiển nhiên là* (*An obvious approach would be*), *Bạn có thể nghĩ rằng... nhưng* (*You might think... but*), *Sẽ rất dễ để chỉ cần* (*It would be easy to just*).

**Vấn đề:** Văn bản tự phản bác một ý kiến hoặc bác bỏ một phương án không hề xuất hiện ở đâu khác, thường là phần sót lại từ nháp cũ. Bỏ lớp tự vệ đi; nếu bên trong có ý đúng thì phát biểu thẳng ý đó. Chỉ giữ lại phản biện mà văn bản dẫn nguồn rõ hoặc phương án người đọc thực sự đang cân nhắc. Nhiều câu bác bỏ rời rạc nối tiếp nhau là dấu hiệu rất mạnh.

**Trước:**
> Vấn đề này không chủ yếu nằm ở độ dài prompt, và tôi không hề nói tài liệu không quan trọng. Bạn có thể phân loại vấn đề theo cách khác, nhưng mấu chốt là liệu agent có dùng được chỉ dẫn đó ngay lúc thao tác hay không.

**Sau:**
> Mấu chốt là agent có áp dụng được chỉ dẫn đó ngay lúc thao tác hay không.

**Trước (phương án giả):**
> Token phiên được xoay vòng mỗi 24 giờ. Một cách làm hấp dẫn là khởi động lại dịch vụ xác thực bằng cron job, nhưng làm vậy sẽ làm rớt toàn bộ phiên đang chạy. Hệ thống xoay token tại chỗ để máy khách tự làm mới ngầm.

**Sau:**
> Hệ thống xoay vòng token phiên tại chỗ mỗi 24 giờ và máy khách tự làm mới ngầm.

---

## B. Nhịp điệu theo công thức (`§6–§11`)

Các khuôn hình và dấu câu được áp dụng đồng loạt bất kể ngữ nghĩa có cần hay không.

### 6. Bộ ba ép buộc (`Forced triads`) `[Việt + Anh]`

**Vấn đề:** Ý tưởng luôn xuất hiện thành cụm 3 để nghe cho "tròn vành", dù thực tế không có đủ 3 vế riêng biệt. Có thể nằm trong một câu (*"đổi mới, truyền cảm hứng và góc nhìn chuyên sâu"* / *"innovation, inspiration, and insights"*), 3 ví dụ song song, hoặc 3 sự kiện ngắn nối tiếp rồi rút bài học. Kiểm tra xem từng mục có thực sự mang ý khác nhau không; nếu trùng hoặc thừa, gộp lại, phát triển mạnh một ví dụ tốt nhất, hoặc đổi cấu trúc. Giữ nguyên 3 mục khi thực tế đúng là có 3 yếu tố riêng.

**Trước:**
> Sự kiện gồm các phiên diễn thuyết chính, thảo luận bàn tròn và cơ hội kết nối. Người tham dự sẽ nhận được sự đổi mới, cảm hứng và những góc nhìn chuyên sâu về ngành.

**Sau:**
> Sự kiện gồm các bài nói chuyện và phiên thảo luận, xen kẽ thời gian trao đổi tự do giữa các buổi.

**Trước (cấp đoạn văn):**
> Một sự nghiệp có thể đầy hứa hẹn rồi thất bại. Một mối quan hệ có thể rất sâu nặng rồi kết thúc. Một kỹ năng có thể rèn nhiều năm rồi trở nên vô dụng. Những bước ngoặt này hiếm khi tự giải thích nguyên nhân.

**Sau:**
> Một sự nghiệp đầy hứa hẹn vẫn có thể đứt gãy, cũng giống như một mối quan hệ lâu năm hay một kỹ năng mất nhiều năm rèn luyện. Những bước ngoặt như vậy hiếm khi có lời giải thích rõ ràng.

### 7. Lặp cùng chủ ngữ ở đầu nhiều câu liền `[Việt + Anh]`

**Vấn đề:** Nhiều câu nối tiếp mở đầu bằng đúng một chủ ngữ (thường là *anh ấy*, *cô ấy*, *nó*, *hệ thống*). Hãy gộp câu, đổi chủ ngữ hoặc đưa hành động lên đầu. Không cần cấm tuyệt đối từ đó; câu còn lại vẫn có thể mở bằng chủ ngữ cũ. Giữ nguyên nếu tác giả cố ý điệp ngữ tạo nhịp (*"Ta đến. Ta thấy. Ta chinh phục."*).

**Trước:**
> Cô ấy để ý cánh cửa. Cô ấy để ý ổ khóa trên cửa. Cô ấy ghi nhớ cả hai chi tiết đó.

**Sau:**
> Cô ấy quan sát cánh cửa cùng ổ khóa rồi ghi nhớ cả hai.

### 8. Dấu gạch ngang làm dấu nối vạn năng (`—`, `–`, ` -- `) `[Việt + Anh · Quy tắc cứng]`

**Quy tắc:** Bản cuối không chứa dấu gạch ngang dài (`—`), gạch ngang ngắn (`–`) hoặc gạch nối kép (` -- `) dùng để ngắt câu/chèn vế phụ trong văn xuôi, trừ khi mẫu văn của tác giả có dùng (khi đó giữ đúng tần suất của mẫu). Thay bằng dấu phẩy, dấu chấm, dấu hai chấm, ngoặc đơn hoặc viết lại câu. **Giữ nguyên** mọi dấu gạch trong trích dẫn trực tiếp, code block, inline code, lệnh CLI, đường dẫn, cờ tham số, URL, gạch đầu dòng danh sách, `./.` công vụ, và **dải số hoặc ký hiệu chuẩn sẵn có** (`20–25 °C`, `7–2`, `tr. 12–18`, `pp. 12–18`). Luôn giữ đúng dạng bản gốc của dải số, không tự đổi `-` thành `–` hay ngược lại.

**Vấn đề:** Dấu gạch ngang giúp máy né việc chọn rõ quan hệ ngữ pháp giữa hai mệnh đề nên bị rải khắp bài. Vì nhiều biên tập viên và nhà báo cũng dùng gạch ngang, một dấu lẻ là *yếu đơn lẻ*, nhưng dày đặc khắp bài là dấu hiệu rõ.

**Trước:**
> Chính sách mới — công bố gấp trong đêm — ảnh hưởng tới hàng nghìn công nhân. Các thay đổi -- mà giới phê bình cho là quá trễ -- sẽ có hiệu lực ngay lập tức.

**Sau:**
> Chính sách mới công bố gấp trong đêm ảnh hưởng tới hàng nghìn công nhân. Các thay đổi, vốn bị chỉ trích là chậm trễ, sẽ có hiệu lực ngay lập tức.

### 9. Rào đón xếp chồng (`Stacked qualifiers`) `[Việt + Anh · Yếu đơn lẻ]`

**Cần soi:** *công bằng mà nói* (*to be fair*), *cũng có khả năng* (*it's also possible*), *có thể có tiềm năng* (*could potentially*), *có lẽ có thể lập luận rằng* (*might arguably*), *trong một số trường hợp có thể* (*in some cases it may*), *đây là một suy luận* (*this is an inference*).

**Vấn đề:** Biên tập nhiều vòng khiến các lớp rào đón chồng chất lên nhau đến mức mọi nhận định đều mập mờ, thường để chữa cháy cho một câu nói quá trước đó thay vì phản ánh độ bất định thực sự. Chỉ giữ một mức rào khi nguồn dữ liệu cần mức đó. **Giữ nguyên** tuyên bố phạm vi, cảnh báo pháp lý/an toàn, rào khoa học có căn cứ và các từ rào đời thường (*có lẽ*, *thường có xu hướng*). *Yếu đơn lẻ.*

**Trước:**
> Có lẽ cũng có thể lập luận rằng chính sách này có khả năng phần nào tạo ra một số tác động nhất định lên kết quả.

**Sau:**
> Chính sách này có thể ảnh hưởng đến kết quả.

### 10. Lạm dụng dấu gạch nối cho tính từ ghép sau danh từ `[Chủ yếu Tiếng Anh · Yếu đơn lẻ]`

**Cần soi:** `high-quality`, `well-known`, `well-documented`, `long-term`, `real-time`, `client-facing` đứng sau danh từ mà chúng bổ nghĩa.

**Vấn đề:** Giữ gạch nối ở mọi vị trí. Trong tiếng Anh, giữ gạch nối trước danh từ (`a high-quality report`) và bỏ sau danh từ (`the report is high quality`). Giữ gạch nối mọi lúc cho các từ mà từ điển luôn viết liền gạch nối (`third-party`, `cross-functional`). *Yếu đơn lẻ.*

**Trước:**
> The report is high-quality, the process is well-documented, and the plan is long-term.

**Sau:**
> The report is high quality, the process is well documented, and the plan is long term.

### 11. Thể bị động vô cớ và khuyết chủ ngữ `[Việt + Anh · Yếu đơn lẻ]`

**Vấn đề:** Câu che giấu đối tượng thực hiện hành động hoặc lược chủ ngữ làm câu lạnh và máy móc. Đưa về thể chủ động khi việc nêu chủ thể giúp câu sáng rõ hơn. (Với luận văn/học thuật, giữ bị động khi đối tượng nghiên cứu là trọng tâm câu theo `§31`.) *Yếu đơn lẻ.*

**Trước:**
> Không cần tệp cấu hình. Các kết quả được bảo toàn tự động.

**Sau:**
> Bạn không cần tạo tệp cấu hình. Hệ thống tự động lưu lại kết quả.

---

## C. Thổi phồng và mượn uy tín (`§12–§18`)

Dữ kiện gốc bên dưới thường đúng. Giữ dữ kiện, bóc lớp trang sức bên ngoài.

### 12. Từ vựng AI bị lạm dụng `[Anh + Việt dịch sát]`

**Cần soi (tiếng Anh & tương đương tiếng Việt):** `Actually`, `additionally` (*thêm vào đó*), `align with` (*đồng điệu / phù hợp với*), `bolstered` (*được củng cố mạnh mẽ*), `crucial` (*sống còn / then chốt*), `deep dive` (*đi sâu khám phá*), `delve` (*đào sâu*), `enduring` (*bền bỉ / trường tồn*), `enhance` (*nâng tầm / tăng cường*), `garner` (*thu hút*), `gate/gated/gating` (nghĩa bóng; giữ nghĩa kỹ thuật), `highlight` (*nhấn mạnh / làm nổi bật*), `interplay` (*sự giao thoa*), `intricate/intricacies` (*tinh vi / phức tạp*), `key` (*chủ chốt*), `landscape` (*bức tranh toàn cảnh / bối cảnh*), `meticulous/meticulously` (*tỉ mỉ*), `pivotal` (*bản lề / bước ngoặt*), `quietly` (*âm thầm*), `robust` (*mạnh mẽ / vững chắc* nghĩa bóng; giữ nghĩa kỹ thuật), `showcase` (*phô diễn*), `tapestry` (*bức tranh muôn màu / tấm thảm*), `testament` (*minh chứng sống động*), `underscore` (*khẳng định rõ*), `valuable` (*quý giá*), `vibrant` (*sống động / rực rỡ*).

**Vấn đề:** LLM dùng nhóm từ này với tần suất cao bất thường (cả bản tiếng Anh lẫn bản tiếng Việt dịch sát), nhất là khi xuất hiện thành cụm. Khác với `§13–§18` (lỗi do cách dùng), nhóm từ này mang dấu vết AI ở hầu hết bối cảnh; từ trang trọng ngoài danh sách không tự động là dấu hiệu AI.

**Trước:**
> Additionally, a distinctive feature of Somali cuisine is the incorporation of camel meat. An enduring testament to Italian colonial influence is the widespread adoption of pasta in the local culinary landscape, showcasing how these dishes have integrated into the traditional diet.

**Sau:**
> Somali cuisine also includes camel meat, which is considered a delicacy. Pasta dishes, introduced during Italian colonization, remain common, especially in the south.

### 13. Thổi phồng tầm vóc (`Inflated significance`) `[Việt + Anh]`

**Cần soi:** *là minh chứng sống động* (*stands as a testament*), *bước ngoặt lịch sử / thời khắc then chốt* (*a pivotal or crucial moment*), *đóng vai trò then chốt* (*plays a key role*), *đánh dấu / định hình* (*marking or shaping the*), *nhấn mạnh tầm quan trọng* (*underscores its importance*), *phản ánh xu hướng rộng lớn hơn* (*reflects a broader*), *di sản bền vững* (*enduring/lasting legacy*), *mở đường cho* (*setting the stage for*), *bức tranh không ngừng biến đổi* (*evolving landscape*), *dấu ấn không thể phai mờ* (*indelible mark*); mẫu đoạn *"Bất chấp những thách thức này... vẫn tiếp tục phát triển mạnh mẽ"*; các mục rập khuôn *"Thách thức và Di sản"*, *"Triển vọng tương lai"*; câu kết *"Tương lai tươi sáng đang mở ra"*, *"bước đi đúng hướng"*.

**Vấn đề:** Một sự kiện bình thường bị gán ý nghĩa lịch sử, lời hứa tương lai sáo rỗng, hoặc **bịa cảnh phản ứng của một người đọc/người lạ tưởng tượng** chỉ để kịch tính hóa con số (ví dụ: *"Đó là kiểu cải thiện bạn cảm nhận rõ vào chiều thứ Ba bận rộn khi ai đó đang chờ file"*). Giữ nguyên dữ kiện và cắt lớp tâng bốc lẫn cảnh tưởng tượng đó; kết thúc ngay ở kết quả thực tế (chỉ giữ khi tác giả đang kể một trải nghiệm cá nhân thật sự cụ thể).

**Trước (cảnh phản ứng tưởng tượng):**
> Thời gian xuất tệp 2 GB giảm từ 14 phút xuống còn 11 phút. Đó là kiểu cải thiện làm thay đổi cách cả nhóm nghĩ về công việc. Bạn sẽ cảm nhận rõ điều đó vào một chiều thứ Ba bận rộn khi có người đang chờ nhận tệp.

**Sau:**
> Xuất tệp 2 GB nay mất 11 phút, giảm từ 14 phút.

**Giữ nguyên (trải nghiệm thật của người viết):**
> Giảm thời gian xuất tệp từ 14 phút xuống 11 phút nghe qua có vẻ nhỏ, nhưng lúc khách sắp vào cuộc gọi mà còn đứng chờ thì đỡ hẳn.

**Trước:**
> Viện Thống kê Catalonia chính thức thành lập năm 1989, đánh dấu bước ngoặt quan trọng trong tiến trình phát triển thống kê khu vực tại Tây Ban Nha. Sáng kiến này nằm trong phong trào rộng lớn hơn nhằm phân quyền hành chính và nâng cao năng lực quản trị địa phương.

**Sau:**
> Viện Thống kê Catalonia thành lập năm 1989 trong đợt phân quyền hành chính khu vực tại Tây Ban Nha.

**Trước (đoạn kết sáo):**
> Tương lai của công ty đang rộng mở đầy hứa hẹn. Những chặng đường đầy hứng khởi đang chờ phía trước trên hành trình vươn tới sự xuất sắc.

**Sau:**
> *(Xóa hẳn đoạn này. Kết bài ngay ở dữ kiện cụ thể cuối cùng.)*

### 14. Liên hệ mơ hồ (`Vague connection`) `[Việt + Anh]`

**Cần soi:** *gắn liền với* (*associated with*), *liên kết với* (*in association with / connected to / linked to / tied to*), *trong khuôn khổ liên quan đến* (*in connection with*).

**Vấn đề:** Văn bản nói hai đối tượng "có liên quan" nhưng che mất quan hệ cụ thể (là nhà sáng lập, CEO, thành viên hội đồng hay cố vấn?). Hãy gọi đúng mối quan hệ nếu biết; nếu nguồn không ghi rõ, giữ nguyên mức độ thận trọng.

**Trước:**
> Ông gắn liền với Dàn nhạc Rajhans, nơi ông sáng lập và trực tiếp chỉ huy. Các buổi hòa nhạc được tổ chức có liên quan đến lễ kỷ niệm 50 năm thành lập Pakistan.

**Sau:**
> Ông sáng lập và chỉ huy Dàn nhạc Rajhans. Các buổi hòa nhạc này nằm trong chuỗi hoạt động kỷ niệm 50 năm thành lập Pakistan.

### 15. Cụm phân từ `-ing` gắn đuôi sáo rỗng `[Chủ yếu Tiếng Anh]`

**Cần soi:** `highlighting`, `underscoring`, `emphasizing`, `ensuring`, `reflecting`, `symbolizing`, `contributing to`, `cultivating`, `fostering`, `encompassing`, `showcasing`. (Trong tiếng Việt hay chuyển thành đuôi *"qua đó nhấn mạnh..."*, *"từ đó phản ánh..."*, *"góp phần nuôi dưỡng..."*.)

**Vấn đề:** Gắn thêm một mệnh đề bình luận nông cạn vào đuôi sự kiện đơn giản để nghe sâu sắc hơn. Gán cho một nguồn có tên (*"Roger Ebert nhấn mạnh sức ảnh hưởng lâu dài"*) cũng không biến suy diễn thành sự thật. Giữ sự kiện chính; chỉ giữ mệnh đề bình luận khi nguồn chứng minh trực tiếp.

**Trước:**
> Bảng màu xanh lam, xanh lục và vàng kim của ngôi đền hòa quyện với vẻ đẹp thiên nhiên của vùng, tượng trưng cho hoa bluebonnet Texas, vịnh Mexico và cảnh quan đa dạng, phản ánh mối liên kết sâu sắc của cộng đồng với mảnh đất này.

**Sau:**
> Ngôi đền sơn màu xanh lam, xanh lục và vàng kim để gợi nhớ hoa bluebonnet Texas và vịnh Mexico.

### 16. Văn phong quảng cáo PR (`Sales language`) `[Việt + Anh]`

**Cần soi:** *giàu bản sắc* (`rich` nghĩa bóng), *sâu sắc* (`profound`), *hiện thân của* (`exemplifies`), *cam kết mạnh mẽ với* (`commitment to`), *vẻ đẹp thiên nhiên tuyệt mỹ* (`natural beauty`), *tọa lạc / nép mình giữa* (`nestled`, `in the heart of`), *đột phá* (`groundbreaking` nghĩa bóng), *lừng danh* (`renowned`), *sở hữu* (`featuring`), *đa dạng phong phú* (`diverse array`), *choáng ngợp / ngoạn mục* (`breathtaking`, `stunning`), *không thể bỏ qua* (`must-visit`).

**Vấn đề:** Đoạn văn nghe như tờ rơi du lịch hoặc bài PR sản phẩm. Nói thẳng sự vật đó là gì.

**Trước:**
> Nép mình giữa vùng đất Gonder ngoạn mục của Ethiopia, Alamata Raya Kobo hiện lên như một thị trấn rực rỡ sức sống với di sản văn hóa giàu bản sắc và vẻ đẹp thiên nhiên choáng ngợp.

**Sau:**
> Alamata Raya Kobo là một thị trấn thuộc vùng Gonder của Ethiopia.

### 17. Mượn uy tín vô danh (`Borrowed authority`) `[Việt + Anh]`

**Cần soi:** *giới chuyên gia lập luận rằng* (*experts argue*), *giới quan sát nhận định* (*observers have cited*), *các báo cáo trong ngành* (*industry reports*), *một số nhà phê bình* (*some critics*), *nhiều ấn phẩm* (*several publications*); liệt kê tên báo lớn để nâng giá nhân vật (*được nhắc tới trên New York Times, BBC, Financial Times...*); *hiện diện mạng xã hội sôi nổi với hơn N người theo dõi*.

**Vấn đề:** Phân biệt rạch ròi giữa **ghi nhận thành tích thật** và **mượn uy tín vô danh**. Trong tiểu sử, hồ sơ tác giả hoặc trang giới thiệu thật, **giữ nguyên** tên ấn phẩm, lượng người theo dõi và trích dẫn nguồn cụ thể. Chỉ cắt khi *"chuyên gia cho rằng"* hoặc danh sách tên báo lớn được dùng để chống lưng thay cho lập luận thực tế. Nếu bản gốc đã có nguồn và nội dung cụ thể thì dẫn chính xác; nếu không thì cắt bỏ, không tự bịa nguồn từ trí nhớ. Lưu ý: văn bản không có trích dẫn chưa chắc là do AI, vì phần lớn bài viết đời thường không gắn chú thích nguồn.

**Giữ nguyên (trong tiểu sử thật):**
> Bài viết của bà từng đăng trên Financial Times và Wired. Bản tin của bà hiện có hơn 80.000 người đăng ký.

**Trước (chuyên gia vô danh):**
> Nhờ đặc điểm độc đáo, sông Haolai thu hút sự quan tâm của giới nghiên cứu và bảo tồn. Các chuyên gia tin rằng con sông đóng vai trò then chốt trong hệ sinh thái khu vực.

**Sau:**
> Giới nghiên cứu và bảo tồn theo dõi sông Haolai, con sông thường được gọi là hẹp nhất thế giới với bề rộng trung bình khoảng 15 cm.

**Trước (kê tên báo uy tín):**
> Quan điểm của bà từng được dẫn trên The New York Times, BBC, Financial Times và The Hindu. Bà duy trì sự hiện diện sôi nổi trên mạng xã hội với hơn 500.000 người theo dõi.

**Sau:**
> Trong bài phỏng vấn với The New York Times năm 2024, bà cho rằng quy định về AI nên tập trung vào kết quả đầu ra thay vì cách thức xây dựng.

### 18. Né động từ đơn giản *is, are, has* (và *là, có*) `[Anh + Việt]`

**Cần soi:** `serves as`, `stands as`, `functions as`, `operates as`, `marks`, `represents [a]`; `boasts`, `features`, `offers`, `maintains [a]`; `refers to`. Tiếng Việt tương đương: *"đóng vai trò là / như là"*, *"hiện diện như là"*, *"vận hành như"*, *"đại diện cho"*, *"sở hữu đầy tự hào"*, *"mang đến"*, *"cung cấp"*, *"duy trì"*.

**Vấn đề:** Thay động từ đơn giản bằng cụm dài dòng. Dùng thẳng `is`, `are`, `has` (hoặc *là*, *có*).

**Trước:**
> Gallery 825 đóng vai trò như không gian trưng bày nghệ thuật đương đại của LAAA. Phòng trưng bày sở hữu bốn khu riêng biệt và tự hào có diện tích hơn 3.000 feet vuông.

**Sau:**
> Gallery 825 là không gian trưng bày nghệ thuật đương đại của LAAA, gồm bốn khu riêng biệt với diện tích hơn 3.000 feet vuông.

---

## D. Trang trí theo công thức (`§19–§21`)

Các trình soạn thảo và mẫu sẵn cũng tạo định dạng gọn, nhưng lỗi của AI là trang trí đồng loạt lên mọi mục.

### 19. In đậm làm cảnh & danh sách nhãn in đậm `[Việt + Anh]`

**Vấn đề:** In đậm từ ngữ không vì mục đích nhấn mạnh thật, và danh sách dọc nào cũng mở bằng nhãn in đậm kèm dấu hai chấm. Bỏ in đậm thừa. Chuyển danh sách nhãn sáo thành đoạn văn xuôi khi phần nhãn chỉ lặp lại ý của câu phía sau.

**Trước:**
> - **Trải nghiệm người dùng:** Trải nghiệm người dùng đã được cải thiện đáng kể nhờ giao diện mới.
> - **Hiệu năng:** Hiệu năng được nâng cao thông qua thuật toán tối ưu.
> - **Bảo mật:** Bảo mật được tăng cường với mã hóa đầu cuối.

**Sau:**
> Bản cập nhật thay giao diện mới, tăng tốc thuật toán và bổ sung mã hóa đầu cuối.

### 20. Tiêu đề trang trí quá mức `[Việt + Anh]`

**Vấn đề:** Tiêu đề viết hoa chữ cái đầu mọi từ chính (`Title Case` rập khuôn), gắn emoji (`🚀`, `💡`) hoặc mũi tên (`→`) làm cảnh ở tiêu đề/gạch đầu dòng, kẻ vạch ngang (`---`) giữa mọi mục, hoặc đặt tiêu đề H1 lặp nguyên tên tài liệu. Tiêu đề làm màu (*"Quyết định, trên một màn hình"*) cần đổi thành tiêu đề gọi thẳng nội dung (*"So sánh sáu phương án"*). Dùng kiểu viết hoa đầu câu (`Sentence case`), bỏ emoji và vạch ngang thừa.

**Trước:**
> 🚀 **Giai Đoạn Ra Mắt:** Sản phẩm ra mắt trong Q3
> 💡 **Điểm Mấu Chốt:** Người dùng ưu tiên sự đơn giản

**Sau:**
> Sản phẩm ra mắt trong Q3. Người dùng ưu tiên sự đơn giản.

### 21. Dấu ngoặc kép cong (`“...”`) `[Việt + Anh · Yếu đơn lẻ]`

**Vấn đề:** Dùng ngoặc kép cong khi tài liệu gốc hoặc định dạng đích (Markdown, tài liệu kỹ thuật) dùng ngoặc kép thẳng (`"..."`). Với văn xuôi mới viết lại, bám theo định dạng đích; riêng **trích dẫn trực tiếp sẵn có phải giữ nguyên từng ký tự, kể cả kiểu dấu ngoặc cong/thẳng hoặc đơn/kép gốc**. Vì nhiều trình soạn thảo tự động bẻ cong dấu ngoặc, dấu hiệu này là *yếu đơn lẻ*.

---

## E. Rác hội thoại và vết nháp (`§22–§25`)

Xóa thẳng tay.

### 22. Rác chatbot (`Chatbot residue`) `[Việt + Anh · Mạnh]`

**Cần soi:** *Hy vọng thông tin này giúp ích!* (*I hope this helps*), *Chắc chắn rồi!* (*Of course! / Certainly!*), *Câu hỏi rất hay!* (*Great question!*), *Bạn hoàn toàn đúng* (*You're absolutely right*), *Bạn có muốn mình... không?* (*Would you like... / Want me to...?*), *Mình tiếp tục nhé?* (*Should I continue?*), *Dưới đây là...* (*Here is a...*).

**Vấn đề:** Lời chào, khen, mở lời hoặc câu chốt hội thoại của chatbot còn dính trong văn bản lẽ ra phải đứng độc lập. Đây là dấu hiệu rõ nhất nhưng dễ lọt khi bọc quanh nội dung thật. Cắt bỏ lớp vỏ hội thoại, giữ nguyên phần nội dung.

### 23. Rào giới hạn kiến thức và đoán mò lấp chỗ trống `[Việt + Anh]`

**Cần soi:** *tính đến [ngày]* (*as of [date]*), *đến lần cập nhật kiến thức gần nhất* (*up to my last training update*), *mặc dù thông tin chi tiết còn hạn chế* (*while specific details are limited*), *dựa trên thông tin hiện có* (*based on available information*), *không được công bố rộng rãi* (*not publicly available / not widely documented*), *giữ kín đời tư* (*maintains a low profile*), *nhiều khả năng đã lớn lên / học tập* (*likely grew up / studied*), *người ta tin rằng* (*it is believed that*).

**Vấn đề:** Văn bản nhắc tới giới hạn huấn luyện của mô hình, hoặc thừa nhận không có nguồn rồi tự đoán mò cho đầy đoạn. Nêu thẳng tài liệu không có dữ kiện đó, hoặc cắt bỏ câu/mục.

**Trước:**
> Dù thông tin cụ thể về thời điểm thành lập công ty không có nhiều trong các nguồn sẵn có, nhiều khả năng công ty ra đời vào khoảng thập niên 1990.

**Sau:**
> Các tài liệu hiện có không ghi ngày thành lập công ty. *(Hoặc bỏ câu này.)*

### 24. Câu đầu lặp nguyên tiêu đề `[Việt + Anh]`

**Vấn đề:** Ngay dưới tiêu đề là một đoạn một câu chỉ nhắc lại đúng tiêu đề đó rồi mới vào nội dung thật. Xóa câu lặp.

**Trước:**
> ## Hiệu năng
>
> Tốc độ rất quan trọng.
>
> Khi trang tải chậm, người dùng rời đi ngay.

**Sau:**
> ## Hiệu năng
>
> Khi trang tải chậm, người dùng rời đi ngay.

### 25. Viết về bản thân tài liệu thay vì chủ đề chính `[Việt + Anh · Yếu đơn lẻ]`

**Cần soi:** Kể tài liệu này thay thế bản cũ nào (*"được thêm vào để thay thế..."*); kể quy trình tổng hợp (*"được tạo từ"*, *"mọi số liệu chưa xác nhận đều được gắn cờ thay vì đoán"*); mô tả lại bố cục mà người đọc tự nhìn thấy (*"bảng dưới đây so sánh..."*, *"mục này sắp xếp theo người phụ trách"*).

**Vấn đề:** Văn bản tự thuyết minh về chính nó thay vì nói về đối tượng. Chỉ nhắc phiên bản cũ trong changelog, release notes hoặc hướng dẫn di chuyển (migration guide). Giữ dẫn nguồn mà người đọc kiểm chứng được và các lưu ý làm thay đổi cách họ hành động; cắt đoạn tường thuật cách bạn làm việc. *Yếu đơn lẻ.*

**Trước:**
> Hàm này được thêm vào để thay thế cách duyệt qua toàn bộ phần tử trước đó vốn gây độ phức tạp O(n²).

**Sau:**
> Hàm này dùng bảng băm để tra cứu trong O(1), tránh chi phí O(n²) của việc duyệt toàn bộ phần tử.

---

## F. Viết sai đối tượng đọc (`§26`)

Mô hình thường viết cho người đọc chưa biết gì về bối cảnh vì đó là lựa chọn an toàn nhất. Một câu trả lời trong chuỗi trao đổi có người đọc đã nắm sẵn đầu đuôi. Chỉ áp dụng khi bạn thấy hội thoại xung quanh hoặc văn bản rõ ràng là một phản hồi; nếu không rõ thì hỏi lại hoặc giữ nguyên.

### 26. Giảng lại bối cảnh mà người đối diện đã biết `[Việt + Anh]`

**Cần soi:** Một phản hồi ngắn nhưng lại tóm tắt lại vấn đề, trình bày lại quá trình chẩn đoán, nhồi cả câu truy vấn/lệnh kiểm tra và số liệu chứng minh phương án chạy được, rồi mới đẩy quyết định xuống dòng cuối cùng.

**Vấn đề:** Người đọc đã có ngữ cảnh nên việc dựng lại toàn bộ chỉ làm chìm trọng tâm. Đưa quyết định lên đầu tiên, chỉ giữ duy nhất lý do có thể làm thay đổi sự đồng thuận của họ (thường là 1 dữ kiện mới họ chưa biết + đường dẫn cần thao tác). Chuyển phần chẩn đoán chi tiết và bằng chứng sang ticket hoặc tài liệu riêng. Vì từng câu riêng lẻ đều đọc trơn tru nên lỗi này rất dễ lọt qua vòng sửa ở cấp câu.

**Trước:**
> Đúng như anh nói, cách này chỉ xử lý tạm chứ chưa sửa tận gốc. Chỗ cần sửa thật nằm ở `MergeService`: khi chuyển bản ghi con sang cha mới thì phải cập nhật cả `pipeline_id` cùng `parent_id`. Ta có thể backfill các dòng sai từ audit log bằng lệnh `Change.where(field: "pipeline_id", source: "merge")`. Em đã kiểm tra QA: 123 lượt merge cũ chỉ sai 6 dòng nên dọn rất gọn.
>
> Vì `MergeService` là mã dùng chung cho mọi tài khoản nên em muốn mở ticket riêng thay vì phình rộng PR này. Cách fallback hiện tại vẫn dùng tạm ổn.

**Sau:**
> Đồng ý, đây mới là cách xử lý tạm. Mình giữ PR này gói gọn cho tài khoản hiện tại và mở ticket riêng để sửa `MergeService` kèm backfill.
>
> Vì `MergeService` dùng chung, sửa trực tiếp ở đây sẽ phải rà lại luồng merge cho mọi tài khoản và xử lý các bản ghi đã sai trước đó.
