import requests
import time
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/117.0"
}

# ===== إعداد التليجرام =====
telegram_token = "7936184473:AAGhaYctCI_3PtmxNOTbA0fICCUedjHSzPw"
chat_id = "553774504"

def send_telegram(msg):
    url = f"https://api.telegram.org/bot{telegram_token}/sendMessage"
    data = {"chat_id": chat_id, "text": msg}
    requests.post(url, data=data)

# === ضع قيم الكوكيز هنا ===
cookies = {
    "JSESSIONID": "PUp5YRX50BB45x_cGCCzTyy2Zd_n9yemf9Aev5weX-ZeLv1QJPqe!2090893884",
    "_ga": "GA1.1.1352461110.1744320613",
    "_ga_R7B": "GS2.1.s1767184986$o20$g0$t1767184988$j58$l0$h0",  # غيّر الاسم على حسب اللي يظهر لك كامل
    "dtCookie": "46C0E96C9455EE960F6B07F431A6B627"
}

# === الشُعب المطلوب مراقبتها ===
target_sections = ["3599"]  # عدلها براحتك

# === رابط الصفحة بعد تسجيل الدخول ===
url = "https://eduportal.iu.edu.sa/iu/student/registration/index/allCoursesIndex.faces"

print("🚀 بدأ النظام .. جاري المراقبة\n")

# 🔔 إرسال رسالة عند تشغيل البرنامج
requests.get(f"https://api.telegram.org/bot{telegram_token}/sendMessage?chat_id={chat_id}&text=🚀+تم+تشغيل+البرنامج+وهو+يعمل+الآن")
print("🚀 تم تشغيل البرنامج وإرسال تنبيه للتليجرام")


hour_counter = 0
last_notify = time.time()  # وقت بدء البرنامج

while True:
    try:
        response = requests.get(url, cookies=cookies, headers=headers, timeout=10)
        page = response.text

        found_any = False
        for section in target_sections:
            if section in page:
                # نحدد مكان ظهور الشعبة في النص
                start = page.find(section)
                line = page[start:start + 200]  # نقرأ مقطع 200 حرف بعد رقم الشعبة

                # نتحقق من الحالة داخل هذا المقطع فقط
                if any(x in line for x in ["مفتوحة", "متاحة"]):
                    print(f"🎉🔥 الشعبة {section} مفتوحة الآن!!!")
                    send_telegram(f"🚨 بشرى!! الشعبة {section} انفتحت الآن! 🚀 سجّل بسرعة قبل ما تتقفل!")
                    found_any = True

                elif any(x in line for x in ["مغلقة", "ممتلئة"]):
                    print(f"❌ الشعبة {section} ما زالت مغلقة ({section})")

                else:
                    print(f"❓ الشعبة {section} موجودة ولكن لا توجد حالة واضحة (مفتوحة/مغلقة)!")

        if not found_any:
            print("❌ جميع الشعب المطلوبة ما زالت مغلقة")



        print("🔁 إعادة الفحص بعد 60 ثانية...\n")
        # ارسال رسالة طمأنة كل ساعة
        if time.time() - last_notify >= 3600:  # 3600 ثانية = ساعة
            send_telegram("⏳✨ النظام شغال بدون مشاكل ويفحص كل دقيقة.. لا تقلق 👍")
            last_notify = time.time()


        time.sleep(60)

    except Exception as e:
        print(f"⚠️ خطأ: {e}")
        print("🔁 إعادة المحاولة بعد 30 ثانية...\n")
        time.sleep(30)
