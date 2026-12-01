# Report review lô ảnh CARLA

Kịch bản đối chiếu: [S-01](../SCENARIO.md). Đã xem 30 cặp RGB/overlay, dùng nhãn trong `labels_carla/`; không dùng `road/qc/v1.json`. Các số visibility, kích thước box và số đối tượng dưới đây lấy từ `labels_carla/objects.json`.

Box bao phần nhìn thấy; các vùng rỗng trong box do che khuất không tự động là lỗi. Đối tượng `bbox_xywh=null`, visibility=0 không tạo box huấn luyện. Đã kiểm tra bbox và số pixel metadata khớp instance mask cho cả 30 ảnh; đây là kiểm tra tính nhất quán, không thay thế nhận xét trực quan. Không thể xác nhận seed, FOV, khoảng cách mét hay mức mưa chính xác chỉ từ ảnh.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- **Hiện trạng:** Xe buýt trắng xanh chắn ngang cả hai làn trước tòa nhà bo góc; người đi bộ ở gần giữa ảnh, hoàn toàn ở phía camera so với xe. Trời tối, mặt đường có phản sáng nhưng không thấy rõ hạt mưa. Bánh xe có vẻ hở mặt đường; đúng bố cục xe chắn đường của S-01 nhưng chưa có khoảnh khắc người ló ra.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.986, person id=3 có visibility 1.000, box người 42×128 px: giữ. Có 14 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Hạ vị trí spawn xe đến khi lốp tiếp xúc mặt đường; lấy thêm frame trước lúc người đi ra khỏi đầu xe, với visibility mục tiêu 0,2–0,7.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- **Hiện trạng:** Cây ở vỉa hè trái che một phần cửa kính và hông sau xe buýt; người đã đến gần đầu xe phía phải. Đèn đường và vệt phản chiếu tạo cảm giác đêm ẩm, song mưa chưa rõ. Xe áp sát bức tường phải và vẫn có cảm giác nổi.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.938, person id=3 có visibility 1.000, box người 48×145 px: giữ. Bus có phần bị vật nền che: giữ box theo phần hiện ra, không tô nhãn lên cây/cột. Có 39 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Dịch xe ra khỏi cây và tường ít nhất 0,5 m; bổ sung chuỗi trước/sau khi người đến đầu xe, tránh chỉ lấy frame người đã hiện toàn thân.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- **Hiện trạng:** Đường rộng có nhiều cột đèn, người nằm trước nửa sau xe buýt; nền là các khối nhà sáng màu. Mặt đường sáng khá đều dù bầu trời tối; chưa nhìn rõ mưa. Gầm và bánh xe có khoảng hở gây thiếu thật.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.987, person id=3 có visibility 0.999, box người 40×120 px: giữ. Có 5 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Kiểm tra cao độ xe ở đoạn đường phẳng; tăng mưa thử từ 42 lên 65 và bổ sung splash/puddle, rồi kiểm tra ảnh đầu ra thay vì chỉ dựa tham số.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- **Hiện trạng:** Cây lớn nằm ở tiền cảnh trái; người đi sát mép vỉa hè, xe con màu đỏ ở nền phải. Xe buýt chắn đường dưới đèn đường và có phần thân sau bị cây che. Mưa khó nhận ra, người chưa ở giữa làn như tình huống băng ngang nguy hiểm.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.926, person id=3 có visibility 1.000, box người 44×123 px: giữ. car id=16: 129×39 px, visibility 1.000; giữ, lưu ý biên ảnh nếu bị cắt. Bus có phần bị vật nền che: giữ box theo phần hiện ra, không tô nhãn lên cây/cột. Có 34 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Cho người xuất phát từ sau đầu xe thay vì sát cây bên trái; đặt quỹ đạo cắt qua làn camera và chụp cả lúc xe đỏ đi vào khung.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- **Hiện trạng:** Xe buýt rất lớn, gần chạm biên trái; người đứng trước hông xe, bên phải có bồn hoa và quảng trường. Hai bánh trông treo trên mặt đường. Cảnh tối nhưng chi tiết được chiếu sáng mạnh, thiếu dấu hiệu mưa rơi.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.987, person id=3 có visibility 0.999, box người 46×156 px: giữ. car id=4: 77×5 px, visibility 0.012; lọc khỏi tập box thông thường vì quá nhỏ/mỏng. Có 9 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Lùi xe buýt thêm khoảng 2 m để có ngữ cảnh đường; sửa tiếp xúc lốp và thu thêm frame với ô tô phía sau hiện rõ hơn.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- **Hiện trạng:** Xe nằm ngang trước nhà mái đỏ và hàng rào phải; người ở trước nửa đầu xe. Đường cong làm nền thay đổi nhưng mưa vẫn không rõ, khoảng hở dưới bánh rất dễ thấy. Người không bị xe che nên chỉ đạt phần băng qua phía trước của S-01.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.985, person id=3 có visibility 1.000, box người 44×138 px: giữ. Có 10 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Bám cao độ mặt đường cong khi spawn; thay thời điểm người bắt đầu đi để có một số frame bị đầu xe che 30–60%.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- **Hiện trạng:** Có ô tô tối màu bị cắt ở mép trái và một phần ô tô dưới gầm xe buýt; người đi gần giữa ảnh. Mặt đường có phản chiếu đỏ, giúp thấy giao thông nền nhưng xe buýt vẫn nổi. Người chính hiện rõ, chưa tái hiện ca ló ra.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.986, person id=3 có visibility 1.000, box người 38×119 px: giữ. car id=7: 82×18 px, visibility 0.183; lọc khỏi tập box thông thường vì quá nhỏ/mỏng. car id=12: 207×71 px, visibility 0.935; giữ, lưu ý biên ảnh nếu bị cắt. Có 10 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Giữ biến thể nhiều xe, dịch camera sang trái 0,3 m để ô tô mép ảnh trọn hơn; chụp thêm thời điểm người còn khuất sau xe buýt.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- **Hiện trạng:** Cảnh nằm dưới cầu/hầm sáng đèn, cột bê tông lớn chiếm trái ảnh, người đi ở gần cột và trước bánh sau. Mặt đường có vũng phản chiếu nhưng mái che khiến khó đánh giá mưa ngoài trời. Đây là biến thể ánh sáng nhân tạo, chưa đại diện đêm mưa ngoài trời.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.986, person id=3 có visibility 1.000, box người 49×138 px: giữ. car id=2: 38×9 px, visibility 0.031; lọc khỏi tập box thông thường vì quá nhỏ/mỏng. Có 18 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Giữ một ít ảnh hầm làm biến thể; chuyển phần lớn điểm lấy ảnh ra ngoài mái che, bổ sung frame người đi từ sau cột ra đường.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- **Hiện trạng:** Người ở trước bánh trước xe; bên phải là nhà trắng có điều hòa, mặt đường phía trước tương đối trống. Xe buýt nghiêng theo phối cảnh nhưng bánh vẫn có cảm giác hở đường. Bầu trời tối phù hợp thời điểm, dấu hiệu mưa hạn chế.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.988, person id=3 có visibility 1.000, box người 43×133 px: giữ. Có 6 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Thay góc xe từ ngang hoàn toàn sang 70–85 độ để tăng đa dạng; thêm người ở phía khuất đầu xe và kiểm tra ground contact.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- **Hiện trạng:** Xe chắn ngang đoạn đường cong trong khu dân cư; người nằm trước bánh sau, cỏ và cây xuất hiện ở bên phải. Tiền cảnh có bóng đổ hình học khá rõ, mưa không hiện rõ. Bánh xe ở cao hơn đường làm kịch bản thiếu thật.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.980, person id=3 có visibility 1.000, box người 45×129 px: giữ. Có 3 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Đặt xe theo transform mặt đường tại khúc cua; bổ sung mức ánh sáng thấp hơn và thử mưa 60–70 để tránh cảnh giống đường khô.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- **Hiện trạng:** Đường rộng và trống, tường gạch cùng cây lá vàng nằm bên phải; người nhỏ hơn so với nhiều ảnh khác, ở trước nửa đầu xe. Có vùng mặt đường phản sáng nhưng không thấy rõ mưa; hai bánh xe tiếp xúc không thuyết phục.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.989, person id=3 có visibility 1.000, box người 38×115 px: giữ. Có 1 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Giữ cỡ người nhỏ này làm biến thể khoảng cách, bổ sung người thứ hai bị khuất và lấy ảnh khi xe nền đi vào vùng camera.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- **Hiện trạng:** Xe buýt áp gần camera, chiếm phần lớn bề ngang; người ở trước bánh sau phía trái. Nền là dãy nhà cao với cửa cuốn, ánh sáng khá đồng đều dù trời tối. Mưa và giao thông nền chưa rõ, bánh xe có vẻ không chạm đường.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.978, person id=3 có visibility 1.000, box người 52×146 px: giữ. Có 34 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Lùi camera hoặc xe thêm 2–3 m, giữ FOV 90 độ; lấy thêm người ở đầu xe phía phải để tránh lặp vị trí trước bánh sau.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- **Hiện trạng:** Xe buýt ở cạnh tường đá phải có đốm đèn sáng; có hai mảnh ô tô lộ ra phía trái/dưới gầm. Người chính giữa ảnh rõ nhưng đường vắng. Có màn tối mờ phía xa, song chưa đủ khẳng định mưa rõ như yêu cầu.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.989, person id=3 có visibility 1.000, box người 36×113 px: giữ. car id=2: 80×6 px, visibility 0.028; lọc khỏi tập box thông thường vì quá nhỏ/mỏng. car id=17: 23×29 px, visibility 0.265; giữ như ca che khuất, bật occluded. Có 24 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Dịch xe nền để hiện ít nhất 30–50% thân xe; điều chỉnh đèn pha giảm đốm cháy sáng trên tường và bổ sung mưa nhìn thấy.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- **Hiện trạng:** Người đi ở trước nửa sau xe, xe đỏ chạy ở nền phải và bị cắt bởi mép ảnh. Bối cảnh tường đá tương tự ảnh 04, mật độ quan sát nhỉnh hơn các ảnh chỉ có bus/person. Đường phản sáng nhưng xe buýt vẫn nổi.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.987, person id=3 có visibility 1.000, box người 48×140 px: giữ. car id=14: 181×59 px, visibility 0.968; giữ, lưu ý biên ảnh nếu bị cắt. Có 30 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Dời camera sang phải nhẹ hoặc lấy frame sớm hơn để xe đỏ không bị cắt; thay người mẫu/quần áo và bổ sung mức che khuất.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- **Hiện trạng:** Người gần đầu xe phía phải, đứng sát vệt đường cạnh tường đá; phần lớn đường phía trước trống. Đèn đường phản chiếu thành vệt sáng, nhưng mưa rơi chưa rõ. Xe chiếm ngang đường đúng S-01, người đã lộ toàn bộ.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.981, person id=3 có visibility 0.999, box người 38×122 px: giữ. Có 41 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Lấy thêm frame ngay trước thời điểm này với người còn khuất sau đầu xe; thêm khoảng cách xe 10, 12 và 15 m để đa dạng kích thước.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- **Hiện trạng:** Có hai người: người chính cạnh bánh trước và người áo xanh đứng trên vỉa hè phải, gần camera hơn. Cảnh có nhà, bụi cây và thùng rác, phong phú hơn ảnh chỉ một người; tuy vậy cả hai đều hiện rõ, không có người khuất sau xe.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.978, person id=3 có visibility 0.999, box người 48×145 px: giữ. person id=7: 53×187 px, visibility 1.000; giữ, lưu ý biên ảnh nếu bị cắt. Có 4 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Giữ người vỉa hè làm đối tượng phụ, đưa một người khác ra sau đầu xe để tạo ca che khuất; giảm cường độ đèn chiếu cây để cân bằng sáng.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- **Hiện trạng:** Người ở trước bánh sau, xe buýt chiếm ngang gần hết đường, nền là hàng rào gạch và nhà mái ngói. Mặt đường phản sáng dưới trời tối nhưng không thấy rõ hạt mưa. Bánh xe nổi tạo sai khác vật lý dễ nhận ra.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.984, person id=3 có visibility 1.000, box người 53×148 px: giữ. Có 1 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Sửa điểm đặt xe trên mặt đường, thay vị trí bắt đầu của người sang đầu xe; bổ sung nền khác thay vì chỉ đổi nhẹ camera.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- **Hiện trạng:** Xe buýt lớn ở gần camera, người đi trước phần giữa–đầu xe; có vạch mũi tên rẽ phải dưới xe và hàng rào trắng bên phải. Cảnh đúng kiểu đường đô thị ban đêm, nhưng xe chắn đường với bánh lơ lửng và mưa chưa rõ.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.986, person id=3 có visibility 1.000, box người 52×163 px: giữ. Có 26 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Lấy thêm frame trước/sau động tác băng qua ở nút rẽ; tránh đặt bánh lên vạch mà không có tiếp xúc đường, thêm đèn hậu xe nền.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- **Hiện trạng:** Bối cảnh giao lộ có đèn tín hiệu đỏ và nhà gạch đỏ; người gần giữa ảnh khá mảnh theo góc nhìn ngang. Đường có phản chiếu, xe buýt chắn qua nút giao nhưng không có xe khác hiện rõ. Không thể suy ra chuyển động từ một frame.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.988, person id=3 có visibility 1.000, box người 27×126 px: giữ. Có 4 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Bổ sung xe chờ đèn ở hai nhánh giao lộ, lấy chuỗi người trước/trong/sau khi vượt đầu xe; thay hướng đi để có tư thế khác.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- **Hiện trạng:** Đoạn đường dưới cầu thép sáng đèn; người trước bánh đầu xe, cột trụ phía phải và nhà gạch tạo nhiều cạnh nền. Xe buýt vẫn có khoảng hở bánh–đường, mưa khó quan sát dưới mái. Đúng bố cục bus/person nhưng lệch bối cảnh ngoài trời của đêm mưa.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.986, person id=3 có visibility 1.000, box người 41×128 px: giữ. Có 14 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Giảm tỷ lệ ảnh dưới cầu trong lô, giữ làm ca nền phức tạp; bố trí người bị đầu xe che một phần và lấy thêm cảnh ngoài cầu.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- **Hiện trạng:** Ở giao lộ, ô tô tối màu lộ phía trái xe buýt, người đi trước bánh sau; đèn xe tạo phản chiếu rõ trên đường. Xe buýt rất lớn, vẫn có cảm giác nổi. Có giao thông nền nhưng người chính hiện trọn vẹn, chưa có che khuất như ca hiếm.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.985, person id=3 có visibility 1.000, box người 54×154 px: giữ. car id=2: 6×2 px, visibility 0.001; lọc khỏi tập box thông thường vì quá nhỏ/mỏng. car id=4: 129×77 px, visibility 0.580; giữ như ca che khuất, bật occluded. Có 1 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Giữ ô tô bị che vừa làm ca khó, thu thêm lúc nó hiện rõ hơn; đổi vị trí xe buýt để người đi ra từ phía khuất thay vì luôn đi trước thân xe.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- **Hiện trạng:** Cột cầu trái che một phần đáng kể đuôi xe; người đi trước đầu xe trong vùng tương đối sáng. Tường gạch trắng và đèn hầm chiếm nền, trời/mưa gần như không quan sát được. Che khuất nằm ở xe buýt chứ không phải người chính.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.862, person id=3 có visibility 1.000, box người 44×137 px: giữ. Bus có phần bị vật nền che: giữ box theo phần hiện ra, không tô nhãn lên cây/cột. Có 19 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Giữ biến thể cột che bus nhưng dời một điểm chụp ra cửa hầm; bổ sung người ló ra từ sau xe và giảm ánh sáng đèn hầm bị gắt.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- **Hiện trạng:** Xe buýt trước nhà gạch đỏ dưới cầu thép, người ở giữa lòng đường và hiện trọn vẹn. Nền và mặt đường được chiếu sáng khá mạnh; không thấy rõ mưa dưới mái. Bánh xe có khoảng hở nên chưa đạt độ thật của mô phỏng.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.984, person id=3 có visibility 1.000, box người 49×153 px: giữ. Có 1 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Chụp thêm ngoài vùng cầu, thay quần áo/người mẫu và chỉnh cao độ bus; giữ một ảnh đại diện thay vì nhiều frame gần giống cùng nền.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- **Hiện trạng:** Cột lớn giữa ảnh che phần giữa xe buýt, người đi ngay phía trước cột trong vùng rất tối. Xe vẫn nhận ra ở hai phía cột; đường hầm cong phản sáng nhưng không thể hiện mưa ngoài trời. Người tối không đồng nghĩa bị vật khác che.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.660, person id=3 có visibility 1.000, box người 53×150 px: giữ. Bus có phần bị vật nền che: giữ box theo phần hiện ra, không tô nhãn lên cây/cột. Có 1 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Giữ ảnh làm ca thiếu sáng với vật cản; lấy thêm frame sau khi người rời bóng cột, và giới hạn tỷ lệ ảnh hầm khoảng 10–20% lô.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- **Hiện trạng:** Ảnh tối rõ hơn nhiều ảnh khác, có vạch sang đường tiền cảnh, người gần đầu xe và một ô tô đỏ phía phải. Tường cây và nhà xa tạo bối cảnh giao lộ; mặt đường ướt hợp S-01 hơn, nhưng người vẫn không bị che và bánh xe trông nổi.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.987, person id=3 có visibility 1.000, box người 33×117 px: giữ. car id=2: 3×3 px, visibility 0.002; lọc khỏi tập box thông thường vì quá nhỏ/mỏng. car id=6: 57×36 px, visibility 0.457; giữ như ca che khuất, bật occluded. Có 13 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Giữ ca tương phản thấp tại vạch sang đường; thêm đèn đường vừa đủ thấy chân người và lấy các mức người lộ 25%, 50%, 100%.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- **Hiện trạng:** Dưới cầu thép, người đứng gần giữa ảnh trước bánh sau; xe buýt che gần hết nền đường, chỉ còn ô tô rất nhỏ ở xa trái. Ánh sáng vàng mạnh và đường phản chiếu, mưa khó thấy. Cấu trúc cảnh lặp với ảnh 20/23.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.987, person id=3 có visibility 1.000, box người 48×146 px: giữ. car id=4: 9×4 px, visibility 1.000; lọc khỏi tập box thông thường vì quá nhỏ/mỏng. Có 4 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Loại bớt frame gần trùng cảnh cầu, thay bằng tuyến đường ngoài trời; kéo xe nền đến gần camera để đạt kích thước có ích cho nhận diện.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- **Hiện trạng:** Cột/vách trái che đuôi xe, người sát rìa cột trong bóng tối; tường đá nghiêng bên phải tạo lối đường hẹp. Xe buýt hiện rõ phần đầu, nhưng ảnh ít dấu hiệu mưa và xe vẫn có cảm giác nổi. Đây là ca thiếu sáng, chưa phải người khuất sau bus.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.797, person id=3 có visibility 1.000, box người 29×131 px: giữ. Bus có phần bị vật nền che: giữ box theo phần hiện ra, không tô nhãn lên cây/cột. Có 12 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Dịch điểm chụp ra khỏi cột 0,5–1 m, lấy cả frame người còn bị cột che và frame đã lộ; thêm nguồn sáng nền dịu để tách người khỏi bóng.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- **Hiện trạng:** Người chính gần đầu xe phía phải, người thứ hai đứng xa trên vỉa hè phải cạnh tòa nhà. Xe buýt nằm ngang đường và bánh vẫn nổi; trời tối nhưng mặt đường sáng khá đều, chưa thấy mưa rõ. Đa người là điểm tốt song cả hai gần như không bị che.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.980, person id=3 có visibility 1.000, box người 53×152 px: giữ. person id=29: 40×92 px, visibility 0.999; giữ, lưu ý biên ảnh nếu bị cắt. Có 35 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Giữ cặp người ở hai khoảng cách, cho người phụ đi từ sau xe thay vì đứng hoàn toàn ngoài vùng che; bổ sung mưa và giảm nền nhà lặp.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- **Hiện trạng:** Giao lộ có đèn tín hiệu và cột đèn cao bên phải, người trước bánh sau ở gần tâm ảnh. Xe buýt che ngang đường, nền khá trống và mặt đường chỉ phản sáng nhẹ. Người và bus là hai đối tượng nổi bật, chưa thấy mưa rõ hoặc ca che khuất người.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.982, person id=3 có visibility 1.000, box người 40×131 px: giữ. Có 10 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Thêm ô tô chờ ở nhánh giao lộ, đổi hướng băng qua và thời điểm bắt đầu; hạ bus đúng mặt đường và tăng mức mưa thử nghiệm.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- **Hiện trạng:** Xe buýt trước tường đá có vùng sáng mạnh bên phải, người trước bánh đầu xe; một mảnh ô tô lộ dưới đuôi xe. Đường có phản chiếu đèn nhưng bố cục giống ảnh 13/15, mưa chưa rõ. Vẫn thiếu người bị bus che và tiếp xúc bánh thật.
- **Nhận xét nhãn:** Overlay bám được phần thân xe và người ở ảnh này; bus id=1 có visibility 0.985, person id=3 có visibility 1.000, box người 38×117 px: giữ. car id=2: 81×11 px, visibility 0.094; lọc khỏi tập box thông thường vì quá nhỏ/mỏng. Có 34 đối tượng không có pixel nhìn thấy: không tạo box. Chưa thấy thiếu vật thể rõ ràng thuộc ba lớp ở ngoài vùng kính xe; các hình người qua kính tối cần quy ước riêng, không kết luận thiếu chỉ từ bóng mờ.
- **Cần cải thiện kịch bản:** Thay vị trí camera hoặc tuyến đường thay vì chỉ dịch người; cho ô tô phía sau hiện 30–60% và lấy thêm frame người còn khuất ở đầu bus.

## Tổng kết cả lô

### 3 vấn đề lặp lại nhiều nhất

1. **Tiếp xúc xe buýt–mặt đường không thuyết phục:** nhiều ảnh có bánh như lơ lửng, ví dụ 01, 05, 09, 18, 23. Cần kiểm tra transform theo mặt đường, collision và cho mô phỏng ổn định trước khi thu. Không suy diễn nguyên nhân kỹ thuật duy nhất chỉ từ RGB.
2. **Thiếu che khuất của người chính và thiếu đa dạng:** person id=3 có visibility từ 0.999 đến 1.000 ở cả 30 ảnh; chủ yếu cùng một người mẫu trước hông xe. Chỉ ảnh 16 và 28 có thêm người nhìn thấy. Nhiều cảnh tường đá/cầu lặp lại, nên lô chưa thể hiện tốt mục tiêu người xuất hiện bất ngờ từ sau xe buýt.
3. **Đêm mưa chưa thể hiện nhất quán:** trời tối và đường phản chiếu khá thường gặp, nhưng mưa rơi không rõ; nhóm ảnh hầm/cầu (08, 20, 22–24, 26–27) bị ánh sáng mái che chi phối. Ảnh 25 là ví dụ tương phản thấp hữu ích hơn. Không suy từ “không thấy hạt mưa” thành chắc chắn tham số mưa bằng 0.

### Tình huống còn thiếu

- Người chính bị bus che 25–75%, vừa ló ra, rồi lộ hoàn toàn; người tầm vóc thấp, trẻ em, quần áo và hướng đi khác nhau.
- Cảnh Việt Nam, ngõ hẹp, xe đỗ, sương mù/ngược sáng và giờ tan tầm đông người. Đây là nội dung cần bù bằng 5 nhóm ảnh AI.
- Ô tô hiện đủ lớn: nhiều car chỉ là mảnh 3×3, 6×2 hoặc 77×5 px. Số actor spawn không đồng nghĩa số đối tượng quan sát được; không yêu cầu đủ 40 xe/20 người trong mỗi khung.
- Nhiều khoảng cách và góc xe, mưa với phản xạ/splash rõ nhưng vẫn nhận ra người. Cần cả ca dễ và ca khó, tránh toàn ảnh quá tối.

### Đề xuất kịch bản cho lần chạy sau

- **Sửa vật lý trước:** xác nhận lốp chạm đường, bus không xuyên vỉa hè/cây/cột; cho xe ổn định trước khi capture. Giữ một nhánh cấu hình S-01 gốc làm đối chứng.
- **Người và che khuất:** lấy chuỗi trước–trong–sau khi người xuất hiện ở đầu bus. Nhắm khoảng 1/3 frame visibility 0.2–0.5, 1/3 từ 0.5–0.9, còn lại trên 0.9; không tạo box cho người hoàn toàn khuất.
- **Camera/vị trí:** giữ cấu hình gốc cho baseline; các lần chạy bổ sung thử bus 10/12/15 m, góc 70/85/90 độ và dịch camera ngang ±0.3 m. Đây là giá trị đề xuất, không phải tham số đã đo từ lô.
- **Thời tiết:** so sánh mưa 42/65/80 và mặt trời −8/−12 độ, kiểm tra wetness/puddles và ánh sáng trong ảnh; tránh chỉ tăng mưa mà người chìm hoàn toàn. Giới hạn cảnh dưới mái che khoảng 10–20%.
- **Giao thông và đa dạng:** điều chỉnh spawn để có car thực sự xuất hiện trong FOV, đổi người mẫu/quần áo/nền, tránh lấy quá nhiều frame liền kề; khi chia train/validation phải tách theo chuỗi/cảnh để hạn chế ảnh gần trùng lọt sang hai tập.
- **QC nhãn:** giữ mask nguồn để truy vết; với tập detection lọc mảnh nhỏ dưới khoảng 20×20 px, rà riêng car che khuất mạnh và giữ một tập ca khó. Không đổi nhãn mô phỏng gốc chỉ để đạt ngưỡng lọc.
