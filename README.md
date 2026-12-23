# ضرب‌المثل‌ها و اصطلاحات

<p align="center">
  <a href="README.md">دری</a> | <a href="README.ps.md">پښتو</a>
</p>

یک API عمومی و رایگان از **ضرب‌المثل‌ها و اصطلاحات دری و پشتو** با معنی ساده به دری و انگلیسی، همراه با منبع هر مورد.

این پروژه بخشی از مجموعه‌داده‌های آزاد [Laal Community](https://github.com/Laal-Community) است. داده‌ها به‌صورت فایل‌های ایستا روی GitHub Pages ارائه می‌شوند؛ بنابراین نیازی به کلید API، ثبت‌نام یا سرور اختصاصی نیست.

> **توجه:** این نسخهٔ ۰٫۱ با ۱۱۹۵ مورد است: ۱۷۹ دری و ۱۰۱۶ پشتو. متن هر ضرب‌المثل از یک منبع آزاد آمده، اما **معنی‌ها را لعل کامیونیتی نوشته** و از منبع نیستند. ۴۰۵ مورد `needs-review` اند، چون معنی‌شان قطعی نیست یا متن منبع آسیب دیده؛ این‌ها باید به‌دست گویشوران بومی بازبینی شوند.

## دسترسی به داده‌ها

- صفحهٔ جستجو و دریافت اطلاعات: <https://laal-community.github.io/dataset-proverbs-idioms/>
- API عمومی (JSON کامل): <https://laal-community.github.io/dataset-proverbs-idioms/api/proverbs-idioms>

```bash
curl -L "https://laal-community.github.io/dataset-proverbs-idioms/api/proverbs-idioms"
```

```js
const response = await fetch("https://laal-community.github.io/dataset-proverbs-idioms/api/proverbs-idioms");
const data = await response.json();
const pashto = data.entries.filter((e) => e.lang === "ps" && e.status === "sourced");
console.log(pashto.map((e) => `${e.text}: ${e.meaning.fa}`));
```

## ساختار داده

فایل API یک شیء JSON است که موردها در کلید `entries` و منابع در کلید `sources` قرار دارند. کلیدهای سطح بالا: `version`، `updatedAt`، `sourceNote`، `count`، `sources` و `entries`.

| فیلد | توضیح |
| --- | --- |
| `id` | شناسه، مثل `pi-0001` |
| `lang` / `langFa` | زبان: `fa` (دری) یا `ps` (پشتو) |
| `kind` / `kindFa` | نوع: `proverb` (ضرب‌المثل) یا `idiom` (اصطلاح) |
| `text` | متن ضرب‌المثل یا اصطلاح، همان‌گونه که در منبع آمده |
| `meaning.fa` | معنی ساده به دری (نوشتهٔ لعل کامیونیتی) |
| `meaning.en` | معنی ساده به انگلیسی (نوشتهٔ لعل کامیونیتی) |
| `status` | `sourced` (متن منبع‌دار و معنی روشن) یا `needs-review` (نیازمند بازبینی) |
| `sources` | شناسهٔ منبع متن |
| `url` | نشانی منبع متن |

| زبان | ضرب‌المثل | اصطلاح | مجموع |
| --- | --- | --- | --- |
| دری | ۱۴۳ | ۳۶ | ۱۷۹ |
| پشتو | ۸۸۰ | ۱۳۶ | ۱۰۱۶ |
| **مجموع** | **۱۰۲۳** | **۱۷۲** | **۱۱۹۵** |

نمونه:

```json
{
  "id": "pi-0001",
  "lang": "fa",
  "langFa": "دری",
  "kind": "proverb",
  "kindFa": "ضرب‌المثل",
  "text": "آب از پشت جوی و زن از پشت شوی",
  "meaning": {
    "fa": "هر چیز جای و پشتیبان خود را دارد؛ آب به جوی و زن به شوهرش تکیه دارد.",
    "en": "Everything has its support: water relies on its stream and a wife on her husband."
  },
  "status": "needs-review",
  "sources": [
    "fawikiquote-afghan"
  ],
  "url": "https://fa.wikiquote.org/wiki/%D8%B6%D8%B1%D8%A8%E2%80%8C%D8%A7%D9%84%D9%85%D8%AB%D9%84%E2%80%8C%D9%87%D8%A7%DB%8C_%D8%A7%D9%81%D8%BA%D8%A7%D9%86%DB%8C"
}
```

## محدودیت‌ها

- متن‌ها همان‌گونه که در منبع آمده‌اند نگه داشته شده‌اند؛ برخی متن‌های پشتو املای گویشی یا غلط تایپی دارند.
- معنی‌ها برداشت ما هستند و ممکن است با کاربرد محلی فرق کنند. اگر معنی درست‌تری می‌دانید، Issue باز کنید.
- بخش دری کوچک‌تر است، چون منبع آزاد برای ضرب‌المثل‌های دری کم است. چند مورد از ویکی‌واژه، ضرب‌المثل‌های مشترک فارسی‌اند.
- موردهایی که واژه‌های قومی یا قبیله‌ای داشتند، و متن‌هایی که ضرب‌المثل نبودند یا خوانده نمی‌شدند، کنار گذاشته شدند.

## منابع

| شناسه | منبع | نقش |
| --- | --- | --- |
| `fawikiquote-afghan` | ویکی‌گفتاورد فارسی، «ضرب‌المثل‌های افغانی»: <https://fa.wikiquote.org/wiki/ضرب‌المثل‌های_افغانی> | متن ضرب‌المثل‌های دری. CC BY-SA 4.0 |
| `enwikiquote-afghan` | ویکی‌گفتاورد انگلیسی، «Afghan proverbs»: <https://en.wikiquote.org/wiki/Afghan_proverbs> | چند ضرب‌المثل دری با ترجمهٔ انگلیسی. CC BY-SA 4.0 |
| `wiktionary-fa` | ویکی‌واژهٔ انگلیسی، ضرب‌المثل‌ها و اصطلاحات فارسی: <https://en.wiktionary.org/wiki/Category:Persian_proverbs> | ضرب‌المثل‌ها و اصطلاحات مشترک فارسی با معنی انگلیسی. CC BY-SA 4.0 |
| `pswiki-pashto-proverbs` | ویکی‌پدیای پشتو، «پښتو متلونه»: <https://ps.wikipedia.org/wiki/پښتو_متلونه> | متن بیشتر ضرب‌المثل‌های پشتو. CC BY-SA 4.0 |
| `pswiki-proverbs` | ویکی‌پدیای پشتو، «متلونه»: <https://ps.wikipedia.org/wiki/متلونه> | متن ضرب‌المثل‌های پشتو. CC BY-SA 4.0 |

همین فهرست به‌صورت ماشین‌خوان در کلید `sources` فایل API هم هست.

## مشارکت

هر مورد تازه باید **منبع** داشته باشد. اگر گویشور دری یا پشتو هستید و معنی غلطی دیدید، یک Issue باز کنید یا Pull Request بفرستید؛ موردهای `needs-review` بیشترین نیاز را دارند. پیش از فرستادن تغییر، `python3 scripts/validate.py` را اجرا کنید. راهنمای کامل در [CONTRIBUTING.md](CONTRIBUTING.md)، گزارش مشکل امنیتی در [SECURITY.md](SECURITY.md) و پشتیبانی در [SUPPORT.md](SUPPORT.md) آمده است.

## مجوز

شرایط استفاده در فایل [LICENSE.md](LICENSE.md) آمده است. متن‌های برگرفته از ویکی‌پدیا، ویکی‌گفتاورد و ویکی‌واژه تابع مجوز CC BY-SA 4.0 نیز هستند.
