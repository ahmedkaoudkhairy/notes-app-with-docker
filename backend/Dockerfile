# نبدأ من صورة بايثون خفيفة الحجم
FROM python:3.10-slim

# نحدد مكان العمل داخل الحاوية
WORKDIR /app

# ننسخ ملف المتطلبات ونثبت المكتبات
COPY requirements.txt requirements.txt
RUN pip install -r requirements.txt

# ننسخ باقي الملفات (الكود)
COPY . .

# الأمر اللي يتنفذ لما الحاوية تشتغل
CMD ["python", "app.py"]

