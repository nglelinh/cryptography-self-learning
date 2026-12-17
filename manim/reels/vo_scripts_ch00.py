"""Vietnamese narration scripts for Chapter 00 Manim reels (no chapter/lesson numbers, >= 3 min)."""

REEL_00_01_SEGMENTS = [
    (
        "s01_hook",
        "Bạn gửi một lệnh chuyển năm triệu đồng qua mạng. Giữa đường có một kẻ nghe lén điều khiển bộ định tuyến. "
        "Nhiều người nghĩ chỉ cần mã hoá là xong hết. Nhưng sự thật là mã hoá một mình chỉ chặn được đúng một trong bốn kiểu tấn công. "
        "Hãy xem chuyện gì thực sự xảy ra trên đường truyền.",
    ),
    (
        "s02_conf",
        "Mục tiêu đầu tiên là bảo mật. Khi An đưa tin nhắn qua ổ khoá mã hoá với khoá bí mật k, "
        "dòng chữ chuyển năm triệu lập tức biến thành chuỗi byte ngẫu nhiên. "
        "Huy đứng giữa đường có bắt được gói tin cũng chỉ thấy nhiễu hoàn toàn, không đọc được nội dung bên trong.",
    ),
    (
        "s02b_conf_detail",
        "Hãy nhìn vào phép biến đổi từng ký tự: bản rõ ban đầu có cấu trúc rõ ràng, "
        "nhưng sau khi trộn với dòng khoá ngẫu nhiên, mật độ xuất hiện của mọi giá trị byte trở nên phẳng đều như tiếng ồn trắng. "
        "Đó là bản chất của bảo mật: bản mã không tiết lộ bất cứ manh mối nào ngoài độ dài xấp xỉ của thông điệp.",
    ),
    (
        "s03_malleable",
        "Nhưng khoan đã, đây là cái bẫy kinh điển. Không đọc được không có nghĩa là không sửa được! "
        "Với nhiều hệ mã dòng, nếu Huy đảo vài bit đúng vị trí trên bản mã, gói tin vẫn đi tới Bình trót lọt. "
        "Bình giải mã ra con số năm mươi triệu mà không hề hay biết dữ liệu đã bị bẻ cong giữa đường.",
    ),
    (
        "s03b_xor_math",
        "Tại sao Huy làm được điều đó mà không cần biết khoá? Vì phép X O R có tính kết hợp: "
        "khi bản mã c bằng m X O R khoá, Huy chỉ cần X O R thêm hiệu số delta vào đúng vị trí số tiền. "
        "Lúc Bình X O R lại với cùng khoá đó, hai lớp khoá triệt tiêu nhau, chỉ còn lại m X O R delta đúng ý kẻ tấn công.",
    ),
    (
        "s04_mac",
        "Để bảo vệ tính toàn vẹn và xác thực, An gắn thêm một thẻ kiểm chứng gọi là mã xác thực thông điệp M A C, "
        "tính từ cả bản mã và khoá bí mật k. Ngay khi Huy sửa dù chỉ một bit nhỏ, "
        "thẻ kiểm chứng mà Bình tính lại sẽ lệch hoàn toàn và phát tín hiệu đỏ. Gói tin giả bị loại bỏ ngay lập tức.",
    ),
    (
        "s04b_aead",
        "Trong mật mã hiện đại, thay vì tự ghép mã hoá với M A C một cách rời rạc rất dễ mắc lỗi, "
        "người ta gộp cả hai vào một nguyên thuỷ duy nhất gọi là mã hoá xác thực A E A D, "
        "ví dụ A E S G C M hoặc ChaCha hai mươi Poly một ba không năm. Một bước duy nhất đảm bảo cả bảo mật lẫn toàn vẹn.",
    ),
    (
        "s05_nonrep_fail",
        "Bây giờ sang kịch bản thứ tư, tinh vi hơn nhiều. Một tháng sau, An đột ngột chối bay: tôi chưa bao giờ gửi lệnh chuyển tiền đó! "
        "Bình mang bản tin và thẻ M A C ra trước trọng tài. Nhưng trọng tài lắc đầu. "
        "Vì cả An và Bình đều giữ chung một khoá k, nên chính Bình hoàn toàn có thể tự tạo ra thẻ M A C giả rồi đổ lỗi cho An.",
    ),
    (
        "s06_sig",
        "Đó là lúc cần đến chữ ký số bằng mật mã khoá công khai. Lúc này chỉ mình An giữ khoá bí mật để ký tên lên lệnh chuyển tiền, "
        "còn khoá công khai được phát rộng rãi cho cả Bình và trọng tài. "
        "Khi trọng tài kiểm tra chữ ký bằng khoá công khai và thấy khớp hoàn toàn, An không thể chối bỏ được nữa.",
    ),
    (
        "s07_map",
        "Như vậy, bốn mục tiêu an toàn đi kèm bốn công cụ rõ ràng: mã hoá cho bảo mật, M A C cho toàn vẹn và xác thực hai bên, "
        "mã hoá xác thực A E A D gộp cả hai cùng lúc, và chữ ký số cho chống chối bỏ trước bên thứ ba. "
        "Và nhớ một giới hạn quan trọng: mật mã không chặn được mã độc trên máy hay tấn công từ chối dịch vụ.",
    ),
    (
        "s08_outro",
        "Trước khi khép lại, dành cho bạn một câu đố nhỏ: nếu An chỉ gửi kèm mã băm S H A hai năm sáu mà không dùng khoá bí mật, "
        "liệu Bình có phát hiện được khi Huy sửa tin nhắn giữa đường không? Hãy suy nghĩ thử trước khi xem tiếp nhé.",
    ),
]

REEL_00_02_SEGMENTS = [
    (
        "s01_hook",
        "Giả sử bạn thiết kế một thuật toán mã hoá bí mật tuyệt đối, không nói cho ai biết cách hoạt động. "
        "Liệu hệ thống đó có bất khả xâm phạm không? Lịch sử mật mã cho thấy câu trả lời ngược lại hoàn toàn. "
        "Ngay khi một chiếc máy bị dịch ngược mã nguồn, toàn bộ hệ thống sẽ sụp đổ chỉ trong một đêm.",
    ),
    (
        "s02_model",
        "Để thiết kế an toàn bền vững, mật mã hiện đại tách rõ ba thuật toán: sinh khoá Gen, mã hoá Enc và giải mã Dec. "
        "Hãy xem minh hoạ với mã dịch chuyển trên vòng tròn chữ cái. "
        "Bộ sinh khoá quay ra khoá k bằng ba, mỗi chữ cái trong cụm từ XIN CHAO trượt đi đúng ba bước thành bản mã, "
        "rồi ở phía người nhận, thuật toán giải mã chỉ cần trượt ngược lại ba bước là khôi phục nguyên vẹn.",
    ),
    (
        "s02b_correctness",
        "Điều kiện tối thiểu của mọi hệ mã là tính đúng đắn: giải mã kết quả vừa mã hoá bằng cùng khoá k phải luôn trả về bản rõ gốc. "
        "Trong số học đồng dư theo hai mươi sáu chữ cái, cộng k rồi trừ k luôn quay đúng về vị trí ban đầu, "
        "như một chiếc kim đồng hồ tiến ba nấc rồi lùi đúng ba nấc.",
    ),
    (
        "s03_kerckhoffs",
        "Năm một nghìn tám trăm tám mươi ba, Auguste Kerckhoffs phát biểu nguyên lý vàng: "
        "hệ mã phải an toàn ngay cả khi kẻ tấn công biết mọi chi tiết thuật toán, chỉ trừ chiếc khoá bí mật. "
        "Thuật toán được cài trên hàng triệu thiết bị nên sớm muộn cũng bị lộ. "
        "Ngược lại, khoá chỉ dài vài chục byte, nếu lộ ta đổi khoá mới trong tích tắc.",
    ),
    (
        "s04_history",
        "Lịch sử chứng minh điều này rất phũ phàng. Hệ mã đĩa D V D, mã mạng di động G S M, và thẻ từ MIFARE "
        "đều từng giấu kín thuật toán thiết kế. Thế nhưng ngay khi bị cộng đồng dịch ngược, "
        "hàng loạt lỗ hổng có sẵn lộ ra và hàng trăm triệu thiết bị ngoài thực tế không thể vá nổi.",
    ),
    (
        "s04b_open_review",
        "Trái lại, chuẩn A E S được chọn qua một cuộc thi mở toàn cầu kéo dài suốt nhiều năm. "
        "Hàng nghìn nhà toán học đã công khai soi xét và tấn công nó hơn hai thập kỷ mà thiết kế cốt lõi vẫn đứng vững. "
        "Sức mạnh của mật mã hiện đại đến từ sự minh bạch và thử lửa, không bao giờ đến từ việc giấu bài.",
    ),
    (
        "s05_keyspace",
        "Khi thuật toán đã công khai, phòng tuyến tiếp theo là kích thước không gian khoá. "
        "Giả sử siêu máy tính thử được một nghìn tỷ khoá mỗi giây. "
        "Với mã dịch chuyển hai mươi sáu khoá, máy phá trong nháy mắt. Với D E S năm mươi sáu bit, chỉ mất vài giờ. "
        "Nhưng với A E S một trăm hai mươi tám bit, thời gian vét cạn lên tới hàng tỷ tỷ năm, lớn gấp hàng tỷ lần tuổi vũ trụ.",
    ),
    (
        "s06_counterexample",
        "Tuy nhiên, không gian khoá khổng lồ mới chỉ là điều kiện cần, chưa bao giờ là điều kiện đủ! "
        "Xét mã thay thế đơn bảng: số lượng khoá là hai mươi sáu giai thừa, tức hơn tám mươi tám bit, vét cạn hoàn toàn vô vọng. "
        "Vậy mà chỉ cần đếm tần suất chữ cái xuất hiện nhiều nhất như E, T, A, O, kẻ tấn công mở khoá bản mã chỉ trong vài giây.",
    ),
    (
        "s06b_freq_visual",
        "Hãy quan sát hai biểu đồ cột đang trượt khớp vào nhau trên màn hình: "
        "khi mỗi chữ cái luôn được đổi sang đúng một chữ cái cố định, dấu vân tay thống kê của ngôn ngữ vẫn còn nguyên vẹn. "
        "Kẻ phá mã không bao giờ cần thử hai mươi sáu giai thừa khoá mà đi thẳng bằng lối tắt thống kê.",
    ),
    (
        "s07_summary",
        "Ghi nhớ công thức an toàn cốt lõi: thuật toán công khai được kiểm định rộng rãi, "
        "khoá ngẫu nhiên đủ lớn, và thiết kế không để lại lối tắt thống kê. "
        "Câu đố cho bạn: nếu nhân đôi chiều dài khoá từ một trăm hai mươi tám bit lên hai trăm năm mươi sáu bit, "
        "thời gian vét cạn tăng gấp đôi hay tăng gấp bao nhiêu lần?",
    ),
]
