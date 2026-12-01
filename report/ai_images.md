# Ảnh sinh bằng AI

## Công cụ và quy trình

- **Công cụ:** OpenAI ImageGen tích hợp trong phiên làm bài. Công cụ không trả mã model/version hoặc seed, vì vậy không ghi giả một mã model như Stable Diffusion hay một seed không được cung cấp.
- **Ngày thực hiện:** 01/12/2026 (giờ Việt Nam).
- **Nguồn ảnh:** sinh mới từ prompt văn bản; không dùng ảnh fallback có sẵn trong class pack, không lấy ảnh Internet và không biến ảnh CARLA thành ảnh AI bằng đổi tên.
- **Số yêu cầu sinh:** 21; 20 yêu cầu thành công tạo 20 ảnh, 1 yêu cầu đầu bị công cụ từ chối và không tạo file ảnh. Prompt G1 sau đó được diễn đạt rõ thành cảnh giáo dục an toàn, có phụ huynh đi cùng và giao thông dừng.
- **Số ảnh sinh ra:** 20. **Giữ:** 20. **Loại sau khi sinh:** 0. Không có ảnh hỏng nặng đến mức phải loại sau khi kiểm tra; lỗi nhẹ và lệch prompt được ghi trong bảng bên dưới.
- **Phân bố:** 5 nhóm × 4 ảnh = 20 ảnh. Ảnh PNG gốc được giữ nguyên kích thước đầu ra (xem manifest), không cắt một ảnh thành nhiều mẫu để đủ số lượng.
- **Gán nhãn:** trợ lý AI xem từng ảnh, đặt tọa độ box và rà lại overlay; soi vùng nhỏ khi khó phân biệt người với cây/xe đỗ, rồi xuất bằng hàm `simkit.cvat.write_xml` có sẵn. Không tuyên bố đã có người dùng kiểm duyệt thủ công.
- **Lưu vết:** [generation_manifest.json](generation_manifest.json) chứa prompt đầy đủ theo từng ảnh, kích thước và SHA-256. Không lưu đường dẫn máy cá nhân hoặc thông tin xác thực vào manifest.

## Số lượng và quy tắc nhãn

| Nhóm | Tình huống | Số giữ |
|---|---|---:|
| G1 | Trẻ xuất hiện từ sau/cạnh xe buýt đỗ, có phụ huynh đi cùng | 4 |
| G2 | Đêm mưa, người băng qua đường | 4 |
| G3 | Ngõ hẹp ban ngày, người và xe đỗ | 4 |
| G4 | Sương mù hoặc ngược sáng | 4 |
| G5 | Giờ tan tầm đông đúc | 4 |

Nhãn xuất ở [boxes.xml](../ai_images/boxes.xml), định dạng CVAT for images 1.1, task `Day17-ai-images`.

- `person`: người đi bộ, trẻ em, người lái xe hai bánh; bao cả phần người nhìn rõ qua kính khi đủ lớn.
- `car`: ô tô con, taxi, van; `bus`: xe buýt, xe khách, xe đưa đón học sinh.
- Không gán xe máy/xe đạp, ô, phản chiếu của người trên đường hoặc bóng mờ không đủ nhận dạng. Hành lý mang sát người nằm trong box khi đi liền với silhouette; không mở box bao cả tán ô.
- Mỗi vật một box theo phần nhìn thấy, không suy đoán phần cơ thể sau xe. Bật `occluded` khi bị người/xe/kính/ô che; cắt box tại biên và gắn `truncated` khi cần.
- Bỏ qua vật quá nhỏ: box phần nhìn thấy phải có cả chiều rộng và cao ít nhất khoảng 20 px trên ảnh gốc. Đây là quy ước thực hiện ngưỡng xấp xỉ trong đề.
- **Tổng:** 159 box: 105 `person`, 38 `car`, 16 `bus`.

## Nhận xét từng ảnh

| Ảnh | Box | Nhận xét và quyết định |
|---|---:|---|
| [g1_01.png](../ai_images/g1_01.png) | 4 | Xe đưa đón học sinh bên phải, trẻ và phụ huynh ở phía sau/bên cạnh xe; giữ như ca đã lộ rõ. Mức che khuất nhẹ hơn ý tưởng ban đầu, chưa phải trẻ bất ngờ lao ra đường. |
| [g1_02.png](../ai_images/g1_02.png) | 4 | Xe buýt trái che một phần trẻ đang cùng phụ huynh bước qua vạch; bổ sung đúng ca người nhỏ bị xe che. Xe đỏ cắt biên phải, gắn truncated. |
| [g1_03.png](../ai_images/g1_03.png) | 4 | Trẻ và phụ huynh đã đi qua đầu xe buýt phải; giữ làm ca lộ gần toàn thân để so với ảnh 02. Không gán nhãn các bóng phản chiếu trên kính. |
| [g1_04.png](../ai_images/g1_04.png) | 5 | Xe buýt trường học trái, trẻ sát mép đầu xe bị che một phần; đường ướt và phụ huynh phía sau. Xe con phải cắt khung; ô tô rất xa/nhỏ được bỏ qua theo ngưỡng. |
| [g2_01.png](../ai_images/g2_01.png) | 7 | Mưa đêm rõ, người cầm ô đỏ ở giữa đường, xe trắng cắt trái và bus ở phải. Đèn xe máy xa có thể nhầm với vật thể; chỉ gán người lái đủ lớn và phân biệt được. |
| [g2_02.png](../ai_images/g2_02.png) | 8 | Hai người mặc áo mưa tím/xanh trước xe bus xanh và ô tô đen; có người ở quán phía phải. Mưa, bề mặt ướt phù hợp nhóm G2; hình chân/áo mưa vẫn có độ mượt của ảnh sinh. |
| [g2_03.png](../ai_images/g2_03.png) | 14 | Người ô xanh, xe đỏ trái, van trắng phải và bus giữa nền; nhận đúng van là car. Nhiều người lái xe máy xa chỉ giữ khi đủ kích thước và thấy rõ người. |
| [g2_04.png](../ai_images/g2_04.png) | 10 | Hai người dùng ô đen chồng lên nhau; gán hai box riêng, bật occluded. Bus vàng và xe bạc rõ, phản chiếu mạnh nhưng không gán hình phản chiếu thành người. |
| [g3_01.png](../ai_images/g3_01.png) | 6 | Ngõ hẹp, hai xe đỗ hai bên, người gần và người xa; có người áo vàng bị khuất sau người phía trước. Giữ để tăng đa dạng kích thước và che khuất. |
| [g3_02.png](../ai_images/g3_02.png) | 5 | Ngõ nắng, van trái và sedan phải, hai người giữa ngõ, một người ở cửa. Nhãn van thuộc car; người rất xa nhỏ phía sau bỏ qua. |
| [g3_03.png](../ai_images/g3_03.png) | 7 | Ngõ có xe xanh bên trái, một đầu người nhô sau xe, người áo hồng gần, người quay lưng và người xa. Giữ ca chỉ thấy đầu nhưng box phần hiện vẫn đủ ngưỡng. |
| [g3_04.png](../ai_images/g3_04.png) | 7 | Ngõ sau mưa, van trái và hatchback đỏ phải; người sát biên phải bị xe che nửa dưới. Gán phần thân nhìn thấy, không suy đoán chân sau xe. |
| [g4_01.png](../ai_images/g4_01.png) | 3 | Sương mù đường ngoại ô, xe khách cam và sedan tối, người áo xanh gần phải. Người đi xe máy rất xa mờ và nhỏ bị bỏ qua. |
| [g4_02.png](../ai_images/g4_02.png) | 8 | Sương mù đô thị, bus xanh và sedan trắng, hai người vỉa hè phải. Một số người lái xe máy đủ lớn vẫn được gán person dù nền tương phản thấp. |
| [g4_03.png](../ai_images/g4_03.png) | 9 | Ngược sáng mạnh, người băng qua dạng silhouette, bus xanh phải và sedan giữa. Giữ để bổ sung tách hình trong ánh sáng khó; nắng chói làm mất một phần chi tiết nền. |
| [g4_04.png](../ai_images/g4_04.png) | 4 | Sương mù, minibus vàng, ô tô đỏ và hai người ở hai khoảng cách. Nền mờ nhưng vật thể chính còn nhận diện được, không dùng ảnh mù trắng hoàn toàn. |
| [g5_01.png](../ai_images/g5_01.png) | 13 | Giờ tan tầm với bus xanh, ba ô tô rõ, người băng qua và người lái xe hai bánh. Giữ ca mật độ cao; rà người gần khe giữa các xe. |
| [g5_02.png](../ai_images/g5_02.png) | 14 | Bus đỏ, sedan giữa, van phải, người băng qua và người đi vỉa hè. Nhiều box person chồng nhau do phối cảnh; không gộp nhiều người vào một box. |
| [g5_03.png](../ai_images/g5_03.png) | 13 | Ngã tư cuối chiều, bus xanh, taxi vàng, ô tô và nhiều người lái xe máy. Bối cảnh giàu chi tiết Việt Nam nhưng biển số/chữ là chi tiết do AI sinh, không phải dữ kiện địa lý xác thực. |
| [g5_04.png](../ai_images/g5_04.png) | 14 | Giờ xanh tối, bus trái cắt biên, sedan đỏ, van phải, nhóm người qua đường và người đi xe máy. Có người nhìn thấy qua kính bus: gán phần hiện rõ và bật occluded; bóng mờ không đủ căn cứ thì bỏ qua. |

## Lỗi và hạn chế quan sát được

- **Khả năng bám prompt chưa tuyệt đối:** G1_01 thiên về trẻ đã hiện rõ cạnh đuôi xe; G1_02/G1_04 có che khuất rõ hơn. Một số ảnh đổi màu xe, số người hoặc không giữ chính xác vị trí trái/phải. Nhãn được vẽ theo ảnh thực tế, không theo vật thể được yêu cầu trong prompt.
- **Chi tiết chữ và hình học nhỏ:** biển số, số tuyến, chữ cửa hàng và nét mặt/ngón tay nhỏ có thể thiếu nhất quán. Không dùng chữ/biển số sinh làm nhãn OCR hoặc bằng chứng địa điểm thật.
- **Mưa/ánh sáng có tính minh họa:** vệt mưa và phản chiếu đôi lúc quá đều hoặc đẹp; ngược sáng làm vùng trời cháy và giảm chi tiết. Giữ vì vật thể chính còn nhận ra, nhưng không coi là đo lường vật lý.
- **Ca đông người:** vật thể xa dễ hòa vào xe máy, tán cây và bảng hiệu; đã soi crop để bỏ nhãn nhầm, vẫn cần người đánh giá kiểm tra lại nếu dùng cho huấn luyện thực tế.
- **Chưa có ground truth mô phỏng:** không có depth, mask instance, visibility định lượng hay chuỗi thời gian. Cờ occluded của ảnh AI là nhận xét từ ảnh, không phải visibility tính bằng pixel như CARLA.

## So với CARLA

| Khía cạnh | CARLA trong lô nhận | Bộ ảnh AI này |
|---|---|---|
| Bối cảnh | Nhiều cảnh tường đá, cầu/hầm và một bus/người mẫu lặp | Nhà phố Việt Nam, ngõ, trường học, sương mù, mưa và giao thông đông |
| Người/che khuất | Người chính có visibility gần 1 ở toàn bộ 30 ảnh | Có trẻ em, người khác trang phục, người bị bus/xe/người khác che |
| Tiếp xúc đường | Nhiều ảnh có cảm giác bus nổi | Xe chính nhìn có tiếp xúc đường tự nhiên hơn, vẫn phải kiểm tra từng ảnh |
| Nhãn | Có mask, instance ID và visibility tính từ mô phỏng | Box từ quan sát, thiếu thông tin 3D và không bảo đảm ground truth tuyệt đối |
| Điều khiển/tái lập | Có cấu hình kịch bản và seed yêu cầu | Có prompt và hash để truy vết; không thể cam kết tái tạo đúng pixel do model/seed không được công cụ cung cấp |
| Ứng dụng | Thu dữ liệu có nhãn cấu trúc, cần sửa kịch bản và QC | Bù đa dạng bối cảnh/ca khó, cần rà nhãn và kiểm chứng trên dữ liệu thật |

Bộ AI bổ sung nội dung thiếu của lô CARLA; chưa có thực nghiệm train/evaluate nên không kết luận làm tăng độ chính xác model.

## Prompt đã dùng

Dưới đây là nguyên văn prompt của từng ảnh thành công. Các cụm yêu cầu an toàn, hình học và góc nhìn là ràng buộc sinh ảnh; không được hiểu là kết quả đã luôn đáp ứng hoàn toàn.

### g1_01.png

```text
Photorealistic landscape dashcam image, educational traffic safety dataset, Vietnamese residential street on a bright overcast day. Camera in a stationary car. A small school bus is safely parked at the curb. A child accompanied by a parent is stepping into view from behind the parked bus on the sidewalk, safely separated from traffic. One parked silver sedan across the street. Wide natural street perspective, complete realistic people and vehicles, no collision, no injury, no annotations, no montage, no watermark.
```

### g1_02.png

```text
Photorealistic landscape dashcam photograph for an educational road-safety dataset in Vietnam. Camera in a stopped car. Natural perspective, intact realistic people and vehicles with tires on the ground. Single photograph, no grid, no overlay, no watermark. Quiet residential street in warm afternoon light. A cream minibus parked on the left beside a zebra crossing, viewed diagonally from behind. A parent and school-age child walking together at the crossing from behind the bus, child partially occluded by the bus rear corner. A red car stopped on the right. Calm scene with all traffic stopped and pedestrians safely crossing, Vietnamese houses and overhead cables.
```

### g1_03.png

```text
Photorealistic landscape dashcam photograph for an educational road-safety dataset in Vietnam. Camera in a stopped car. Natural perspective, intact realistic people and vehicles with tires on the ground. Single photograph, no grid, no overlay, no watermark. Overcast Vietnamese residential neighborhood, a blue-and-white small bus safely parked on the right. A school-age child with a backpack and an accompanying adult appearing from behind the front end of the bus at a marked pedestrian crossing, both plainly visible. White sedan stopped farther left, no moving traffic, trees and narrow shop houses.
```

### g1_04.png

```text
Photorealistic landscape dashcam photograph for an educational road-safety dataset in Vietnam. Camera in a stopped car. Natural perspective, intact realistic people and vehicles with tires on the ground. Single photograph, no grid, no overlay, no watermark. Vietnamese neighborhood school street after light rain, a yellow minibus parked on the left side. A school-age child and adult appearing from behind the minibus beside a marked pedestrian crossing, the child's lower leg partly hidden by the bus corner. A gray sedan waiting on the right, wet road and cloudy daylight, safe calm scene with stopped traffic.
```

### g2_01.png

```text
Use case: photorealistic-natural. One landscape 16:9 documentary dashcam photograph from a stationary vehicle, Vietnamese road dataset. Natural wide angle, realistic intact people and vehicles, believable road contact and proportions, no crash, no injury, no montage, no bounding boxes, no watermarks. Hanoi street at night in heavy rain. One adult with a red umbrella crossing a zebra crossing, a white sedan waiting on left, a blue city bus stopped on right farther back, wet asphalt reflecting street lamps. Visible rain streaks, modest glare, Vietnamese shop houses.
```

### g2_02.png

```text
One photorealistic landscape 16:9 dashcam photograph from a stationary car in Vietnam, natural wide-angle driver-height view, physically plausible people and road vehicles, no collision, no injury, no collage, no annotations, no watermark. Hanoi at night, heavy rain, two adults in raincoats walking across a zebra crossing from right to left. A green city bus stopped in left middle ground, a black sedan waiting on right, small Vietnamese storefronts with warm light, raindrops and wet asphalt reflections, realistic modest glare.
```

### g2_03.png

```text
One photorealistic landscape 16:9 dashcam photograph from a stationary car in Vietnam, natural wide-angle driver-height view, physically plausible people and road vehicles, no collision, no injury, no collage, no annotations, no watermark. Ho Chi Minh City at night in heavy rain. A single adult holding a blue umbrella walking across the road in foreground center, a red sedan stopped on left and white van stopped farther right, a blue bus in middle distance. Wet street reflections and visible rain, Vietnamese shop houses, clear silhouettes.
```

### g2_04.png

```text
One photorealistic landscape 16:9 dashcam photograph from a stationary car in Vietnam, natural wide-angle driver-height view, physically plausible people and road vehicles, no collision, no injury, no collage, no annotations, no watermark. Vietnamese city street after dark, pouring rain seen in headlights. Two adult pedestrians, one carrying a black umbrella, on marked crossing, one person partially overlapping the other. A yellow city bus stopped on right, silver sedan left, warm street lamps, puddles, realistic low-light camera exposure.
```

### g3_01.png

```text
Use case: photorealistic-natural. One landscape 16:9 documentary dashcam photograph from a stationary vehicle, Vietnamese road dataset. Natural wide angle, realistic intact people and vehicles, believable road contact and proportions, no crash, no injury, no montage, no bounding boxes, no watermarks. Narrow Vietnamese alley in daytime, two parked cars one silver on left and one white on right, three adults walking at different distances, overhead cables, old plaster shop houses, natural soft light. Vehicles parked entirely on the sides leaving a passable lane.
```

### g3_02.png

```text
Photorealistic single landscape 16:9 dashcam photograph from a stopped vehicle, Vietnam road object dataset. Natural driver height camera, realistic people anatomy and vehicle geometry, tires touching road. No montage, no labels, no bounding boxes, no watermark. Very narrow Vietnamese alley in sunny daytime, white delivery van parked on left, dark sedan parked on right, two adults walking in the clear middle lane and a third person beside a doorway. Laundry balconies, overhead wires, weathered plaster houses, strong sunlight and shade.
```

### g3_03.png

```text
Photorealistic single landscape 16:9 dashcam photograph from a stopped vehicle, Vietnam road object dataset. Natural driver height camera, realistic people anatomy and vehicle geometry, tires touching road. No montage, no labels, no bounding boxes, no watermark. Narrow Vietnamese residential alley in soft morning light, blue compact car parked left and silver sedan parked right farther away, four adult pedestrians distributed near and far, one person partly hidden by a parked car. Potted plants, metal gates, overhead wires, quiet realistic street.
```

### g3_04.png

```text
Photorealistic single landscape 16:9 dashcam photograph from a stopped vehicle, Vietnam road object dataset. Natural driver height camera, realistic people anatomy and vehicle geometry, tires touching road. No montage, no labels, no bounding boxes, no watermark. Vietnamese alley at midday after rain, small red hatchback parked on right and gray van on left, three adults walking through the lane, one person at the edge of a car partly occluded. Damp paving, compact shops, shaded doorways, restrained realistic colors.
```

### g4_01.png

```text
Use case: photorealistic-natural. One landscape 16:9 documentary dashcam photograph from a stationary vehicle, Vietnamese road dataset. Natural wide angle, realistic intact people and vehicles, believable road contact and proportions, no crash, no injury, no montage, no bounding boxes, no watermarks. Vietnamese suburban road in dense morning fog. One orange bus ahead on right and one dark sedan ahead on left, one adult in a blue jacket walking on the right roadside in foreground. Fog softens background but nearby subjects are clear, wet road, realistic low contrast.
```

### g4_02.png

```text
Photorealistic single landscape 16:9 dashcam photograph from a stopped vehicle, Vietnam road object dataset. Natural driver height camera, realistic people anatomy and vehicle geometry, tires touching road. No montage, no labels, no bounding boxes, no watermark. Vietnamese road in dense fog at dawn, green city bus ahead left and white sedan ahead right, two adults walking on the right roadside near camera, clear enough for annotation. Background buildings fade gradually into mist, flat muted light and natural contrast.
```

### g4_03.png

```text
Photorealistic single landscape 16:9 dashcam photograph from a stopped vehicle, Vietnam road object dataset. Natural driver height camera, realistic people anatomy and vehicle geometry, tires touching road. No montage, no labels, no bounding boxes, no watermark. Vietnamese street with strong low sun straight ahead and moderate atmospheric haze, a blue bus ahead right and dark sedan ahead left, one adult crossing at a zebra crossing, another adult near left curb. Backlit silhouettes with visible body edges, natural lens glare, exposed enough to see vehicles.
```

### g4_04.png

```text
Photorealistic single landscape 16:9 dashcam photograph from a stopped vehicle, Vietnam road object dataset. Natural driver height camera, realistic people anatomy and vehicle geometry, tires touching road. No montage, no labels, no bounding boxes, no watermark. Foggy Vietnamese suburban road in cool early morning, yellow minibus ahead on right, red sedan left, adult in light jacket standing at right roadside and another pedestrian walking farther ahead, both discernible. Moderate visibility, low contrast distant houses and trees, believable camera exposure.
```

### g5_01.png

```text
One photorealistic landscape 16:9 dashcam photograph from a stationary car in Vietnam, natural wide-angle driver-height view, physically plausible people and road vehicles, no collision, no injury, no collage, no annotations, no watermark. Crowded Vietnamese city street at rush hour in late afternoon. A green city bus in right lane, three cars in left and center lanes at different distances, four pedestrians along curbs and crossing at a marked crosswalk. A few motorcyclists in helmets, distinct separated shapes, shop houses, dense traffic but legible composition.
```

### g5_02.png

```text
One landscape 16:9 photorealistic Vietnamese rush-hour street photograph from a stationary dashcam, natural eye-level perspective. Realistic intact people and road vehicles with plausible anatomy, geometry, wheel contact. Crowded but individual foreground objects are separable. No collage, annotations, watermarks, crashes or injuries. Hanoi rush hour under overcast evening light, red city bus ahead left, white van on right, silver sedan center, four pedestrians on sidewalks and one crossing at the zebra crossing. A few helmeted motorcyclists between stopped vehicles, narrow shop houses and overhead wires.
```

### g5_03.png

```text
One landscape 16:9 photorealistic Vietnamese rush-hour street photograph from a stationary dashcam, natural eye-level perspective. Realistic intact people and road vehicles with plausible anatomy, geometry, wheel contact. Crowded but individual foreground objects are separable. No collage, annotations, watermarks, crashes or injuries. Ho Chi Minh City at golden-hour rush hour, blue city bus in right lane, yellow taxi in left lane and two cars farther back, several helmeted scooter riders and four adult pedestrians near sidewalks. Traffic stopped at intersection, bright shopfronts, warm light, marked crossing.
```

### g5_04.png

```text
One landscape 16:9 photorealistic Vietnamese rush-hour street photograph from a stationary dashcam, natural eye-level perspective. Realistic intact people and road vehicles with plausible anatomy, geometry, wheel contact. Crowded but individual foreground objects are separable. No collage, annotations, watermarks, crashes or injuries. Vietnamese city rush hour at blue hour, cream bus on left, red car ahead center, white van right and another dark car farther away, several adult pedestrians at the zebra crossing and a small number of helmeted scooter riders. All traffic stopped, realistic storefront lamps and urban street perspective.
```

## Kiểm tra lại bài nộp

```bash
python -X utf8 scripts/validate_submission.py --overlays
python -X utf8 scripts/label_ai.py --resume ai_images/boxes.xml
```

Lệnh đầu kiểm tra số ảnh/nhóm, ảnh trùng theo SHA-256, box và XML bằng parser của repo, phần nhận xét CARLA, đường dẫn báo cáo và hash trong manifest; đồng thời tạo overlay tại `out/ai_overlays/`. Lệnh thứ hai tạo `out/label_ai.html` để mở và sửa tiếp trong trình duyệt. Kết quả kiểm tra cấu trúc không đồng nghĩa bảo đảm mọi box hoàn hảo; cần kết hợp xem ảnh.
