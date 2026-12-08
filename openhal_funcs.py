"""مولّد تلقائياً — مكتبة openhal لـ APL.

مكتبة hal للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hal، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENHAL_FUNCS = {
    "هال_إعداد_إعداد": "hal.config.Config",
    "هال_إعداد_حمّل_إعداد": "hal.config.load_config",
    "هال_باكس_باك": "hal.packs.Pack",
    "هال_باكس_حمّل_باكس": "hal.packs.load_packs",
    "هال_باكس_رول": "hal.packs.Rule",
    "هال_هوك_اسك_اوتبوت": "hal.hook.ask_output",
    "هال_هوك_اقرأ_ينبوت": "hal.hook.read_input",
    "هال_هوك_الو_اوتبوت": "hal.hook.allow_output",
    "هال_هوك_ديتيكت_بروتوكول": "hal.hook.detect_protocol",
    "هال_هوك_ديني_اوتبوت": "hal.hook.deny_output",
    "هال_هوك_يكستراكت_كوماند": "hal.hook.extract_command",
    "هال_يفالوات_بارس_أعلام": "hal.evaluate.parse_flags",
    "هال_يفالوات_جلب_مسار_ارجس": "hal.evaluate.get_path_args",
    "هال_يفالوات_ديسيسيون": "hal.evaluate.Decision",
    "هال_يفالوات_سانيتيز": "hal.evaluate.sanitize",
    "هال_يفالوات_طابق_رول": "hal.evaluate.match_rule",
    "هال_يفالوات_قسّم_سيجمينتس": "hal.evaluate.split_segments",
    "هال_يفالوات_نورماليز": "hal.evaluate.normalize",
    "هال_يفالوات_يفالوات": "hal.evaluate.evaluate",
    "هال_يفالوات_يكستراكت_هيريدوك": "hal.evaluate.extract_heredoc",
    "هال_يفالوات_يكستراكت_ينلين": "hal.evaluate.extract_inline",
}

OPENHAL_CONSTS = {
    "هال_هوك_كلاود": "hal.hook.CLAUDE",
    "هال_هوك_كوبيلوت": "hal.hook.COPILOT",
}

IMPORT_MODULES = ['hal', 'hal.config', 'hal.evaluate', 'hal.hook', 'hal.packs']
IMPORT_CHECK = r"(?<![\w.])(?:hal)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENHAL_HELP = [
    "# openhal - مكتبة hal للغة APL",
]

_OPENHAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _openhal_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENHAL_CONSTS:
        return OPENHAL_CONSTS[word]
    if word in OPENHAL_FUNCS:
        return OPENHAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENHAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENHAL_TOKEN.sub(_openhal_replace, text)
