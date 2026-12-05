"""مولّد تلقائياً — مكتبة bpylist2 لـ APL.

مكتبة bpylist2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bpylist2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BPYLIST2_FUNCS = {
    "بيليست_2_ارتشيف_أنواع_NS_موتابل_بيانات": "bpylist2.archive_types.NSMutableData",
    "بيليست_2_ارتشيف_أنواع_تيميستامب": "bpylist2.archive_types.timestamp",
    "بيليست_2_ارتشيف_أنواع_تيميستامب_إلى_تاريخ_ووقت": "bpylist2.archive_types.timestamp.to_datetime",
    "بيليست_2_ارتشيف_أنواع_تيميستامب_ديكود_ارتشيف": "bpylist2.archive_types.timestamp.decode_archive",
    "بيليست_2_ارتشيف_أنواع_تيميستامب_ينكود_ارتشيف": "bpylist2.archive_types.timestamp.encode_archive",
    "بيليست_2_ارتشيف_أنواع_خطأ": "bpylist2.archive_types.Error",
    "بيليست_2_ارتشيف_أنواع_داتاكلاس_ارتشيفير": "bpylist2.archive_types.DataclassArchiver",
    "بيليست_2_ارتشيف_أنواع_داتاكلاس_ارتشيفير_ديكود_ارتشيف": "bpylist2.archive_types.DataclassArchiver.decode_archive",
    "بيليست_2_ارتشيف_أنواع_داتاكلاس_ارتشيفير_ينكود_ارتشيف": "bpylist2.archive_types.DataclassArchiver.encode_archive",
    "بيليست_2_ارتشيفير_ارتشيف": "bpylist2.archiver.Archive",
    "بيليست_2_ارتشيفير_ارتشيف_2": "bpylist2.archiver.archive",
    "بيليست_2_ارتشيفير_ارتشيف_إلى_بايتات": "bpylist2.archiver.Archive.to_bytes",
    "بيليست_2_ارتشيفير_ارتشيف_ارتشيف": "bpylist2.archiver.Archive.archive",
    "بيليست_2_ارتشيفير_ارتشيف_ويد_فور_ارتشيفير": "bpylist2.archiver.Archive.uid_for_archiver",
    "بيليست_2_ارتشيفير_ارتشيف_ينكود": "bpylist2.archiver.Archive.encode",
    "بيليست_2_ارتشيفير_ارتشيف_ينكود_توب_ليفيل": "bpylist2.archiver.Archive.encode_top_level",
    "بيليست_2_ارتشيفير_ارتشيف_ينكود_ضبط": "bpylist2.archiver.Archive.encode_set",
    "بيليست_2_ارتشيفير_ارتشيف_ينكود_قائمة": "bpylist2.archiver.Archive.encode_list",
    "بيليست_2_ارتشيفير_ارتشيف_ينكود_قاموس": "bpylist2.archiver.Archive.encode_dict",
    "بيليست_2_ارتشيفير_ارتشيفيد_وبجيكت": "bpylist2.archiver.ArchivedObject",
    "بيليست_2_ارتشيفير_ارتشيفيد_وبجيكت_ديكود": "bpylist2.archiver.ArchivedObject.decode",
    "بيليست_2_ارتشيفير_ارتشيفيد_وبجيكت_ديكود_فهرس": "bpylist2.archiver.ArchivedObject.decode_index",
    "بيليست_2_ارتشيفير_ارتشيفير_خطأ": "bpylist2.archiver.ArchiverError",
    "بيليست_2_ارتشيفير_ارتشيفينج_وبجيكت": "bpylist2.archiver.ArchivingObject",
    "بيليست_2_ارتشيفير_ارتشيفينج_وبجيكت_ينكود": "bpylist2.archiver.ArchivingObject.encode",
    "بيليست_2_ارتشيفير_حدّث_كلاس_طبّق": "bpylist2.archiver.update_class_map",
    "بيليست_2_ارتشيفير_دورة_توكين": "bpylist2.archiver.CycleToken",
    "بيليست_2_ارتشيفير_سيركولار_ريفيرينك": "bpylist2.archiver.CircularReference",
    "بيليست_2_ارتشيفير_ضبط_ارتشيف": "bpylist2.archiver.SetArchive",
    "بيليست_2_ارتشيفير_ضبط_ارتشيف_ديكود_ارتشيف": "bpylist2.archiver.SetArchive.decode_archive",
    "بيليست_2_ارتشيفير_قائمة_ارتشيف": "bpylist2.archiver.ListArchive",
    "بيليست_2_ارتشيفير_قائمة_ارتشيف_ديكود_ارتشيف": "bpylist2.archiver.ListArchive.decode_archive",
    "بيليست_2_ارتشيفير_قاموس_ارتشيف": "bpylist2.archiver.DictArchive",
    "بيليست_2_ارتشيفير_قاموس_ارتشيف_ديكود_ارتشيف": "bpylist2.archiver.DictArchive.decode_archive",
    "بيليست_2_ارتشيفير_ميسينج_توب_وبجيكت": "bpylist2.archiver.MissingTopObject",
    "بيليست_2_ارتشيفير_ميسينج_توب_وبجيكت_UID": "bpylist2.archiver.MissingTopObjectUID",
    "بيليست_2_ارتشيفير_ميسينج_كلاس_UID": "bpylist2.archiver.MissingClassUID",
    "بيليست_2_ارتشيفير_ميسينج_كلاس_اسم": "bpylist2.archiver.MissingClassName",
    "بيليست_2_ارتشيفير_ميسينج_كلاس_مابينج": "bpylist2.archiver.MissingClassMapping",
    "بيليست_2_ارتشيفير_ميسينج_كلاس_ميتا_بيانات": "bpylist2.archiver.MissingClassMetaData",
    "بيليست_2_ارتشيفير_ميسينج_وبجيكتس_اري": "bpylist2.archiver.MissingObjectsArray",
    "بيليست_2_ارتشيفير_ونارتشيف": "bpylist2.archiver.Unarchive",
    "بيليست_2_ارتشيفير_ونارتشيف_2": "bpylist2.archiver.unarchive",
    "بيليست_2_ارتشيفير_ونارتشيف_توب_وبجيكت": "bpylist2.archiver.Unarchive.top_object",
    "بيليست_2_ارتشيفير_ونارتشيف_ديكود_مفتاح": "bpylist2.archiver.Unarchive.decode_key",
    "بيليست_2_ارتشيفير_ونارتشيف_ديكود_وبجيكت": "bpylist2.archiver.Unarchive.decode_object",
    "بيليست_2_ارتشيفير_ونارتشيف_كلاس_فور_ويد": "bpylist2.archiver.Unarchive.class_for_uid",
    "بيليست_2_ارتشيفير_ونارتشيف_ملف": "bpylist2.archiver.unarchive_file",
    "بيليست_2_ارتشيفير_ونارتشيف_ونباك_ارتشيف_هيدير": "bpylist2.archiver.Unarchive.unpack_archive_header",
    "بيليست_2_ارتشيفير_ونسوبورتيد_ارتشيف_فيرسيون": "bpylist2.archiver.UnsupportedArchiveVersion",
    "بيليست_2_ارتشيفير_ونسوبورتيد_ارتشيفير": "bpylist2.archiver.UnsupportedArchiver",
}

BPYLIST2_CONSTS = {
}

IMPORT_MODULES = ['bpylist2', 'bpylist2.archive_types', 'bpylist2.archiver']
IMPORT_CHECK = r"(?<![\w.])(?:bpylist2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BPYLIST2_HELP = [
    "# bpylist2 - مكتبة bpylist2 للغة APL",
]

_BPYLIST2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bpylist2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BPYLIST2_CONSTS:
        return BPYLIST2_CONSTS[word]
    if word in BPYLIST2_FUNCS:
        return BPYLIST2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BPYLIST2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BPYLIST2_TOKEN.sub(_bpylist2_replace, text)
