<div align="center">
  <h1>راهنمای جامع دستورات ترموکس</h1>
  <p>یک کتابچه راهنمای جامع و زیبا برای تسلط بر دستورات بومی و ابزارهای API منحصر به فرد محیط Termux.</p>

  <!-- نشان‌ها -->
  <p>
    <a href="https://github.com/BlackTechX011/Termux-Command-Handbook/stargazers"><img src="https://img.shields.io/github/stars/BlackTechX011/Termux-Command-Handbook?style=for-the-badge&color=gold" alt="stars"></a>
    <a href="https://github.com/BlackTechX011/Termux-Command-Handbook/network/members"><img src="https://img.shields.io/github/forks/BlackTechX011/Termux-Command-Handbook?style=for-the-badge&color=blue" alt="forks"></a>
    <a href="https://github.com/BlackTechX011/Termux-Command-Handbook/issues"><img src="https://img.shields.io/github/issues/BlackTechX011/Termux-Command-Handbook?style=for-the-badge&color=orange" alt="issues"></a>
    <a href="https://github.com/BlackTechX011/Termux-Command-Handbook/blob/main/LICENSE"><img src="https://img.shields.io/github/license/BlackTechX011/Termux-Command-Handbook?style=for-the-badge&color=green" alt="license"></a>
  </p>

  <h4>
    <a href="https://www.GitHub.com/BlackTechX011/">گیت‌هاب من</a>
    <span> · </span>
    <a href="https://www.instagram.com/BlackTechX011/">اینستاگرام</a>
    <span> · </span>
    <a href="https://www.youtube.com/@BlackTechX_">یوتیوب</a>
    <span> · </span>
    <a href="https://github.com/BlackTechX011/Termux-Command-Handbook/issues">گزارش اشکال</a>
    <span> · </span>
    <a href="https://github.com/BlackTechX011/Termux-Command-Handbook/issues">درخواست ویژگی</a>
  </h4>
</div>

---

## 🚀 🚀 درباره پروژه
این راهنما به عنوان یک مستند قطعی و مناسب برای مبتدیان برای قدرت واقعی ترموکس - توانایی آن در ایجاد پل ارتباطی بین خط فرمان لینوکس و سیستم عامل اندروید - ایجاد شده است.

برخلاف راهنماهای دیگر که دستورات عمومی لینوکس را با هم ترکیب می‌کنند، این کتابچه راهنما منحصراً بر ابزارهایی تمرکز دارد که Termux را منحصر به فرد می‌کنند: pkgمدیریت، termux-apiابزارهای گسترده و پوسته بومی برای اتوماسیون و کنترل.

چه یک مبتدی کنجکاو باشید که اولین قدم‌های خود را برمی‌دارد و چه یک اسکریپت‌نویس باتجربه که به دنبال یک مرجع جامع است، این کتابچه راهنما چیزی برای شما دارد.

---



## 🗺️ نقشه راه: ده فصل

سفر ما به 10 فصل مجزا و آسان برای پیمایش تقسیم شده است. برای شروع روی هر عنوان کلیک کنید!

| فصل | عنوان | 📖 توضیحات |
| :-----: | --------------------------------------------------- | ---------------------------------------------------------------------------- |
| **01** | [بنیاد ترموکس](chapter_01.md) | 🚀 دستورات ضروری برای مدیریت بسته‌ها، عملیات فایل‌ها و پیمایش. |
| **02** | [تعامل با رابط کاربری اندروید](chapter_02.md) | 🎨 مستقیماً از خط فرمان، دیالوگ‌ها، تست‌ها و اعلان‌ها را ایجاد کنید. |
| **03** | [دسترسی به سخت‌افزار دستگاه](chapter_03.md) | 💡 کنترل دوربین، چراغ قوه، حسگرها، باتری و سایر سخت‌افزارها. |
| **04** | [ارتباطات و اتصال](chapter_04.md) | 📡 خودکارسازی پیامک، شروع تماس، جستجوی مخاطبین و مدیریت وای‌فای. |
| **05** | [کنترل فرآیند، کار و جلسه](chapter_05.md) | ⚙️ تسلط بر وظایف پس‌زمینه، کنترل کار و مدیریت جلسه برای سرورها. |
| **06** | [دستکاری پیشرفته فایل و متن](chapter_06.md) | 📜 قدرت `grep`، `sed` و `awk` را برای پردازش داده‌ها مانند یک حرفه‌ای آزاد کنید. |
| **07** | [اسکریپت‌نویسی و اتوماسیون](chapter_07.md) | 🤖 یادگیری بلوک‌های سازنده اسکریپت‌نویسی پوسته برای خودکارسازی وظایف پیچیده. |
| **08** | [مدیریت ذخیره‌سازی و بایگانی](chapter_08.md) | 🗄️ مدیریت مجوزها، میزان استفاده از دیسک و ایجاد/استخراج بایگانی‌ها (`tar`، `zip`).|
| **09** | [شبکه‌سازی پیشرفته و اتصالات امن](chapter_09.md) | 🌐 از `ssh`، `scp`، `rsync` و سایر ابزارها برای مدیریت از راه دور ایمن استفاده کنید.|
| **10** | [مشکلات داخلی و تشخیص عیب سیستم](chapter_10.md) | 🔬 برای اشکال‌زدایی عمیق سیستم، با `logcat` و `getprop` به اعماق سیستم نگاهی بیندازید. |

---

## 🤝 نحوه مشارکت

مشارکت‌ها، جامعه متن‌باز را به مکانی شگفت‌انگیز برای یادگیری، خلق و اشتراک‌گذاری دانش تبدیل می‌کند. از هرگونه مشارکتی که انجام می‌دهید، **بسیار قدردانی** می‌شود.

اگر پیشنهادی برای بهبود این راهنما دارید، لطفاً مخزن را فورک کنید و یک درخواست pull ایجاد کنید. همچنین می‌توانید به سادگی یک مشکل را با برچسب "enhancement" باز کنید.

۱. **پروژه را فورک کنید**
۲. **شاخه‌ی ویژگی‌ها** خود را ایجاد کنید** (`git checkout -b feature/AmazingSuggestion`)
۳. **تغییرات خود را ثبت کنید** (`git commit -m 'Add some AmazingSuggestion'`)
۴. **پوشش به شاخه** (`git push origin feature/AmazingSuggestion`)
۵. **باز کردن یک درخواست pull**

فراموش نکنید که به پروژه یک ستاره بدهید! دوباره متشکرم!

---

## 📜 مجوز

برای اطلاعات بیشتر به `LICENSE.md` مراجعه کنید.

<p align="right">(<a href="#top">بازگشت به بالا</a>)</p>


---

## صفحهٔ معرفی HTML

[مشاهدهٔ فایل معرفی پروژه](./project.html)
