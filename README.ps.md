# متلونه او اصطلاحات

<p align="center">
  <a href="README.md">دری</a> | <a href="README.ps.md">پښتو</a>
</p>

د **دري او پښتو متلونو او اصطلاحاتو** عام او وړیا API، په دري او انګلیسي کې د ساده مانا او د هر مورد د سرچینې سره.

دا پروژه د [لعل کمیونټي (Laal Community)](https://github.com/Laal-Community) د خلاصو معلوماتو برخه ده. معلومات د ثابتو فایلونو په توګه د GitHub Pages له لارې وړاندې کېږي؛ نو د API کلي، نوملیکنې یا ځانګړي سرور اړتیا نشته.

> **یادونه:** دا ۰٫۱ نسخه ۱۱۹۵ مواردو لري: ۱۷۹ دري او ۱۰۱۶ پښتو. د هر متل متن له یوې خلاصې سرچینې راغلی، خو **ماناوې لعل کمیونټي لیکلي** او له سرچینې نه دي. ۴۰۵ موارد `needs-review` دي او باید د ویونکو لخوا بیا وکتل شي.

## معلوماتو ته لاسرسی

- د لټون او معلوماتو د ترلاسه کولو پاڼه: <https://laal-community.github.io/dataset-proverbs-idioms/>
- عام API (بشپړ JSON): <https://laal-community.github.io/dataset-proverbs-idioms/api/proverbs-idioms>

```bash
curl -L "https://laal-community.github.io/dataset-proverbs-idioms/api/proverbs-idioms"
```

## د معلوماتو جوړښت

هر مورد په `entries` کې دا برخې لري: `id`، `lang` (`fa` دري، `ps` پښتو)، `langFa`، `kind` (`proverb` متل، `idiom` اصطلاح)، `kindFa`، `text` (متن)، `meaning.fa` (دري مانا)، `meaning.en` (انګلیسي مانا)، `status`، `sources` او `url`.

## سرچینې

- `fawikiquote-afghan`: فارسي ویکي‌ګفتاورد، «ضرب‌المثل‌های افغانی» (CC BY-SA 4.0)
- `enwikiquote-afghan`: انګلیسي ویکي‌ګفتاورد، «Afghan proverbs» (CC BY-SA 4.0)
- `wiktionary-fa`: انګلیسي ویکي‌سیند، فارسي متلونه او اصطلاحات (CC BY-SA 4.0)
- `pswiki-pashto-proverbs`: پښتو ويکيپېډيا، «پښتو متلونه» (CC BY-SA 4.0)
- `pswiki-proverbs`: پښتو ويکيپېډيا، «متلونه» (CC BY-SA 4.0)

## ونډه

هر نوی مورد باید **سرچینه** ولري. که مو ناسمه مانا ولیده، Issue پرانیزئ یا Pull Request ولېږئ؛ د `needs-review` موارد تر ټولو ډېره اړتیا لري. د بدلون تر لېږلو مخکې `python3 scripts/validate.py` وچلوئ.

## جواز

د کارونې شرایط په [LICENSE.md](LICENSE.md) کې دي. له ويکيپېډيا، ویکي‌ګفتاورد او ویکي‌سیند اخیستل شوي متنونه د CC BY-SA 4.0 تابع هم دي.
