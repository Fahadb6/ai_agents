import os
from dotenv import load_dotenv
import openai

# 1. تحميل المفاتيح من ملف .env
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

# 2. فحص وجود المفتاح
if api_key:
    print("✅ تم العثور على مفتاح OpenAI بنجاح!")
    print(f"🔑 المفتاح يبدأ بـ: {api_key[:8]}...")
else:
    print("❌ خطأ: لم يتم العثور على المفتاح. تأكد من ملف .env")

# 3. فحص المكتبات
try:
    import langchain
    import pandas
    print("✅ تم تثبيت مكتبات LangChain و Pandas بنجاح!")
except ImportError:
    print("❌ هناك مكتبات ناقصة.")

print("\n🚀 البيئة جاهزة للمرحلة 1!")