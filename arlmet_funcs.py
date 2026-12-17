"""مولّد تلقائياً — مكتبة arlmet لـ APL.

مكتبة arlmet للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية arlmet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARLMET_FUNCS = {
    "ارلميت_ارتشيفيس_GDAS_0_ب_5_ارتشيف": "arlmet.archives.GDAS0p5Archive",
    "ارلميت_ارتشيفيس_GDAS_ارتشيف": "arlmet.archives.GDASArchive",
    "ارلميت_ارتشيفيس_GFS_ارتشيف": "arlmet.archives.GFSArchive",
    "ارلميت_ارتشيفيس_HRRR_ارتشيف": "arlmet.archives.HRRRArchive",
    "ارلميت_ارتشيفيس_HRR_رف_1_ارتشيف": "arlmet.archives.HRRRv1Archive",
    "ارلميت_ارتشيفيس_NAMS_ارتشيف": "arlmet.archives.NAMSArchive",
    "ارلميت_ارتشيفيس_NAM_ارتشيف": "arlmet.archives.NAMArchive",
    "ارلميت_ارتشيفيس_NARR_ارتشيف": "arlmet.archives.NARRArchive",
    "ارلميت_ارتشيفيس_WRF_27_كم_ارتشيف": "arlmet.archives.WRF27kmArchive",
    "ارلميت_ارتشيفيس_ارتشيف": "arlmet.archives.Archive",
    "ارلميت_ارتشيفيس_ارتشيف_باثس_فور_مدى": "arlmet.archives.Archive.paths_for_range",
    "ارلميت_ارتشيفيس_ارتشيف_تزامن": "arlmet.archives.Archive.sync",
    "ارلميت_ارتشيفيس_ارتشيف_فيتش": "arlmet.archives.Archive.fetch",
    "ارلميت_ارتشيفيس_تزامن_نتيجة": "arlmet.archives.SyncResult",
    "ارلميت_ارتشيفيس_جلب_ارتشيف": "arlmet.archives.get_archive",
    "ارلميت_ارتشيفيس_ريناليسيس_ارتشيف": "arlmet.archives.ReanalysisArchive",
    "ارلميت_باكينج_باك": "arlmet.packing.pack",
    "ارلميت_باكينج_كالكولات_تشيكسوم": "arlmet.packing.calculate_checksum",
    "ارلميت_باكينج_ونباك": "arlmet.packing.unpack",
    "ارلميت_ريكورد_بيانات_ريكورد": "arlmet.record.DataRecord",
    "ارلميت_ريكورد_بيانات_ريكورد_إلى_كساري": "arlmet.record.DataRecord.to_xarray",
    "ارلميت_ريكورد_بيانات_ريكورد_اقرأ": "arlmet.record.DataRecord.read",
    "ارلميت_ريكورد_بيانات_ريكورد_فيريفي_تشيكسوم": "arlmet.record.DataRecord.verify_checksum",
    "ارلميت_فيرتيكال_بريسور_اكسيس": "arlmet.vertical.PressureAxis",
    "ارلميت_فيرتيكال_بريسور_اكسيس_إلى_بريسور": "arlmet.vertical.PressureAxis.to_pressure",
    "ارلميت_فيرتيكال_بريسور_اكسيس_إلى_هيغت_اجل": "arlmet.vertical.PressureAxis.to_height_agl",
    "ارلميت_فيرتيكال_تيرين_اكسيس": "arlmet.vertical.TerrainAxis",
    "ارلميت_فيرتيكال_تيرين_اكسيس_إلى_بريسور": "arlmet.vertical.TerrainAxis.to_pressure",
    "ارلميت_فيرتيكال_تيرين_اكسيس_إلى_هيغت_اجل": "arlmet.vertical.TerrainAxis.to_height_agl",
    "ارلميت_فيرتيكال_سيجما_اكسيس": "arlmet.vertical.SigmaAxis",
    "ارلميت_فيرتيكال_سيجما_اكسيس_إلى_بريسور": "arlmet.vertical.SigmaAxis.to_pressure",
    "ارلميت_فيرتيكال_سيجما_اكسيس_إلى_هيغت_اجل": "arlmet.vertical.SigmaAxis.to_height_agl",
    "ارلميت_فيرتيكال_فيرتيكال_اكسيس": "arlmet.vertical.VerticalAxis",
    "ارلميت_فيرتيكال_فيرتيكال_اكسيس_إلى_بريسور": "arlmet.vertical.VerticalAxis.to_pressure",
    "ارلميت_فيرتيكال_فيرتيكال_اكسيس_إلى_هيغت_اجل": "arlmet.vertical.VerticalAxis.to_height_agl",
    "ارلميت_فيرتيكال_فيرتيكال_اكسيس_فروم_علم": "arlmet.vertical.VerticalAxis.from_flag",
    "ارلميت_فيرتيكال_هيبريد_اكسيس": "arlmet.vertical.HybridAxis",
    "ارلميت_فيرتيكال_هيبريد_اكسيس_إلى_بريسور": "arlmet.vertical.HybridAxis.to_pressure",
    "ارلميت_فيرتيكال_هيبريد_اكسيس_إلى_هيغت_اجل": "arlmet.vertical.HybridAxis.to_height_agl",
    "ارلميت_فيرتيكال_هيبسوميتريك_ز_اجل": "arlmet.vertical.hypsometric_z_agl",
    "ارلميت_فيرتيكال_ورف_اكسيس": "arlmet.vertical.WrfAxis",
    "ارلميت_فيرتيكال_ورف_اكسيس_إلى_بريسور": "arlmet.vertical.WrfAxis.to_pressure",
    "ارلميت_فيرتيكال_ورف_اكسيس_إلى_هيغت_اجل": "arlmet.vertical.WrfAxis.to_height_agl",
}

ARLMET_CONSTS = {
    "ارلميت_ارتشيفيس_ارتشيف_FTP_HOST": "arlmet.archives.Archive.FTP_HOST",
    "ارلميت_ارتشيفيس_ارتشيف_HTTP_BASE": "arlmet.archives.Archive.HTTP_BASE",
    "ارلميت_ارتشيفيس_ارتشيف_S3_بوكيت": "arlmet.archives.Archive.S3_BUCKET",
    "ارلميت_ريكورد_TYPE_تشيكينج": "arlmet.record.TYPE_CHECKING",
    "ارلميت_فيرتيكال_G": "arlmet.vertical.G",
    "ارلميت_فيرتيكال_R_D": "arlmet.vertical.R_D",
}

IMPORT_MODULES = ['arlmet', 'arlmet.archives', 'arlmet.packing', 'arlmet.record', 'arlmet.vertical']
IMPORT_CHECK = r"(?<![\w.])(?:arlmet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARLMET_HELP = [
    "# arlmet - مكتبة arlmet للغة APL",
]

_ARLMET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _arlmet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARLMET_CONSTS:
        return ARLMET_CONSTS[word]
    if word in ARLMET_FUNCS:
        return ARLMET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARLMET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARLMET_TOKEN.sub(_arlmet_replace, text)
