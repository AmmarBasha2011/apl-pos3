"""مولّد تلقائياً — مكتبة pos3 لـ APL.

مكتبة pos3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pos3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POS3_FUNCS = {
    "بوس_3_بروفيليس_بروفيل": "pos3.profiles.Profile",
    "بوس_3_بروفيليس_ريجيستير_بروفيل": "pos3.profiles.register_profile",
    "بوس_3_بلان_دونلود": "pos3.plan_download",
    "بوس_3_بلان_وبلود": "pos3.plan_upload",
    "بوس_3_ترانسفير_بلان": "pos3.TransferPlan",
    "بوس_3_ترانسفير_خطأ": "pos3.TransferError",
    "بوس_3_تزامن": "pos3.sync",
    "بوس_3_دونلود": "pos3.download",
    "بوس_3_كلي_مين": "pos3.cli.main",
    "بوس_3_لس": "pos3.ls",
    "بوس_3_معدل_حد_بيت_معدل_ليميتير": "pos3.rate_limit.ByteRateLimiter",
    "بوس_3_معدل_حد_بيت_معدل_ليميتير_استهلك": "pos3.rate_limit.ByteRateLimiter.consume",
    "بوس_3_ملف_معلومات": "pos3.FileInfo",
    "بوس_3_ميرور": "pos3.mirror",
    "بوس_3_وبلود": "pos3.upload",
    "بوس_3_ويث_ميرور": "pos3.with_mirror",
}

POS3_CONSTS = {
}

IMPORT_MODULES = ['pos3', 'pos3.cli', 'pos3.profiles', 'pos3.rate_limit']
IMPORT_CHECK = r"(?<![\w.])(?:pos3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POS3_HELP = [
    "# pos3 - مكتبة pos3 للغة APL",
]

_POS3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pos3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POS3_CONSTS:
        return POS3_CONSTS[word]
    if word in POS3_FUNCS:
        return POS3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POS3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POS3_TOKEN.sub(_pos3_replace, text)
