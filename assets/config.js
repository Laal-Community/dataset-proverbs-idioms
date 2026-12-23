/*
 * تنظیمات اختصاصی هر دیتاست.
 * هنگام استفاده از این قالب، فقط همین فایل را برای نام، توضیحات،
 * مخزن، مسیر API و ظاهر پروژه تنظیم کنید.
 */
window.DATASET_CONFIG = {
  id: "proverbs-idioms",
  title: "ضرب‌المثل‌ها و اصطلاحات",
  description: "یک API عمومی و رایگان از ضرب‌المثل‌ها و اصطلاحات دری و پشتو با معنی ساده به دری و انگلیسی، همراه با منبع هر مورد",
  repository: "https://github.com/Laal-Community/dataset-proverbs-idioms",
  publicBaseUrl: "https://laal-community.github.io",
  manifestUrl: "./api/manifest.json",
  dataUrl: "./api/proverbs-idioms",
  recordsKey: "entries",
  pageSize: 25,
  locale: "fa",
  direction: "rtl",
  theme: {
    background: "#eaf3f5",
    surface: "#ffffff",
    ink: "#13272c",
    muted: "#5f767b",
    accent: "#0b7285",
    accentSoft: "#d7ecf0",
    line: "#cfe0e4",
    code: "#10252a"
  },
  fields: {
    id: { label: "شناسه", visible: true },
    lang: { label: "زبان (کد)", visible: false },
    langFa: { label: "زبان", visible: true },
    kind: { label: "نوع (کد)", visible: false },
    kindFa: { label: "نوع", visible: true },
    text: { label: "متن", visible: true },
    meaning: { label: "معنی", visible: true },
    status: { label: "وضعیت", visible: false },
    sources: { label: "منابع", visible: false },
    url: { label: "نشانی منبع", visible: false }
  }
};

/* Page text in Pashto and English; Dari is the text above. Used by the language switch. */
window.DATASET_CONFIG.i18n = {
  "ps": {
    "title": "متلونه او اصطلاحات",
    "description": "د دري او پښتو متلونو او اصطلاحاتو عام او وړیا API، په دري او انګلیسي کې د ساده مانا او د هر مورد د سرچینې سره.",
    "fields": {
      "id": "پېژند",
      "lang": "ژبه (کوډ)",
      "langFa": "ژبه",
      "kind": "ډول (کوډ)",
      "kindFa": "ډول",
      "text": "متن",
      "meaning": "مانا",
      "status": "حالت",
      "sources": "سرچینې",
      "url": "د سرچینې پته"
    }
  },
  "en": {
    "title": "Proverbs and Idioms",
    "description": "A free public API of Dari and Pashto proverbs and idioms, with simple meanings in Dari and English and a source for every entry.",
    "fields": {
      "id": "ID",
      "lang": "Language (code)",
      "langFa": "Language",
      "kind": "Kind (code)",
      "kindFa": "Kind",
      "text": "Text",
      "meaning": "Meaning",
      "status": "Status",
      "sources": "Sources",
      "url": "Source URL"
    }
  }
};
