# Motorlance กทม.

แผนที่จุดมอเตอร์ไซค์พยาบาลฉุกเฉิน (Motorlance) ของโรงพยาบาลในสังกัดสำนักการแพทย์ กรุงเทพมหานคร — ศูนย์เอราวัณ

- 11 ทีม · 39 จุด (ข้อมูลพิกัด ณ 15 ต.ค. 2569)
- แตะบนแผนที่เพื่อดูว่ามี Motorlance ในระยะ 3 กม. กี่จุด และจุดไหนใกล้ที่สุด
- หน้าจอ "รายชื่อตามโรงพยาบาล" (ลิงก์ตรง `#hospitals`) แยก Motorlance ตามโรงพยาบาลต้นสังกัด พร้อมที่อยู่ระดับแขวง/เขต พิกัด และลิงก์ Google Maps
- แท็บงานพิเศษ (เช่น ลอยกระทง) อ่านข้อมูลจาก Google Sheet ที่ admin แก้ได้เองโดยไม่ต้องใช้ GitHub (ดู [docs/ADMIN-GUIDE.md](docs/ADMIN-GUIDE.md))
- ลิงก์แชร์งานพิเศษ (ใช้ได้ทุกงาน): https://chuchubankblanc.github.io/motorlance_erawan_2570/standby/ · ลิงก์เดิมงานลอยกระทง 2569: https://chuchubankblanc.github.io/motorlance_erawan_2570/loy2569/
- แท็บ "ลอยกระทง 24 พ.ย." (ลิงก์ตรง `#loykrathong`) จุด standby รถพยาบาล 8 จุด, รถ ALS โรงพยาบาลประจำจุดงาน 5 คัน Motorlance เวรบ่าย 8 ทีม 12 จุด และเขตลำน้ำ HYDROLANCE (เรือการแพทย์ฉุกเฉิน) 2 ช่วงของแม่น้ำเจ้าพระยา บนภาพดาวเทียม Esri World Imagery
- ปุ่ม "แสดงรัศมี 3 กม. ทุกจุด" เพื่อดูพื้นที่ที่ครอบคลุม / ยังไม่ครอบคลุม

ระยะทางที่แสดงเป็นระยะเส้นตรง ระยะวิ่งจริงจะไกลกว่า

## อัปเดตข้อมูล
ข้อมูลแท็บงานพิเศษแก้ใน Google Sheet ตาม [docs/ADMIN-GUIDE.md](docs/ADMIN-GUIDE.md) (ไม่ต้องใช้ GitHub หรือ Claude Code) ส่วนการแก้โค้ดดูภาคผนวกของคู่มือ และ template สำหรับงานถัดไปใน [docs/TEMPLATE-standby-map-loykrathong-2569.md](docs/TEMPLATE-standby-map-loykrathong-2569.md)

## แม่น้ำเจ้าพระยา
เส้นกึ่งกลางแม่น้ำได้จากแนวเขตปกครองที่ลากตามกลางลำน้ำ: `python3 source/river.py <districts.geojson> river.json`
