<!-- ALIBODAMA_PROJECT_PREVIEW -->
<div align="center">
  <img src="https://raw.githubusercontent.com/Alibodama/Alibodama/main/assets/projects/vodi-shiper.svg" width="100%" alt="Vodi shiper — ALIBODAMA project preview" />
</div>

# VodiWalker

<div align="center">

**پنل مدیریت سرویس، اشتراک و کانفیگ با رابط وب و ربات تلگرام**

[🇮🇷 فارسی](README.md)　|　[🇬🇧 English](README.en.md)

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?style=flat-square&logo=fastapi)
![Version](https://img.shields.io/badge/app-27.3.0-informational?style=flat-square)

</div>

VodiWalker یک برنامهٔ Python/FastAPI است که پنل تحت وب، مدیریت لینک و اشتراک، ابزارهای مدیریتی و اتصال اختیاری ربات تلگرام را در یک سرویس ارائه می‌کند. نقطهٔ ورود اجرای هاست `app.py` است و برنامهٔ وب از `main.py` بارگذاری می‌شود.

## قابلیت‌ها

- پنل وب برای مدیریت لینک‌ها، کاربران و اشتراک‌ها
- تنظیمات و آمار سرویس
- ربات تلگرام اختیاری
- پشتیبانی از تنظیمات TLS و پورت عمومی هاست
- ذخیره‌سازی روی دیسک پایدار یا بازیابی/همگام‌سازی فایل‌ها با PostgreSQL
- Dockerfile برای ساخت image

## پیش‌نیازها

- Python 3.11 یا بالاتر
- دسترسی به پورت عمومی هاست
- برای هاست بدون دیسک پایدار: یک PostgreSQL و متغیر `DATABASE_URL`

## اجرای محلی

```bash
git clone https://github.com/Alibodama/Vodi_shiper.git
cd Vodi_shiper
python -m venv .venv
```

فعال‌سازی محیط مجازی:

```bash
# Linux / macOS
source .venv/bin/activate

# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

نصب وابستگی‌ها و اجرا:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

به‌صورت پیش‌فرض برنامه از `PORT=8000` استفاده می‌کند. در هاست، مقدار `PORT` را همان مقداری قرار دهید که پلتفرم در اختیار سرویس می‌گذارد.

## تنظیمات محیطی

نمونهٔ متغیرها در [`env.example`](env.example) قرار دارد. آن را به‌عنوان فهرست تنظیمات ببینید؛ مقادیر واقعی را در Environment Variables پنل هاست یا Secret Manager وارد کنید.

| متغیر | کاربرد |
| --- | --- |
| `PORT` | پورت HTTP عمومی سرویس؛ پیش‌فرض 8000 |
| `ADMIN_USERNAME` | نام کاربری مدیر |
| `ADMIN_PASSWORD` | گذرواژهٔ یکتای مدیر |
| `SECRET_KEY` | کلید تصادفی ثابت برای هش گذرواژه و نشست‌ها |
| `PUBLIC_BASE_URL` | آدرس عمومی HTTPS برنامه |
| `DATABASE_URL` | اتصال PostgreSQL برای ذخیرهٔ پایدار فایل‌های داده |
| `RAILWAY_VOLUME_MOUNT_PATH` | مسیر Volume پایدار در Railway |
| `DATA_DIR` | مسیر جایگزین داده در سایر هاست‌ها |
| `TELEGRAM_BOT_TOKEN` | توکن ربات؛ فقط اگر ربات را فعال می‌کنید |
| `TELEGRAM_ADMIN_IDS` | شناسه‌های مدیر ربات |
| `VW_TLS` / `VW_FORCE_PORT` | تنظیم TLS و پورت کانفیگ‌ها |

**الزامات امنیتی مهم**

1. پیش از Deploy، `ADMIN_PASSWORD` را با یک رمز طولانی و یکتا و `SECRET_KEY` را با یک مقدار تصادفی جدید جایگزین کنید. برای ساخت کلید می‌توانید اجرا کنید:

   ```bash
   python -c "import secrets; print(secrets.token_urlsafe(48))"
   ```

2. مقادیر واقعی را در Git، README، Issue یا لاگ قرار ندهید.
3. فایل‌های `data/` فقط دادهٔ runtime هستند و نباید Commit شوند.
4. اگر از هاست بدون دیسک پایدار استفاده می‌کنید، `DATABASE_URL` را تنظیم و در دسترس بودن PostgreSQL را بررسی کنید. بدون آن، ماژول پایداری داده غیرفعال می‌ماند.
5. کلید و فایل state قدیمی که قبلاً در مخزن منتشر شده بودند از شاخهٔ فعلی حذف شده‌اند. چون نسخه‌های قبلی در تاریخچهٔ Git قابل دسترسی می‌مانند، کلید، گذرواژهٔ مدیر و توکن‌های سرور قبلی را افشاشده فرض کنید و آن‌ها را تعویض کنید. اگر به تنظیمات سرور قبلی نیاز داری، فقط از نسخهٔ پشتیبان امن یا Volume پایدار بازیابی کن؛ فایل داده را دوباره در Git قرار نده.

## اجرای Docker

فایل Docker فعلی با نام `Dockerfile.txt` است:

```bash
docker build -f Dockerfile.txt -t vodiwalker .
docker run --rm -p 8000:8000 \
  -e PORT=8000 \
  -e ADMIN_USERNAME=your-admin \
  -e ADMIN_PASSWORD=replace-this-password \
  -e SECRET_KEY=replace-with-a-long-random-value \
  vodiwalker
```

برای استفادهٔ واقعی، مقادیر بالا را از Secret Manager تزریق کنید و داده را روی Volume یا PostgreSQL پایدار نگه دارید.

## ساختار مهم

```text
.
├── app.py                 # launcher
├── main.py                # FastAPI application
├── pages.py               # صفحات پنل
├── telegram_bot.py        # ربات تلگرام
├── persist_db.py          # همگام‌سازی فایل‌های داده با PostgreSQL
├── requirements.txt
├── Dockerfile.txt
├── env.example            # فقط placeholder
└── data/                  # runtime data؛ خارج از Git
```

## وضعیت پروژه و گزارش مشکل

برای گزارش مشکل، نسخهٔ برنامه، پلتفرم استقرار و پیام خطای بدون اطلاعات محرمانه را ارائه کنید. پیش از ارسال لاگ، توکن‌ها، URLهای دارای credential، گذرواژه و شناسه‌های خصوصی را حذف کنید.

---

**مخزن:** [Alibodama/Vodi_shiper](https://github.com/Alibodama/Vodi_shiper)
**پشتیبانی:** [کانال VodiWalker](https://t.me/vodiwalkervpn03) · [@vodiwalker02](https://t.me/vodiwalker02)

---

<div align="center">
  <a href="https://github.com/Alibodama"><img src="https://img.shields.io/badge/ALIBODAMA-Developer%20Portfolio-15243B?style=for-the-badge&logo=github&logoColor=white" alt="ALIBODAMA Developer Portfolio" /></a>
  <br/><br/>
  <a href="https://github.com/Alibodama">GitHub Profile</a> · <a href="https://www.youtube.com/@alibodama">YouTube</a> · <a href="https://t.me/alibodama">Telegram</a>
  <br/>
  <sub>Part of the ALIBODAMA GitHub workspace. Existing project credits, upstream notices, and license terms remain applicable.</sub>
</div>
