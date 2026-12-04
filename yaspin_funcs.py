"""مولّد تلقائياً — مكتبة yaspin لـ APL.

مكتبة yaspin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yaspin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YASPIN_FUNCS = {
    "ياسبين_ابي_كبي_ساف_ياسبين": "yaspin.api.kbi_safe_yaspin",
    "ياسبين_ابي_ياسبين": "yaspin.api.yaspin",
    "ياسبين_ابي_ينجيكت_سبينير": "yaspin.api.inject_spinner",
    "ياسبين_كور_إلى_ونيكود": "yaspin.core.to_unicode",
    "ياسبين_كور_افتراضي_هاندلير": "yaspin.core.default_handler",
    "ياسبين_كور_ساف_تدفق_غلاف": "yaspin.core.SafeStreamWrapper",
    "ياسبين_كور_ساف_تدفق_غلاف_اكتب": "yaspin.core.SafeStreamWrapper.write",
    "ياسبين_كور_ساف_تدفق_غلاف_فلوش": "yaspin.core.SafeStreamWrapper.flush",
    "ياسبين_كور_ساف_تدفق_غلاف_يساتي": "yaspin.core.SafeStreamWrapper.isatty",
    "ياسبين_كور_سبينير": "yaspin.core.Spinner",
    "ياسبين_كور_سيجنال_هاندلير_بروتوكول": "yaspin.core.SignalHandlerProtocol",
    "ياسبين_كور_فانسي_هاندلير": "yaspin.core.fancy_handler",
    "ياسبين_كور_ياسبين": "yaspin.core.Yaspin",
    "ياسبين_كور_ياسبين_إيقاف": "yaspin.core.Yaspin.stop",
    "ياسبين_كور_ياسبين_اكتب": "yaspin.core.Yaspin.write",
    "ياسبين_كور_ياسبين_بدء": "yaspin.core.Yaspin.start",
    "ياسبين_كور_ياسبين_شو": "yaspin.core.Yaspin.show",
    "ياسبين_كور_ياسبين_فيل": "yaspin.core.Yaspin.fail",
    "ياسبين_كور_ياسبين_هل_جوبيتير": "yaspin.core.Yaspin.is_jupyter",
    "ياسبين_كور_ياسبين_هيد": "yaspin.core.Yaspin.hide",
    "ياسبين_كور_ياسبين_هيدين": "yaspin.core.Yaspin.hidden",
    "ياسبين_كور_ياسبين_وك": "yaspin.core.Yaspin.ok",
}

YASPIN_CONSTS = {
    "ياسبين_سبينيرس_سبينيرس_DATA": "yaspin.spinners.SPINNERS_DATA",
    "ياسبين_كور_TYPE_تشيكينج": "yaspin.core.TYPE_CHECKING",
    "ياسبين_كور_افتراضي_TIMER_فورمات": "yaspin.core.DEFAULT_TIMER_FORMAT",
    "ياسبين_كور_ينكودينج": "yaspin.core.ENCODING",
}

IMPORT_MODULES = ['yaspin', 'yaspin.api', 'yaspin.core', 'yaspin.spinners']
IMPORT_CHECK = r"(?<![\w.])(?:yaspin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YASPIN_HELP = [
    "# yaspin - مكتبة yaspin للغة APL",
]

_YASPIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yaspin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YASPIN_CONSTS:
        return YASPIN_CONSTS[word]
    if word in YASPIN_FUNCS:
        return YASPIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YASPIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YASPIN_TOKEN.sub(_yaspin_replace, text)
