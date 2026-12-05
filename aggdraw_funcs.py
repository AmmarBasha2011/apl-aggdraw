"""مولّد تلقائياً — مكتبة aggdraw لـ APL.

مكتبة aggdraw للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aggdraw، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGGDRAW_FUNCS = {
    "اجدراو_كور_بروش": "aggdraw.core.Brush",
    "اجدراو_كور_بين": "aggdraw.core.Pen",
    "اجدراو_كور_دراو": "aggdraw.core.Draw",
    "اجدراو_كور_دراو_ارك": "aggdraw.core.Draw.arc",
    "اجدراو_كور_دراو_بوليجون": "aggdraw.core.Draw.polygon",
    "اجدراو_كور_دراو_بيسليك": "aggdraw.core.Draw.pieslice",
    "اجدراو_كور_دراو_تشورد": "aggdraw.core.Draw.chord",
    "اجدراو_كور_دراو_توبيتيس": "aggdraw.core.Draw.tobytes",
    "اجدراو_كور_دراو_تيكستسيز": "aggdraw.core.Draw.textsize",
    "اجدراو_كور_دراو_راونديد_ريكتانجل": "aggdraw.core.Draw.rounded_rectangle",
    "اجدراو_كور_دراو_ريكتانجل": "aggdraw.core.Draw.rectangle",
    "اجدراو_كور_دراو_سطر": "aggdraw.core.Draw.line",
    "اجدراو_كور_دراو_سيتانتيالياس": "aggdraw.core.Draw.setantialias",
    "اجدراو_كور_دراو_سيترانسفورم": "aggdraw.core.Draw.settransform",
    "اجدراو_كور_دراو_سيمبول": "aggdraw.core.Draw.symbol",
    "اجدراو_كور_دراو_فرومبيتيس": "aggdraw.core.Draw.frombytes",
    "اجدراو_كور_دراو_فلوش": "aggdraw.core.Draw.flush",
    "اجدراو_كور_دراو_مسار": "aggdraw.core.Draw.path",
    "اجدراو_كور_دراو_نص": "aggdraw.core.Draw.text",
    "اجدراو_كور_دراو_يليبس": "aggdraw.core.Draw.ellipse",
    "اجدراو_كور_سيمبول": "aggdraw.core.Symbol",
    "اجدراو_كور_فونت": "aggdraw.core.Font",
    "اجدراو_كور_مسار": "aggdraw.core.Path",
    "اجدراو_كور_مسار_أغلق": "aggdraw.core.Path.close",
    "اجدراو_كور_مسار_ركورفيتو": "aggdraw.core.Path.rcurveto",
    "اجدراو_كور_مسار_رلينيتو": "aggdraw.core.Path.rlineto",
    "اجدراو_كور_مسار_رموفيتو": "aggdraw.core.Path.rmoveto",
    "اجدراو_كور_مسار_كوردس": "aggdraw.core.Path.coords",
    "اجدراو_كور_مسار_كورفيتو": "aggdraw.core.Path.curveto",
    "اجدراو_كور_مسار_لينيتو": "aggdraw.core.Path.lineto",
    "اجدراو_كور_مسار_موفيتو": "aggdraw.core.Path.moveto",
}

AGGDRAW_CONSTS = {
    "اجدراو_فيرسيون": "aggdraw.VERSION",
}

IMPORT_MODULES = ['aggdraw', 'aggdraw.core']
IMPORT_CHECK = r"(?<![\w.])(?:aggdraw)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGGDRAW_HELP = [
    "# aggdraw - مكتبة aggdraw للغة APL",
]

_AGGDRAW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aggdraw_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGGDRAW_CONSTS:
        return AGGDRAW_CONSTS[word]
    if word in AGGDRAW_FUNCS:
        return AGGDRAW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGGDRAW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGGDRAW_TOKEN.sub(_aggdraw_replace, text)
