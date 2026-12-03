# Portfolio challenge (ประเมินด้วยตนเอง)

เลือก 1 งาน: customer churn / forecasting / image classification / research signal จากข้อมูลราคา (ไม่ใช่คำแนะนำลงทุน)

1. เขียน problem statement, label, time of prediction, metric, baseline และ acceptance criteria ก่อนเริ่ม
2. ใช้ dataset ที่มีสิทธิใช้งาน ตรวจ schema, missing, duplicate, distribution และแบ่งข้อมูลอย่างถูกต้อง
3. สร้าง baseline และอย่างน้อย 2 โมเดล เปรียบเทียบด้วย validation/CV โดยไม่แตะ final test
4. ทำ error analysis, learning curves, tuning แบบจำกัด budget; ตรึงโมเดลก่อน final test
5. ทำ artifact, model card, prediction API และ unit/integration tests; log run และเก็บ dependency versions
6. ทำ Dockerfile สำหรับ service (เลือกทำ), CI, monitoring plan, drift simulation และ rollback procedure
7. ส่ง README พร้อมวิธี reproduce จาก fresh environment, ผลการทดลอง, ข้อจำกัด และ demo

## เกณฑ์ประเมิน 100 คะแนน
- การนิยามปัญหาและ baseline 10
- ข้อมูลและการป้องกัน leakage 20
- การทดลองและ validation 20
- การวิเคราะห์ error และข้อจำกัด 15
- การทดสอบและ reproducibility 15
- Deployment, monitoring, rollback 15
- README/model card 5

ผ่านเมื่อได้อย่างน้อย 80 คะแนน และไม่พบ leakage ร้ายแรง; ให้ผู้ทบทวนอีกคนตรวจหากเป็นไปได้ คะแนนนี้ไม่ถูกบันทึกอัตโนมัติใน dashboard

สำหรับ financial time series: ใช้ข้อมูลเรียงเวลา, features ตาม information set, label horizon, purge/gap, walk-forward, spread/commission/slippage, net return, drawdown, turnover และเปรียบเทียบ baseline; ห้ามอ้างผลกำไรจาก toy backtest เป็นผลคาดการณ์จริง
