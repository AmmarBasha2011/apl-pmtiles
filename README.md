Last updated: 2026-12-04

# مكتبة pmtiles للغة APL

مكتبة pmtiles للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pmtiles`.

## التثبيت

```
عمار مكتبة تحميل pmtiles
```

أو من داخل مشروعك:

```apl
استورد pmtiles
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pmtiles`، فلازم تكون متسطبة:

```
pip install pmtiles
```

## الكلمات اللي بتضيفها

**46 عنصراً عربياً** (الدوال: 45، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بمتيليس_تيل_اقرأ_فارينت` | `pmtiles.tile.read_varint` | دالة |
| `بمتيليس_تيل_اكتب_فارينت` | `pmtiles.tile.write_varint` | دالة |
| `بمتيليس_تيل_تيل_نوع` | `pmtiles.tile.TileType` | دالة |
| `بمتيليس_تيل_تيليد_إلى_زكسي` | `pmtiles.tile.tileid_to_zxy` | دالة |
| `بمتيليس_تيل_جد_تيل` | `pmtiles.tile.find_tile` | دالة |
| `بمتيليس_تيل_دوّر` | `pmtiles.tile.rotate` | دالة |
| `بمتيليس_تيل_ديسيرياليز_ديريكتوري` | `pmtiles.tile.deserialize_directory` | دالة |
| `بمتيليس_تيل_ديسيرياليز_هيدير` | `pmtiles.tile.deserialize_header` | دالة |
| `بمتيليس_تيل_زكسي_إلى_تيليد` | `pmtiles.tile.zxy_to_tileid` | دالة |
| `بمتيليس_تيل_سبيك_فيرسيون_ونسوبورتيد` | `pmtiles.tile.SpecVersionUnsupported` | دالة |
| `بمتيليس_تيل_سيرياليز_ديريكتوري` | `pmtiles.tile.serialize_directory` | دالة |
| `بمتيليس_تيل_سيرياليز_هيدير` | `pmtiles.tile.serialize_header` | دالة |
| `بمتيليس_تيل_كومبريسيون` | `pmtiles.tile.Compression` | دالة |
| `بمتيليس_تيل_ماجيك_رقم_نوت_فاوند` | `pmtiles.tile.MagicNumberNotFound` | دالة |
| `بمتيليس_تيل_هيدير_قاموس` | `pmtiles.tile.HeaderDict` | دالة |
| `بمتيليس_تيل_ينتري` | `pmtiles.tile.Entry` | دالة |
| `بمتيليس_ريدير_ترافيرس` | `pmtiles.reader.traverse` | دالة |
| `بمتيليس_ريدير_ريدير` | `pmtiles.reader.Reader` | دالة |
| `بمتيليس_ريدير_ريدير_جلب` | `pmtiles.reader.Reader.get` | دالة |
| `بمتيليس_ريدير_ريدير_ميتاداتا` | `pmtiles.reader.Reader.metadata` | دالة |
| `بمتيليس_ريدير_ريدير_هيدير` | `pmtiles.reader.Reader.header` | دالة |
| `بمتيليس_ريدير_كل_تيليس` | `pmtiles.reader.all_tiles` | دالة |
| `بمتيليس_ريدير_ماب_ساورك` | `pmtiles.reader.MmapSource` | دالة |
| `بمتيليس_ريدير_ميموري_ساورك` | `pmtiles.reader.MemorySource` | دالة |
| `بمتيليس_ف_2_حمّل_ديريكتوري` | `pmtiles.v2.load_directory` | دالة |
| `بمتيليس_ف_2_ريدير` | `pmtiles.v2.Reader` | دالة |
| `بمتيليس_ف_2_ريدير_تيليس` | `pmtiles.v2.Reader.tiles` | دالة |
| `بمتيليس_ف_2_ريدير_جلب` | `pmtiles.v2.Reader.get` | دالة |
| `بمتيليس_ف_2_ريدير_هيدير` | `pmtiles.v2.Reader.header` | دالة |
| `بمتيليس_ف_2_هيدير` | `pmtiles.v2.Header` | دالة |
| `بمتيليس_كونفيرت_بمتيليس_إلى_دير` | `pmtiles.convert.pmtiles_to_dir` | دالة |
| `بمتيليس_كونفيرت_بمتيليس_إلى_مبتيليس` | `pmtiles.convert.pmtiles_to_mbtiles` | دالة |
| `بمتيليس_كونفيرت_جلب_ديرس` | `pmtiles.convert.get_dirs` | دالة |
| `بمتيليس_كونفيرت_ديسك_إلى_بمتيليس` | `pmtiles.convert.disk_to_pmtiles` | دالة |
| `بمتيليس_كونفيرت_فليب_ي` | `pmtiles.convert.flip_y` | دالة |
| `بمتيليس_كونفيرت_مبتيليس_إلى_بمتيليس` | `pmtiles.convert.mbtiles_to_pmtiles` | دالة |
| `بمتيليس_كونفيرت_مبتيليس_إلى_هيدير_جسون` | `pmtiles.convert.mbtiles_to_header_json` | دالة |
| `بمتيليس_وريتير_اكتب` | `pmtiles.writer.write` | دالة |
| `بمتيليس_وريتير_بويلد_روتس_ليفيس` | `pmtiles.writer.build_roots_leaves` | دالة |
| `بمتيليس_وريتير_فيناليز_هيدير` | `pmtiles.writer.finalize_header` | دالة |
| `بمتيليس_وريتير_وبتيميز_ديريكتوريس` | `pmtiles.writer.optimize_directories` | دالة |
| `بمتيليس_وريتير_وريتير` | `pmtiles.writer.Writer` | دالة |
| `بمتيليس_وريتير_وريتير_اكتب_تيل` | `pmtiles.writer.Writer.write_tile` | دالة |
| `بمتيليس_وريتير_وريتير_فيناليز` | `pmtiles.writer.Writer.finalize` | دالة |
| `بمتيليس_ينتري` | `pmtiles.Entry` | دالة |
| `بمتيليس_تيل_TYPE_تشيكينج` | `pmtiles.tile.TYPE_CHECKING` | ثابت |
