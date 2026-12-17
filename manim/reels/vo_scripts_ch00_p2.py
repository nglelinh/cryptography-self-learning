"""Lời dẫn tiếng Việt (VieNeu-TTS Hải Đăng) cho hai reel tiếp theo:
1. ch00_mo_hinh_tan_cong  -> Mô hình kẻ tấn công: COA, KPA, CPA, CCA
2. ch00_tro_choi_an_toan  -> Trò chơi an toàn và định nghĩa không phân biệt được

Quy tắc:
- Không nhắc số chương / số bài.
- Mỗi reel dài >= 3 phút (>= 180 giây).
- Từ viết tắt đọc phiên âm rõ ràng cho VieNeu-TTS.
"""

REEL_00_03 = [
    (
        "s01_hook",
        "Một hệ mã có thể trụ vững trước kẻ nghe lén thụ động, nhưng lại sụp đổ chỉ sau một lần kẻ tấn công được chọn bản rõ hoặc gửi bản mã đã sửa tới máy chủ. Vì vậy trong mật mã học, câu nói hệ mã này an toàn sẽ vô nghĩa nếu không nêu rõ: an toàn trước kiểu tấn công nào.",
    ),
    (
        "s02_ladder",
        "Người ta sắp xếp năng lực của kẻ tấn công theo bốn nấc thang tăng dần: chỉ biết bản mã, viết tắt là xi âu ây; biết một số cặp bản rõ bản mã, là cây pi ây; được chọn bản rõ để mã hoá, là xi pi ây; và cao nhất là được chọn bản mã để giải mã, là xi xi ây.",
    ),
    (
        "s03_coa",
        "Ở nấc đầu tiên, kẻ tấn công chỉ thấy bản mã trôi trên đường truyền. Với mã dịch chuyển chỉ có hai mươi sáu khoá, thử từng khoá một sẽ biến bản mã khó hiểu thành câu tiếng Anh có nghĩa ngay lập tức. Chỉ cần ngôn ngữ còn dư thừa, kẻ nghe lén thụ động vẫn có thể phá mã.",
    ),
    (
        "s04_kpa",
        "Lên nấc thứ hai, kẻ tấn công biết trước một vài cặp bản rõ và bản mã tương ứng, chẳng hạn tiêu đề cố định của thư điện tử hay phần đầu tệp pi đi ép. Với mã a-phin, chỉ cần hai cặp chữ cái như ai ép ứng với đắp-bờ-liu ết là đủ lập hệ hai phương trình modulo hai mươi sáu và giải ra khoá năm, tám.",
    ),
    (
        "s05_cpa_intro",
        "Nấc thứ ba mạnh hơn nhiều: kẻ tấn công có quyền gọi một cỗ máy mã hoá, gọi là ô-ra-cồ. Anh ta được quyền gửi bất kỳ bản rõ nào mình chọn và nhận về bản mã tương ứng. Điều này rất thực tế, ví dụ mã độc trên trình duyệt ép máy khách gửi dữ liệu tuỳ chọn qua kết nối mã hoá.",
    ),
    (
        "s06_cpa_attack",
        "Hệ quả chí mạng là mọi hệ mã tất định đều sụp đổ ngay lập tức trước tấn công chọn bản rõ. Kẻ tấn công chọn hai bản rõ em không và em một, nhận bản mã thử thách xi. Chỉ cần hỏi ô-ra-cồ mã hoá em không một lần duy nhất: nếu kết quả trùng với xi thì chắc chắn bản gốc là em không, nếu khác thì là em một. Xác suất đoán đúng luôn bằng một.",
    ),
    (
        "s07_cpa_fix",
        "Để sống sót trước tấn công chọn bản rõ, thuật toán mã hoá bắt buộc phải có yếu tố ngẫu nhiên hoặc một số nôn không lặp lại. Khi đó, cùng một bản rõ mã hoá hai lần liên tiếp sẽ cho ra hai bản mã hoàn toàn khác nhau, khiến kẻ tấn công không thể đối chiếu bằng cách so sánh trực tiếp.",
    ),
    (
        "s08_cca_intro",
        "Đỉnh của nấc thang là tấn công chọn bản mã. Ngoài ô-ra-cồ mã hoá, kẻ tấn công còn được hỏi ô-ra-cồ giải mã cho bất kỳ bản mã nào khác với bản mã mục tiêu. Nghe có vẻ quá khó, nhưng ngoài thực tế, một thông báo lỗi nhỏ về phần đệm hay mã xác thực cũng đủ đóng vai trò như ô-ra-cồ.",
    ),
    (
        "s09_cca_otp",
        "Ngay cả mật mã một lần, vốn đạt bí mật hoàn hảo khi chỉ nghe lén, cũng thua trắng trước mô hình này. Chỉ cần lấy bản mã mục tiêu xoá bit cuối bằng phép ích-o với một, gửi bản mã đã sửa đó cho ô-ra-cồ giải mã, rồi ích-o kết quả trả về với một là lấy trọn bản rõ gốc. Điểm yếu này gọi là tính dễ uốn của bản mã.",
    ),
    (
        "s10_hierarchy",
        "Nhìn lại toàn bộ bậc thang: mô hình sau luôn mạnh hơn và bao hàm mô hình trước. Do đó, nếu một hệ mã đứng vững ở mức cao nhất thì tự động an toàn ở mọi mức thấp hơn. Muốn chống lại sửa đổi bản mã, bên nhận phải xác thực tính toàn vẹn trước khi giải mã.",
    ),
    (
        "s11_outro",
        "Bốn nấc thang này là thước đo đầu tiên cho mọi giao thức hiện đại. Từ mã hoá khối có ngẫu nhiên cho tới mã hoá có xác thực ây i ây đi, mọi lớp phòng thủ đều được sinh ra để chặn đứng từng bậc thang năng lực của kẻ tấn công.",
    ),
]

REEL_00_04 = [
    (
        "s01_hook",
        "Thế nào là một hệ mã an toàn? Nói không tìm được khoá là quá yếu, vì một hệ để nguyên bản rõ vẫn giấu được khoá giả. Nói không khôi phục được cả thông điệp cũng chưa đủ, nếu kẻ xấu biết được chữ cái đầu hay số tiền giao dịch. Mật mã hiện đại đòi hỏi bản mã không được để lộ bất kỳ thông tin nào.",
    ),
    (
        "s02_game_setup",
        "Để biến đòi hỏi đó thành toán học chặt chẽ, người ta dựng một trò chơi xác suất giữa hai bên: kẻ tấn công và người thách đấu. Kẻ tấn công được tự chọn hai bản rõ em không và em một có cùng độ dài rồi gửi sang cho người thách đấu.",
    ),
    (
        "s03_coin_flip",
        "Người thách đấu sinh một khoá bí mật, tung một đồng xu công bằng để chọn bit bi bằng không hoặc một, rồi mã hoá đúng thông điệp em bi tương ứng và gửi bản mã xi trả lại. Nhiệm vụ của kẻ tấn công chỉ đơn giản là đoán xem bản mã đó đến từ em không hay em một.",
    ),
    (
        "s04_baseline",
        "Nếu không hề nhìn vào bản mã mà chỉ đoán mò hoặc tung đồng xu, kẻ tấn công vẫn luôn thắng với xác suất một phần hai. Do đó, thứ mật mã học thực sự đo lường không phải xác suất thắng, mà là lợi thế: kẻ tấn công thắng trội hơn mức đoán mò một phần hai bao nhiêu.",
    ),
    (
        "s05_formula",
        "Lợi thế được định nghĩa bằng trị tuyệt đối hiệu giữa xác suất đoán một khi bi bằng một và xác suất đoán một khi bi bằng không. Nó cũng bằng trị tuyệt đối của hai lần xác suất đoán đúng trừ đi một. Dù kẻ tấn công cố tình đoán ngược toàn bộ với xác suất đúng mười phần trăm, lợi thế vẫn bị tính là không phẩy tám.",
    ),
    (
        "s06_caesar_fail",
        "Hãy thử trò chơi với mã dịch chuyển. Kẻ tấn công khôn ngoan chọn em không gồm hai chữ giống nhau là ây ây, và em một gồm hai chữ khác nhau là ây bi. Vì mã dịch chuyển dịch mọi chữ đi cùng một khoảng, hai chữ giống nhau vẫn giống nhau. Kẻ tấn công thắng tuyệt đối với lợi thế bằng một.",
    ),
    (
        "s07_otp_win",
        "Bây giờ đổi sang mật mã một lần dùng hai khoá ngẫu nhiên độc lập cho hai vị trí. Cả hai ký tự bản mã đều trở nên đều và độc lập hoàn toàn với bản rõ. Xác suất hai chữ bản mã bằng nhau luôn là một phần hai mươi sáu cho dù em không hay em một được chọn. Lợi thế bằng đúng không.",
    ),
    (
        "s08_partial_leak",
        "Điểm lợi hại của định nghĩa trò chơi là nó bắt lỗi mọi rò rỉ dù cực kỳ nhỏ. Giả sử một hệ mã chỉ thỉnh thoảng để lộ bản rõ với xác suất rất nhỏ pi. Khi bị lộ, kẻ tấn công đoán đúng tuyệt đối; khi không lộ, nó đoán mò. Tính ra lợi thế vẫn đúng bằng pi, lớn hơn không nên vẫn bị đánh giá là chưa đạt mức hoàn hảo.",
    ),
    (
        "s09_any_property",
        "Tổng quát hơn, hễ tồn tại bất kỳ một tính chất nào của bản rõ mà kẻ tấn công đọc ra được từ bản mã, dù chỉ là một bit chẵn lẻ, nó chỉ cần chọn em không và em một khác nhau ở đúng tính chất đó. Lợi thế lập tức vọt lên bằng một. Định nghĩa trò chơi tóm gọn mọi kiểu rò rỉ có thể tưởng tượng.",
    ),
    (
        "s10_two_worlds",
        "Nếu đòi hỏi lợi thế bằng đúng không trước cả kẻ tấn công có sức tính toán vô hạn, ta có không phân biệt được hoàn hảo, nhưng phải trả giá bằng khoá dài bằng thông điệp. Còn trong thực tế hằng ngày, ta chỉ xét kẻ tấn công chạy trong thời gian đa thức và đòi hỏi lợi thế nhỏ không đáng kể.",
    ),
    (
        "s11_outro",
        "Mọi định nghĩa an toàn hiện đại đều quay về cấu trúc gọn gàng gồm hai mảnh: kẻ tấn công được làm gì, và mục tiêu cần giấu là gì. Nếu không ai đạt được lợi thế vượt trội so với một lần tung đồng xu, hệ mã đó thực sự kín như bưng.",
    ),
]
