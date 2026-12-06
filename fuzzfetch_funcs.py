"""مولّد تلقائياً — مكتبة fuzzfetch لـ APL.

مكتبة fuzzfetch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fuzzfetch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FUZZFETCH_FUNCS = {
    "فوزفيتش_ارجس_فيتشير_ارجس": "fuzzfetch.args.FetcherArgs",
    "فوزفيتش_ارجس_فيتشير_ارجس_بارس_ارجس": "fuzzfetch.args.FetcherArgs.parse_args",
    "فوزفيتش_ارجس_فيتشير_ارجس_سانيتي_تشيك": "fuzzfetch.args.FetcherArgs.sanity_check",
    "فوزفيتش_دونلود_جلب_ورل": "fuzzfetch.download.get_url",
    "فوزفيتش_دونلود_دونلود_ورل": "fuzzfetch.download.download_url",
    "فوزفيتش_دونلود_ريسولف_ورل": "fuzzfetch.download.resolve_url",
    "فوزفيتش_دونلود_سي": "fuzzfetch.download.si",
    "فوزفيتش_دونلود_يك": "fuzzfetch.download.iec",
    "فوزفيتش_كور_فيتشير": "fuzzfetch.core.Fetcher",
    "فوزفيتش_كور_فيتشير_ارتيفاكت_ورل": "fuzzfetch.core.Fetcher.artifact_url",
    "فوزفيتش_كور_فيتشير_جلب_اوتو_اسم": "fuzzfetch.core.Fetcher.get_auto_name",
    "فوزفيتش_كور_فيتشير_دونلود_ابك": "fuzzfetch.core.Fetcher.download_apk",
    "فوزفيتش_كور_فيتشير_ريسولف_تارجيتس": "fuzzfetch.core.Fetcher.resolve_targets",
    "فوزفيتش_كور_فيتشير_ريسولف_يسر": "fuzzfetch.core.Fetcher.resolve_esr",
    "فوزفيتش_كور_فيتشير_فروم_ارجس": "fuzzfetch.core.Fetcher.from_args",
    "فوزفيتش_كور_فيتشير_مين": "fuzzfetch.core.Fetcher.main",
    "فوزفيتش_كور_فيتشير_يكستراكت_اضمم": "fuzzfetch.core.Fetcher.extract_zip",
    "فوزفيتش_كور_فيتشير_يكستراكت_بويلد": "fuzzfetch.core.Fetcher.extract_build",
    "فوزفيتش_كور_فيتشير_يكستراكت_تار": "fuzzfetch.core.Fetcher.extract_tar",
    "فوزفيتش_كور_فيتشير_يكستراكت_دمج": "fuzzfetch.core.Fetcher.extract_dmg",
    "فوزفيتش_مسار_رمتري": "fuzzfetch.path.rmtree",
    "فوزفيتش_مسار_سيملينك": "fuzzfetch.path.symlink",
    "فوزفيتش_مسار_ونيرور": "fuzzfetch.path.onerror",
    "فوزفيتش_مسار_يسلينك": "fuzzfetch.path.islink",
    "فوزفيتش_موديلس_بلاتفورم": "fuzzfetch.models.Platform",
    "فوزفيتش_موديلس_بلاتفورم_اوتو_اسم_بريفيكس": "fuzzfetch.models.Platform.auto_name_prefix",
    "فوزفيتش_موديلس_بلاتفورم_فروم_بلاتفورم_جويس": "fuzzfetch.models.Platform.from_platform_guess",
    "فوزفيتش_موديلس_بويلد_أعلام": "fuzzfetch.models.BuildFlags",
    "فوزفيتش_موديلس_بويلد_أعلام_بويلد_نص": "fuzzfetch.models.BuildFlags.build_string",
    "فوزفيتش_موديلس_بويلد_أعلام_حدّث_فروم_نص": "fuzzfetch.models.BuildFlags.update_from_string",
    "فوزفيتش_موديلس_بويلد_تاسك": "fuzzfetch.models.BuildTask",
    "فوزفيتش_موديلس_بويلد_تاسك_يتيرال": "fuzzfetch.models.BuildTask.iterall",
    "فوزفيتش_موديلس_بويلد_سيرتش_وردير": "fuzzfetch.models.BuildSearchOrder",
    "فوزفيتش_موديلس_ضرب": "fuzzfetch.models.Product",
    "فوزفيتش_موديلس_ضرب_بريفيكس_برانتش": "fuzzfetch.models.Product.prefix_branch",
    "فوزفيتش_موديلس_ضرب_بريفيكس_برانتش_شورت": "fuzzfetch.models.Product.prefix_branch_short",
    "فوزفيتش_موديلس_هج_ريفيسيون": "fuzzfetch.models.HgRevision",
    "فوزفيتش_وتيلس_هل_تاريخ": "fuzzfetch.utils.is_date",
    "فوزفيتش_وتيلس_هل_ريف": "fuzzfetch.utils.is_rev",
    "فوزفيتش_وتيلس_هل_ناميسباك": "fuzzfetch.utils.is_namespace",
    "فوزفيتش_وتيلس_يكستراكت_برانتش_فروم_نس": "fuzzfetch.utils.extract_branch_from_ns",
    "فوزفيتش_يرورس_فيتشير_استثناء": "fuzzfetch.errors.FetcherException",
    "فوزفيتش_يكستراكت_يكستراكت_اضمم": "fuzzfetch.extract.extract_zip",
    "فوزفيتش_يكستراكت_يكستراكت_تار": "fuzzfetch.extract.extract_tar",
    "فوزفيتش_يكستراكت_يكستراكت_دمج": "fuzzfetch.extract.extract_dmg",
}

FUZZFETCH_CONSTS = {
    "فوزفيتش_كور_BUG_URL": "fuzzfetch.core.BUG_URL",
    "فوزفيتش_كور_DEBUG": "fuzzfetch.core.DEBUG",
    "فوزفيتش_كور_HAVE_سينتري": "fuzzfetch.core.HAVE_SENTRY",
    "فوزفيتش_كور_INFO": "fuzzfetch.core.INFO",
    "فوزفيتش_كور_TYPE_تشيكينج": "fuzzfetch.core.TYPE_CHECKING",
    "فوزفيتش_كور_وارنينج": "fuzzfetch.core.WARNING",
    "فوزفيتش_موديلس_TYPE_تشيكينج": "fuzzfetch.models.TYPE_CHECKING",
    "فوزفيتش_موديلس_بويلد_تاسك_تاسكلوستير_API": "fuzzfetch.models.BuildTask.TASKCLUSTER_API",
    "فوزفيتش_يكستراكت_PIPE": "fuzzfetch.extract.PIPE",
    "فوزفيتش_يكستراكت_S_IREAD": "fuzzfetch.extract.S_IREAD",
    "فوزفيتش_يكستراكت_XZ_PATH": "fuzzfetch.extract.XZ_PATH",
}

IMPORT_MODULES = ['fuzzfetch', 'fuzzfetch.args', 'fuzzfetch.core', 'fuzzfetch.download', 'fuzzfetch.errors', 'fuzzfetch.extract', 'fuzzfetch.models', 'fuzzfetch.path', 'fuzzfetch.utils']
IMPORT_CHECK = r"(?<![\w.])(?:fuzzfetch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FUZZFETCH_HELP = [
    "# fuzzfetch - مكتبة fuzzfetch للغة APL",
]

_FUZZFETCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fuzzfetch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FUZZFETCH_CONSTS:
        return FUZZFETCH_CONSTS[word]
    if word in FUZZFETCH_FUNCS:
        return FUZZFETCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FUZZFETCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FUZZFETCH_TOKEN.sub(_fuzzfetch_replace, text)
