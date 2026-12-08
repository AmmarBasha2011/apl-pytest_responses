"""مولّد تلقائياً — مكتبة pytest_responses لـ APL.

مكتبة pytest_responses للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_responses، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_RESPONSES_FUNCS = {
    "بيتيست_ريسبونسيس_بيتيست_رونتيست_تيردون": "pytest_responses.pytest_runtest_teardown",
    "بيتيست_ريسبونسيس_بيتيست_رونتيست_سيتوب": "pytest_responses.pytest_runtest_setup",
    "بيتيست_ريسبونسيس_بيتيست_كونفيجور": "pytest_responses.pytest_configure",
    "بيتيست_ريسبونسيس_جلب_ويثاوتريسبونسيس_ماركير": "pytest_responses.get_withoutresponses_marker",
    "بيتيست_ريسبونسيس_ريسبونسيس": "pytest_responses.responses",
}

PYTEST_RESPONSES_CONSTS = {
}

IMPORT_MODULES = ['pytest_responses']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_responses)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_RESPONSES_HELP = [
    "# pytest_responses - مكتبة pytest_responses للغة APL",
]

_PYTEST_RESPONSES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_responses_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_RESPONSES_CONSTS:
        return PYTEST_RESPONSES_CONSTS[word]
    if word in PYTEST_RESPONSES_FUNCS:
        return PYTEST_RESPONSES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_RESPONSES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_RESPONSES_TOKEN.sub(_pytest_responses_replace, text)
