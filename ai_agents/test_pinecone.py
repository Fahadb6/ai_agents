import os
from dotenv import load_dotenv
from pinecone import Pinecone

# تحميل المفاتيح
load_dotenv()

# الاتصال
try:
    pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
    
    # جلب قائمة الفهارس (Indexes)
    indexes = pc.list_indexes()
    
    print("✅ الاتصال بـ Pinecone ناجح!")
    print(f"📦 المخازن الموجودة: {[i.name for i in indexes]}")

except Exception as e:
    print(f"❌ حدث خطأ: {e}")