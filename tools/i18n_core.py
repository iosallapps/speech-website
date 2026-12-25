"""Languages and the string catalog for sayloudapp.com.

English is the source: every visible string goes through _(text, ctx=None, **values). For English, _ returns the text and
records it, so `python3 tools/build_pages.py` also writes tools/i18n/en.json (key -> English). Every other language reads
tools/i18n/<code>.json (key -> translation). A key is the English text, or "ctx|English text" when the same English needs
different words in different places. A missing key fails the build: no page ships half in English.
Placeholders are {name}-style and filled only from the values passed to _, so translators can move them freely.
Strings used only inside `with only(codes):` (pages built in some languages) are listed in tools/i18n/langs.json, so the
other languages' catalogs need not have them."""
import json, re
from contextlib import contextmanager
from pathlib import Path

DIR = Path(__file__).resolve().parent / "i18n"

# code (BCP 47, used in lang and hreflang), autonym, og:locale, text direction, App Store listing locale for app names
LANGS = [
    ("en", "English", "en_US", "ltr", "en"),
    ("ar", "العربية", "ar_AR", "rtl", "ar"),
    ("bn", "বাংলা", "bn_BD", "ltr", "bn"),
    ("ca", "Català", "ca_ES", "ltr", "ca"),
    ("cs", "Čeština", "cs_CZ", "ltr", "cs"),
    ("da", "Dansk", "da_DK", "ltr", "da"),
    ("de", "Deutsch", "de_DE", "ltr", "de"),
    ("el", "Ελληνικά", "el_GR", "ltr", "el"),
    ("es", "Español (España)", "es_ES", "ltr", "es"),
    ("es-419", "Español (Latinoamérica)", "es_LA", "ltr", "es-MX"),
    ("fi", "Suomi", "fi_FI", "ltr", "fi"),
    ("fr", "Français", "fr_FR", "ltr", "fr"),
    ("fr-CA", "Français (Canada)", "fr_CA", "ltr", "fr-CA"),
    ("gu", "ગુજરાતી", "gu_IN", "ltr", "gu"),
    ("he", "עברית", "he_IL", "rtl", "he"),
    ("hi", "हिन्दी", "hi_IN", "ltr", "hi"),
    ("hr", "Hrvatski", "hr_HR", "ltr", "hr"),
    ("hu", "Magyar", "hu_HU", "ltr", "hu"),
    ("id", "Bahasa Indonesia", "id_ID", "ltr", "id"),
    ("it", "Italiano", "it_IT", "ltr", "it"),
    ("ja", "日本語", "ja_JP", "ltr", "ja"),
    ("kn", "ಕನ್ನಡ", "kn_IN", "ltr", "kn"),
    ("ko", "한국어", "ko_KR", "ltr", "ko"),
    ("ml", "മലയാളം", "ml_IN", "ltr", "ml"),
    ("mr", "मराठी", "mr_IN", "ltr", "mr"),
    ("ms", "Bahasa Melayu", "ms_MY", "ltr", "ms"),
    ("nb", "Norsk bokmål", "nb_NO", "ltr", "nb"),
    ("nl", "Nederlands", "nl_NL", "ltr", "nl"),
    ("or", "ଓଡ଼ିଆ", "or_IN", "ltr", "or"),
    ("pa", "ਪੰਜਾਬੀ", "pa_IN", "ltr", "pa"),
    ("pl", "Polski", "pl_PL", "ltr", "pl"),
    ("pt-BR", "Português (Brasil)", "pt_BR", "ltr", "pt-BR"),
    ("pt-PT", "Português (Portugal)", "pt_PT", "ltr", "pt-PT"),
    ("ro", "Română", "ro_RO", "ltr", "ro"),
    ("ru", "Русский", "ru_RU", "ltr", "ru"),
    ("sk", "Slovenčina", "sk_SK", "ltr", "sk"),
    ("sl", "Slovenščina", "sl_SI", "ltr", "sl"),
    ("sv", "Svenska", "sv_SE", "ltr", "sv"),
    ("ta", "தமிழ்", "ta_IN", "ltr", "ta"),
    ("te", "తెలుగు", "te_IN", "ltr", "te"),
    ("th", "ไทย", "th_TH", "ltr", "th"),
    ("tr", "Türkçe", "tr_TR", "ltr", "tr"),
    ("uk", "Українська", "uk_UA", "ltr", "uk"),
    ("ur", "اردو", "ur_PK", "rtl", "ur"),
    ("vi", "Tiếng Việt", "vi_VN", "ltr", "vi"),
    ("zh-Hans", "简体中文", "zh_CN", "ltr", "zh-Hans"),
    ("zh-Hant", "繁體中文", "zh_TW", "ltr", "zh-Hant"),
]
CODES = [x[0] for x in LANGS]
INFO = {x[0]: dict(code=x[0], autonym=x[1], og=x[2], dir=x[3], store=x[4]) for x in LANGS}


def folder(code):
    """URL prefix for a language: "" for English, "/pt-br" for pt-BR."""
    return "" if code == "en" else "/" + code.lower()


cur = "en"
_cat = {}
_seen = {}      # key -> English, in first-use order (English run only)
_missing = []
_scope = None   # the languages of the page being built, inside only()
_scoped = {}    # key -> languages, for keys seen only inside only() (English run)
_unscoped = set()


@contextmanager
def only(codes):
    """Strings of a page that exists only in these languages."""
    global _scope
    _scope = list(codes)
    try:
        yield
    finally:
        _scope = None


def set_lang(code):
    global cur, _cat
    cur = code
    _cat = {} if code == "en" else json.loads((DIR / f"{code}.json").read_text())


def fill(text, values):
    for k, v in values.items():
        text = text.replace("{" + k + "}", str(v))
    return text


def _(text, ctx=None, **values):
    key = f"{ctx}|{text}" if ctx else text
    if cur == "en":
        _seen.setdefault(key, text)
        if _scope:
            _scoped.setdefault(key, _scope)
        else:
            _unscoped.add(key)
        out = text
    else:
        out = _cat.get(key)
        if not out:
            _missing.append((cur, key))
            out = text
    return fill(out, values)


def write_catalog():
    (DIR).mkdir(exist_ok=True)
    (DIR / "en.json").write_text(json.dumps(_seen, ensure_ascii=False, indent=1) + "\n")
    scoped = {k: v for k, v in _scoped.items() if k not in _unscoped}
    (DIR / "langs.json").write_text(json.dumps(scoped, ensure_ascii=False, indent=1) + "\n")


def missing():
    return _missing
