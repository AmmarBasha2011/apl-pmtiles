"""مولّد تلقائياً — مكتبة pmtiles لـ APL.

مكتبة pmtiles للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pmtiles، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PMTILES_FUNCS = {
    "بمتيليس_تيل_اقرأ_فارينت": "pmtiles.tile.read_varint",
    "بمتيليس_تيل_اكتب_فارينت": "pmtiles.tile.write_varint",
    "بمتيليس_تيل_تيل_نوع": "pmtiles.tile.TileType",
    "بمتيليس_تيل_تيليد_إلى_زكسي": "pmtiles.tile.tileid_to_zxy",
    "بمتيليس_تيل_جد_تيل": "pmtiles.tile.find_tile",
    "بمتيليس_تيل_دوّر": "pmtiles.tile.rotate",
    "بمتيليس_تيل_ديسيرياليز_ديريكتوري": "pmtiles.tile.deserialize_directory",
    "بمتيليس_تيل_ديسيرياليز_هيدير": "pmtiles.tile.deserialize_header",
    "بمتيليس_تيل_زكسي_إلى_تيليد": "pmtiles.tile.zxy_to_tileid",
    "بمتيليس_تيل_سبيك_فيرسيون_ونسوبورتيد": "pmtiles.tile.SpecVersionUnsupported",
    "بمتيليس_تيل_سيرياليز_ديريكتوري": "pmtiles.tile.serialize_directory",
    "بمتيليس_تيل_سيرياليز_هيدير": "pmtiles.tile.serialize_header",
    "بمتيليس_تيل_كومبريسيون": "pmtiles.tile.Compression",
    "بمتيليس_تيل_ماجيك_رقم_نوت_فاوند": "pmtiles.tile.MagicNumberNotFound",
    "بمتيليس_تيل_هيدير_قاموس": "pmtiles.tile.HeaderDict",
    "بمتيليس_تيل_ينتري": "pmtiles.tile.Entry",
    "بمتيليس_ريدير_ترافيرس": "pmtiles.reader.traverse",
    "بمتيليس_ريدير_ريدير": "pmtiles.reader.Reader",
    "بمتيليس_ريدير_ريدير_جلب": "pmtiles.reader.Reader.get",
    "بمتيليس_ريدير_ريدير_ميتاداتا": "pmtiles.reader.Reader.metadata",
    "بمتيليس_ريدير_ريدير_هيدير": "pmtiles.reader.Reader.header",
    "بمتيليس_ريدير_كل_تيليس": "pmtiles.reader.all_tiles",
    "بمتيليس_ريدير_ماب_ساورك": "pmtiles.reader.MmapSource",
    "بمتيليس_ريدير_ميموري_ساورك": "pmtiles.reader.MemorySource",
    "بمتيليس_ف_2_حمّل_ديريكتوري": "pmtiles.v2.load_directory",
    "بمتيليس_ف_2_ريدير": "pmtiles.v2.Reader",
    "بمتيليس_ف_2_ريدير_تيليس": "pmtiles.v2.Reader.tiles",
    "بمتيليس_ف_2_ريدير_جلب": "pmtiles.v2.Reader.get",
    "بمتيليس_ف_2_ريدير_هيدير": "pmtiles.v2.Reader.header",
    "بمتيليس_ف_2_هيدير": "pmtiles.v2.Header",
    "بمتيليس_كونفيرت_بمتيليس_إلى_دير": "pmtiles.convert.pmtiles_to_dir",
    "بمتيليس_كونفيرت_بمتيليس_إلى_مبتيليس": "pmtiles.convert.pmtiles_to_mbtiles",
    "بمتيليس_كونفيرت_جلب_ديرس": "pmtiles.convert.get_dirs",
    "بمتيليس_كونفيرت_ديسك_إلى_بمتيليس": "pmtiles.convert.disk_to_pmtiles",
    "بمتيليس_كونفيرت_فليب_ي": "pmtiles.convert.flip_y",
    "بمتيليس_كونفيرت_مبتيليس_إلى_بمتيليس": "pmtiles.convert.mbtiles_to_pmtiles",
    "بمتيليس_كونفيرت_مبتيليس_إلى_هيدير_جسون": "pmtiles.convert.mbtiles_to_header_json",
    "بمتيليس_وريتير_اكتب": "pmtiles.writer.write",
    "بمتيليس_وريتير_بويلد_روتس_ليفيس": "pmtiles.writer.build_roots_leaves",
    "بمتيليس_وريتير_فيناليز_هيدير": "pmtiles.writer.finalize_header",
    "بمتيليس_وريتير_وبتيميز_ديريكتوريس": "pmtiles.writer.optimize_directories",
    "بمتيليس_وريتير_وريتير": "pmtiles.writer.Writer",
    "بمتيليس_وريتير_وريتير_اكتب_تيل": "pmtiles.writer.Writer.write_tile",
    "بمتيليس_وريتير_وريتير_فيناليز": "pmtiles.writer.Writer.finalize",
    "بمتيليس_ينتري": "pmtiles.Entry",
}

PMTILES_CONSTS = {
    "بمتيليس_تيل_TYPE_تشيكينج": "pmtiles.tile.TYPE_CHECKING",
}

IMPORT_MODULES = ['pmtiles', 'pmtiles.convert', 'pmtiles.reader', 'pmtiles.tile', 'pmtiles.v2', 'pmtiles.writer']
IMPORT_CHECK = r"(?<![\w.])(?:pmtiles)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PMTILES_HELP = [
    "# pmtiles - مكتبة pmtiles للغة APL",
]

_PMTILES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pmtiles_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PMTILES_CONSTS:
        return PMTILES_CONSTS[word]
    if word in PMTILES_FUNCS:
        return PMTILES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PMTILES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PMTILES_TOKEN.sub(_pmtiles_replace, text)
