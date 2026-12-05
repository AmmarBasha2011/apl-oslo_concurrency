"""مولّد تلقائياً — مكتبة oslo_concurrency لـ APL.

مكتبة oslo_concurrency للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oslo_concurrency، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSLO_CONCURRENCY_FUNCS = {
    "وسلو_كونكورينسي_برليميت_بارس_ارجس": "oslo_concurrency.prlimit.parse_args",
    "وسلو_كونكورينسي_برليميت_مين": "oslo_concurrency.prlimit.main",
    "وسلو_كونكورينسي_بروسيسوتيلس_بروسيس_ليميتس": "oslo_concurrency.processutils.ProcessLimits",
    "وسلو_كونكورينسي_بروسيسوتيلس_بروسيس_ليميتس_برليميت_ارجس": "oslo_concurrency.processutils.ProcessLimits.prlimit_args",
    "وسلو_كونكورينسي_بروسيسوتيلس_بروسيس_يكسيكوتيون_خطأ": "oslo_concurrency.processutils.ProcessExecutionError",
    "وسلو_كونكورينسي_بروسيسوتيلس_تريكمد": "oslo_concurrency.processutils.trycmd",
    "وسلو_كونكورينسي_بروسيسوتيلس_جلب_وركير_عدد": "oslo_concurrency.processutils.get_worker_count",
    "وسلو_كونكورينسي_بروسيسوتيلس_سجل_يرورس": "oslo_concurrency.processutils.LogErrors",
    "وسلو_كونكورينسي_بروسيسوتيلس_سش_يكسيكوت": "oslo_concurrency.processutils.ssh_execute",
    "وسلو_كونكورينسي_بروسيسوتيلس_نو_روت_وراب_سبيسيفيد": "oslo_concurrency.processutils.NoRootWrapSpecified",
    "وسلو_كونكورينسي_بروسيسوتيلس_ونكنون_ارجومينت_خطأ": "oslo_concurrency.processutils.UnknownArgumentError",
    "وسلو_كونكورينسي_بروسيسوتيلس_يكسيكوت": "oslo_concurrency.processutils.execute",
    "وسلو_كونكورينسي_بروسيسوتيلس_ينفاليد_ارجومينت_خطأ": "oslo_concurrency.processutils.InvalidArgumentError",
    "وسلو_كونكورينسي_فيكستور_لوكوتيلس_قفل_فيكستور": "oslo_concurrency.fixture.lockutils.LockFixture",
    "وسلو_كونكورينسي_فيكستور_لوكوتيلس_قفل_فيكستور_ضبط_وب": "oslo_concurrency.fixture.lockutils.LockFixture.setUp",
    "وسلو_كونكورينسي_فيكستور_لوكوتيلس_يكستيرنال_قفل_فيكستور": "oslo_concurrency.fixture.lockutils.ExternalLockFixture",
    "وسلو_كونكورينسي_فيكستور_لوكوتيلس_يكستيرنال_قفل_فيكستور_ضبط_وب": "oslo_concurrency.fixture.lockutils.ExternalLockFixture.setUp",
    "وسلو_كونكورينسي_لوكوتيلس_احذف_بارتيال_بروتوكول": "oslo_concurrency.lockutils.RemovePartialProtocol",
    "وسلو_كونكورينسي_لوكوتيلس_احذف_يكستيرنال_قفل_ملف": "oslo_concurrency.lockutils.remove_external_lock_file",
    "وسلو_كونكورينسي_لوكوتيلس_احذف_يكستيرنال_قفل_ملف_ويث_بريفيكس": "oslo_concurrency.lockutils.remove_external_lock_file_with_prefix",
    "وسلو_كونكورينسي_لوكوتيلس_اكوير_قفل_فيليد_استثناء": "oslo_concurrency.lockutils.AcquireLockFailedException",
    "وسلو_كونكورينسي_لوكوتيلس_تزامن_بارتيال_بروتوكول": "oslo_concurrency.lockutils.SyncPartialProtocol",
    "وسلو_كونكورينسي_لوكوتيلس_جلب_قفل_مسار": "oslo_concurrency.lockutils.get_lock_path",
    "وسلو_كونكورينسي_لوكوتيلس_ريدير_وريتير_قفل": "oslo_concurrency.lockutils.ReaderWriterLock",
    "وسلو_كونكورينسي_لوكوتيلس_سيمافوريس": "oslo_concurrency.lockutils.Semaphores",
    "وسلو_كونكورينسي_لوكوتيلس_سيمافوريس_جلب": "oslo_concurrency.lockutils.Semaphores.get",
    "وسلو_كونكورينسي_لوكوتيلس_سينتشرونيزيد": "oslo_concurrency.lockutils.synchronized",
    "وسلو_كونكورينسي_لوكوتيلس_سينتشرونيزيد_ويث_بريفيكس": "oslo_concurrency.lockutils.synchronized_with_prefix",
    "وسلو_كونكورينسي_لوكوتيلس_ضبط_ديفاولتس": "oslo_concurrency.lockutils.set_defaults",
    "وسلو_كونكورينسي_لوكوتيلس_فير_لوكس": "oslo_concurrency.lockutils.FairLocks",
    "وسلو_كونكورينسي_لوكوتيلس_فير_لوكس_جلب": "oslo_concurrency.lockutils.FairLocks.get",
    "وسلو_كونكورينسي_لوكوتيلس_قفل": "oslo_concurrency.lockutils.lock",
    "وسلو_كونكورينسي_لوكوتيلس_قفل_بارتيال_بروتوكول": "oslo_concurrency.lockutils.LockPartialProtocol",
    "وسلو_كونكورينسي_لوكوتيلس_قفل_ويث_بريفيكس": "oslo_concurrency.lockutils.lock_with_prefix",
    "وسلو_كونكورينسي_لوكوتيلس_مين": "oslo_concurrency.lockutils.main",
    "وسلو_كونكورينسي_لوكوتيلس_يكستيرنال_قفل": "oslo_concurrency.lockutils.external_lock",
    "وسلو_كونكورينسي_لوكوتيلس_ينتيرنال_فير_قفل": "oslo_concurrency.lockutils.internal_fair_lock",
    "وسلو_كونكورينسي_لوكوتيلس_ينتيرنال_قفل": "oslo_concurrency.lockutils.internal_lock",
    "وسلو_كونكورينسي_واتشدوج_واتش": "oslo_concurrency.watchdog.watch",
    "وسلو_كونكورينسي_وبتس_قائمة_وبتس": "oslo_concurrency.opts.list_opts",
}

OSLO_CONCURRENCY_CONSTS = {
    "وسلو_كونكورينسي_برليميت_USAGE_بروجرام": "oslo_concurrency.prlimit.USAGE_PROGRAM",
    "وسلو_كونكورينسي_بروسيسوتيلس_LOG_ALL_يرورس": "oslo_concurrency.processutils.LOG_ALL_ERRORS",
    "وسلو_كونكورينسي_بروسيسوتيلس_LOG_FINAL_ERROR": "oslo_concurrency.processutils.LOG_FINAL_ERROR",
    "وسلو_كونكورينسي_بروسيسوتيلس_LOG_افتراضي_ERROR": "oslo_concurrency.processutils.LOG_DEFAULT_ERROR",
    "وسلو_كونكورينسي_بروسيسوتيلس_TYPE_تشيكينج": "oslo_concurrency.processutils.TYPE_CHECKING",
    "وسلو_كونكورينسي_بروسيسوتيلس_سجل_يرورس_ALL": "oslo_concurrency.processutils.LogErrors.ALL",
    "وسلو_كونكورينسي_بروسيسوتيلس_سجل_يرورس_FINAL": "oslo_concurrency.processutils.LogErrors.FINAL",
    "وسلو_كونكورينسي_بروسيسوتيلس_سجل_يرورس_افتراضي": "oslo_concurrency.processutils.LogErrors.DEFAULT",
}

IMPORT_MODULES = ['oslo_concurrency', 'oslo_concurrency.fixture.lockutils', 'oslo_concurrency.lockutils', 'oslo_concurrency.opts', 'oslo_concurrency.prlimit', 'oslo_concurrency.processutils', 'oslo_concurrency.watchdog']
IMPORT_CHECK = r"(?<![\w.])(?:oslo_concurrency)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSLO_CONCURRENCY_HELP = [
    "# oslo_concurrency - مكتبة oslo_concurrency للغة APL",
]

_OSLO_CONCURRENCY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oslo_concurrency_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSLO_CONCURRENCY_CONSTS:
        return OSLO_CONCURRENCY_CONSTS[word]
    if word in OSLO_CONCURRENCY_FUNCS:
        return OSLO_CONCURRENCY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSLO_CONCURRENCY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSLO_CONCURRENCY_TOKEN.sub(_oslo_concurrency_replace, text)
