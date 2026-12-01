# Checklist

**Mở 08:00 ngày 01/12/2026 · Đóng 12:00 ngày 02/12/2026.**

## Chuẩn bị
- [x] Fork repo (public), clone, `pip install -r requirements.txt`
- [x] Đọc `SCENARIO.md`

## Phần 1 · CARLA (50 điểm)
- [x] Đủ 30 ảnh, mỗi ảnh có **Hiện trạng**, **Nhận xét nhãn** và **Cần cải thiện kịch bản**
- [x] Nhận xét riêng theo từng ảnh, có đối chiếu với kịch bản S-01
- [x] Tổng kết cả lô: 3 vấn đề lặp lại, tình huống còn thiếu, đề xuất lần chạy sau

## Phần 2 · Ảnh AI (50 điểm)
- [x] 20–30 ảnh trong `ai_images/`, đủ 5 nhóm, mỗi nhóm ít nhất 4 ảnh
- [x] Gán box `person`, `car`, `bus`; có `ai_images/boxes.xml`
- [x] `report/ai_images.md`: model, prompt, số ảnh sinh và giữ, lỗi thường gặp, so với CARLA

## Nộp
- [x] `git push`, mở repo trên GitHub thấy đủ file
- [x] Repo **public**, không có token hay thông tin cá nhân
- [ ] Dán link repo lên LMS trước hạn

## Kết quả thực hiện

- CARLA: đã nhận xét 30 ảnh và tổng kết cả lô.
- AI: 20 ảnh mới, đủ 5 nhóm × 4 ảnh; 159 box (105 person, 38 car, 16 bus).
- Đã ghi công cụ, 20 prompt thực tế, số ảnh giữ/loại và hạn chế trong report.
- Kiểm tra lại: `python -X utf8 scripts/validate_submission.py --overlays`.
- Công cụ mở lại nhãn: `python -X utf8 scripts/label_ai.py --resume ai_images/boxes.xml`.
- Nộp LMS chưa thực hiện: chưa có URL/phiên LMS kết nối trong phiên làm bài.
