# Machine Learning Zero to Hero (ภาษาไทย)

> **[Open the English interactive course](Learn.html)**
> Download the HTML file and open it in your browser. Each of the 38 chapters has three checked steps. Progress stays in this browser when local storage is available. The original course is documented below.

หลักสูตร local-first แบบเรียนทีละขั้น 6 ระดับ 38 บท 76 quiz และ 38 Python labs พร้อม starter, hint, test และ reference solution. ใช้ browser เป็นตัวจัดการบทเรียน และ VS Code/terminal เขียนโค้ดจริง. ไม่ต้องมีบัญชี cloud หรือ API key; ไม่ต้องใช้ GPU สำหรับ lab ที่แนบมา.

## 1. เริ่มต้นบน Windows

ติดตั้ง Python 3.11 หรือ 3.12, Git และ VS Code จากเว็บไซต์ทางการ. แตก ZIP แล้วเปิด PowerShell ในโฟลเดอร์ `ml-zero-to-hero`:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install -r requirements-deep.txt --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe app.py
```

ถ้าใช้ Python 3.12 เปลี่ยน `py -3.11` เป็น `py -3.12`. ไม่ต้อง activate venv จึงไม่ต้องเปลี่ยน PowerShell execution policy. เปิด http://127.0.0.1:8765 หาก browser ไม่เปิดเอง. ถ้าพอร์ตชนให้เพิ่ม `--port 8766`. สามารถเริ่มบทแรกได้โดยยังไม่ติดตั้ง dependency ใด ๆ แล้วค่อยติดตั้งก่อนบทที่ใช้ library นั้น.

## 2. Linux/macOS

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
# Linux CPU-only:
.venv/bin/python -m pip install -r requirements-deep.txt --index-url https://download.pytorch.org/whl/cpu
# macOS: ใช้ .venv/bin/python -m pip install -r requirements-deep.txt แทนบรรทัดบน
.venv/bin/python app.py
```

การติดตั้ง PyTorch ให้ตรง OS/Python/device ดู https://pytorch.org/get-started/locally/ . Package ranges ไม่ใช่ lockfile: หลังติดตั้งสำเร็จเก็บ environment จริงด้วย `python -m pip freeze > requirements-lock.txt` (ใช้ Python ใน venv). Optional tools: `python -m pip install -r requirements-optional.txt`.

## 3. เรียนอย่างไร

1. อ่านแนวคิดและตัวอย่าง แล้วกดเริ่ม Quiz 1.
2. ตอบให้ถูกทั้งสองข้อ (ตอบผิดได้หลายครั้ง) ระบบจะบันทึกจำนวนครั้งและอธิบายเมื่อถูก.
3. เปิด `labs/01/exercise.py` ตามหมายเลขบทและแก้ TODO โดยรักษาชื่อฟังก์ชันและ contract.
4. กด **Run Tests** ในเว็บเพื่อให้ server รัน test ด้วย Python ตัวเดียวกับที่เปิด app. หากผิด อ่าน traceback และแก้ไขแล้วลองใหม่. ทดสอบเองผ่าน terminal ได้ เช่น `.\.venv\Scripts\python.exe check.py 01` บน Windows แต่ต้องกด Run Tests ในเว็บเพื่อบันทึกผล.
5. เมื่อผ่าน บทถัดไปจะปลดล็อกและสามารถดู reference solution ในเว็บ. กลับมาอ่านบทที่ผ่านแล้วได้.

ไฟล์ `solution.py` และ `test_lab.py` มีอยู่ใน repo เพื่อให้เรียนรู้และตรวจสอบได้ ไม่ใช่ระบบสอบป้องกันโกง. อย่าแก้ test เพื่อให้ผ่าน. ก่อนอ่านเฉลยให้ลองคิดเองอย่างน้อยหนึ่งรอบ.

## 4. Progress

- เก็บ progress/progress.json อัตโนมัติทุกครั้งที่ตอบ quiz และรัน lab; เก็บ step, quiz attempts, lab attempts, completed_at.
- กด Ctrl+C เพื่อปิด server; เปิดใหม่แล้ว Resume จะพาไปบทแรกที่ยังไม่จบ.
- สำรอง `progress/progress.json` และ `labs/*/exercise.py` หากย้ายเครื่อง. progress ไม่ถูก commit ตาม .gitignore เพื่อไม่เผยข้อมูลส่วนตัว.
- หากต้องการเริ่มใหม่ ปิด server แล้วสำรองและลบ progress/progress.json (โค้ดที่แก้ไว้ไม่หาย). เปิดใหม่จะเริ่ม progress ใหม่.

## 5. GitHub

ZIP นี้เป็น source code พร้อมสร้าง repo แต่ยังไม่ได้อัปโหลดไป GitHub. สร้าง repository ว่างชื่อ `ml-zero-to-hero` บน GitHub ก่อน (ไม่สร้าง README ซ้ำ) จากนั้นในโฟลเดอร์โปรเจกต์:

```bash
git init
git add .
git commit -m "Initial ML course"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ml-zero-to-hero.git
git push -u origin main
```

บนเครื่องอื่น clone ด้วยคำสั่ง (เปลี่ยน YOUR_USERNAME เป็นชื่อจริง):

```bash
git clone https://github.com/YOUR_USERNAME/ml-zero-to-hero.git
cd ml-zero-to-hero
```

แล้วทำตามวิธีติดตั้งด้านบน. ถ้าเป็น private repository ต้อง sign in ตามปกติ. หากยังไม่ต้องการ GitHub ใช้ไฟล์ ZIP บนเครื่องได้ทันที.

## 6. Course map


### Level 1: Foundation

- 01 · Python — ตัวแปร ฟังก์ชัน และเงื่อนไข — Python, VS Code, Git
- 02 · NumPy — Vector และ Matrix — NumPy
- 03 · Pandas — Data Cleaning — Pandas
- 04 · Exploratory Data Analysis — สถิติเบื้องต้น — Pandas, Matplotlib
- 05 · Probability — ความน่าจะเป็นและ Bayes — Python, Mathematics
- 06 · Gradient Descent — Calculus และ Loss — NumPy

### Level 2: Machine Learning

- 07 · ML Workflow — Train Validation Test — scikit-learn
- 08 · Linear Regression — ทำนายค่าต่อเนื่อง — scikit-learn, NumPy
- 09 · Logistic Regression — Binary Classification — scikit-learn
- 10 · K-Nearest Neighbors — Distance — scikit-learn
- 11 · Decision Tree — Rule-based Learning — scikit-learn
- 12 · Random Forest — Bagging — scikit-learn
- 13 · Support Vector Machine — Margin และ Kernel — scikit-learn

### Level 3: Evaluation

- 14 · Classification Metrics — Precision Recall F1 — scikit-learn
- 15 · Regression Metrics — MAE RMSE R² — NumPy, scikit-learn
- 16 · Cross Validation — Generalization — scikit-learn
- 17 · Overfitting — Regularization และ Learning Curves — scikit-learn
- 18 · Preprocessing Pipeline — Data Leakage — scikit-learn, Pandas
- 19 · Hyperparameter Tuning — Grid Search — scikit-learn

### Level 4: Advanced ML

- 20 · K-Means — Unsupervised Clustering — scikit-learn, NumPy
- 21 · PCA — Dimensionality Reduction — scikit-learn, NumPy
- 22 · Imbalanced Learning — Cost-sensitive Classification — scikit-learn
- 23 · Gradient Boosting — Ensemble Learning — scikit-learn
- 24 · Time Series — Walk-forward และ Lag Features — Pandas, scikit-learn
- 25 · Explainability — Permutation Importance — scikit-learn

### Level 5: Deep Learning

- 26 · PyTorch — Tensor และ Autograd — PyTorch
- 27 · Neural Network — MLP และ Training Loop — PyTorch
- 28 · CNN — Image Classification — PyTorch
- 29 · NLP — Text Classification และ TF-IDF — scikit-learn
- 30 · Attention — Transformer Foundations — PyTorch
- 31 · Transfer Learning — Freeze และ Fine-tune — PyTorch

### Level 6: MLOps & Expert

- 32 · Model Persistence — Reproducible Artifacts — scikit-learn, joblib
- 33 · Serving — Prediction API และ Validation — Python, FastAPI (เสริม)
- 34 · Experiment Tracking — Parameters และ Metrics — Python, JSON, MLflow (เสริม)
- 35 · Model Monitoring — Drift และ PSI — NumPy, Monitoring
- 36 · ML Quality Engineering — Fairness และ CI — Python, scikit-learn, GitHub Actions
- 37 · Capstone — End-to-end Classification — scikit-learn, joblib, Git
- 38 · Expert Capstone — Trading Research และ Leakage-safe Backtest — NumPy, Pandas, scikit-learn

## 7. Structure

```text
ml-zero-to-hero/
├── app.py                 # local HTTP dashboard + progress
├── course.json            # lesson content and quizzes
├── web/                   # HTML/CSS/JavaScript
├── labs/01..38/
│   ├── exercise.py        # edit this
│   ├── test_lab.py         # automated checks
│   └── solution.py         # reference implementation
├── check.py               # single lab checker
├── verify.py              # reference solution verification
├── projects/              # model card + portfolio rubric
├── requirements*.txt
└── .github/workflows/      # reference CI
```

## 8. ข้อจำกัดและแนวทางต่อยอด

- Local single-user learning server เท่านั้น; bind ที่ 127.0.0.1 และรัน exercise ด้วยสิทธิของผู้ใช้ ไม่ใช่ sandbox: อย่าเปิดให้คนอื่นใช้ผ่าน network และอย่ารันโค้ดไม่รู้แหล่ง.
- Test datasets เป็นตัวอย่างเล็ก/ชุดข้อมูล bundled ของ scikit-learn; ไม่ต้องดาวน์โหลด dataset. เนื้อหาแต่ละบทเป็นบทเรียนกระชับ พร้อมลิงก์สำหรับศึกษาเชิงลึก.
- Lab ทดสอบฟังก์ชันและหลักการ ไม่ใช่การรับรองระดับ expert. FastAPI, MLflow, Docker และ pretrained models เป็นหัวข้อต่อยอด/portfolio ไม่ใช่ทุกเครื่องมือมี lab integration เต็มระบบ. CNN lab ตรวจ architecture/gradient ไม่ได้ train classifier จริง; transfer lab ใช้ backbone จำลอง.
- ทำ portfolio challenge ใน projects/PORTFOLIO.md และ model card เพื่อฝึก project แบบครบวงจร. การตรวจเอกสารและผลงาน portfolio เป็น manual.
- Offline ได้หลังติดตั้ง dependencies; ลิงก์เอกสารภายนอกต้องใช้ Internet.

## 9. References

- https://developers.google.com/machine-learning/crash-course
- https://scikit-learn.org/stable/user_guide.html
- https://scikit-learn.org/stable/common_pitfalls.html
- https://docs.pytorch.org/tutorials/beginner/basics/intro.html
- https://mlflow.org/docs/latest/tracking/
- https://fastapi.tiangolo.com/tutorial/
