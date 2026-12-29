Last updated: 2026-12-17

# مكتبة arlmet للغة APL

مكتبة arlmet للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `arlmet`.

## التثبيت

```
عمار مكتبة تحميل arlmet
```

أو من داخل مشروعك:

```apl
استورد arlmet
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `arlmet`، فلازم تكون متسطبة:

```
pip install arlmet
```

## الكلمات اللي بتضيفها

**49 عنصراً عربياً** (الدوال: 43، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ارلميت_ارتشيفيس_GDAS_0_ب_5_ارتشيف` | `arlmet.archives.GDAS0p5Archive` | دالة |
| `ارلميت_ارتشيفيس_GDAS_ارتشيف` | `arlmet.archives.GDASArchive` | دالة |
| `ارلميت_ارتشيفيس_GFS_ارتشيف` | `arlmet.archives.GFSArchive` | دالة |
| `ارلميت_ارتشيفيس_HRRR_ارتشيف` | `arlmet.archives.HRRRArchive` | دالة |
| `ارلميت_ارتشيفيس_HRR_رف_1_ارتشيف` | `arlmet.archives.HRRRv1Archive` | دالة |
| `ارلميت_ارتشيفيس_NAMS_ارتشيف` | `arlmet.archives.NAMSArchive` | دالة |
| `ارلميت_ارتشيفيس_NAM_ارتشيف` | `arlmet.archives.NAMArchive` | دالة |
| `ارلميت_ارتشيفيس_NARR_ارتشيف` | `arlmet.archives.NARRArchive` | دالة |
| `ارلميت_ارتشيفيس_WRF_27_كم_ارتشيف` | `arlmet.archives.WRF27kmArchive` | دالة |
| `ارلميت_ارتشيفيس_ارتشيف` | `arlmet.archives.Archive` | دالة |
| `ارلميت_ارتشيفيس_ارتشيف_باثس_فور_مدى` | `arlmet.archives.Archive.paths_for_range` | دالة |
| `ارلميت_ارتشيفيس_ارتشيف_تزامن` | `arlmet.archives.Archive.sync` | دالة |
| `ارلميت_ارتشيفيس_ارتشيف_فيتش` | `arlmet.archives.Archive.fetch` | دالة |
| `ارلميت_ارتشيفيس_تزامن_نتيجة` | `arlmet.archives.SyncResult` | دالة |
| `ارلميت_ارتشيفيس_جلب_ارتشيف` | `arlmet.archives.get_archive` | دالة |
| `ارلميت_ارتشيفيس_ريناليسيس_ارتشيف` | `arlmet.archives.ReanalysisArchive` | دالة |
| `ارلميت_باكينج_باك` | `arlmet.packing.pack` | دالة |
| `ارلميت_باكينج_كالكولات_تشيكسوم` | `arlmet.packing.calculate_checksum` | دالة |
| `ارلميت_باكينج_ونباك` | `arlmet.packing.unpack` | دالة |
| `ارلميت_ريكورد_بيانات_ريكورد` | `arlmet.record.DataRecord` | دالة |
| `ارلميت_ريكورد_بيانات_ريكورد_إلى_كساري` | `arlmet.record.DataRecord.to_xarray` | دالة |
| `ارلميت_ريكورد_بيانات_ريكورد_اقرأ` | `arlmet.record.DataRecord.read` | دالة |
| `ارلميت_ريكورد_بيانات_ريكورد_فيريفي_تشيكسوم` | `arlmet.record.DataRecord.verify_checksum` | دالة |
| `ارلميت_فيرتيكال_بريسور_اكسيس` | `arlmet.vertical.PressureAxis` | دالة |
| `ارلميت_فيرتيكال_بريسور_اكسيس_إلى_بريسور` | `arlmet.vertical.PressureAxis.to_pressure` | دالة |
| `ارلميت_فيرتيكال_بريسور_اكسيس_إلى_هيغت_اجل` | `arlmet.vertical.PressureAxis.to_height_agl` | دالة |
| `ارلميت_فيرتيكال_تيرين_اكسيس` | `arlmet.vertical.TerrainAxis` | دالة |
| `ارلميت_فيرتيكال_تيرين_اكسيس_إلى_بريسور` | `arlmet.vertical.TerrainAxis.to_pressure` | دالة |
| `ارلميت_فيرتيكال_تيرين_اكسيس_إلى_هيغت_اجل` | `arlmet.vertical.TerrainAxis.to_height_agl` | دالة |
| `ارلميت_فيرتيكال_سيجما_اكسيس` | `arlmet.vertical.SigmaAxis` | دالة |
| `ارلميت_فيرتيكال_سيجما_اكسيس_إلى_بريسور` | `arlmet.vertical.SigmaAxis.to_pressure` | دالة |
| `ارلميت_فيرتيكال_سيجما_اكسيس_إلى_هيغت_اجل` | `arlmet.vertical.SigmaAxis.to_height_agl` | دالة |
| `ارلميت_فيرتيكال_فيرتيكال_اكسيس` | `arlmet.vertical.VerticalAxis` | دالة |
| `ارلميت_فيرتيكال_فيرتيكال_اكسيس_إلى_بريسور` | `arlmet.vertical.VerticalAxis.to_pressure` | دالة |
| `ارلميت_فيرتيكال_فيرتيكال_اكسيس_إلى_هيغت_اجل` | `arlmet.vertical.VerticalAxis.to_height_agl` | دالة |
| `ارلميت_فيرتيكال_فيرتيكال_اكسيس_فروم_علم` | `arlmet.vertical.VerticalAxis.from_flag` | دالة |
| `ارلميت_فيرتيكال_هيبريد_اكسيس` | `arlmet.vertical.HybridAxis` | دالة |
| `ارلميت_فيرتيكال_هيبريد_اكسيس_إلى_بريسور` | `arlmet.vertical.HybridAxis.to_pressure` | دالة |
| `ارلميت_فيرتيكال_هيبريد_اكسيس_إلى_هيغت_اجل` | `arlmet.vertical.HybridAxis.to_height_agl` | دالة |
| `ارلميت_فيرتيكال_هيبسوميتريك_ز_اجل` | `arlmet.vertical.hypsometric_z_agl` | دالة |
| `ارلميت_فيرتيكال_ورف_اكسيس` | `arlmet.vertical.WrfAxis` | دالة |
| `ارلميت_فيرتيكال_ورف_اكسيس_إلى_بريسور` | `arlmet.vertical.WrfAxis.to_pressure` | دالة |
| `ارلميت_فيرتيكال_ورف_اكسيس_إلى_هيغت_اجل` | `arlmet.vertical.WrfAxis.to_height_agl` | دالة |
| `ارلميت_ارتشيفيس_ارتشيف_FTP_HOST` | `arlmet.archives.Archive.FTP_HOST` | ثابت |
| `ارلميت_ارتشيفيس_ارتشيف_HTTP_BASE` | `arlmet.archives.Archive.HTTP_BASE` | ثابت |
| `ارلميت_ارتشيفيس_ارتشيف_S3_بوكيت` | `arlmet.archives.Archive.S3_BUCKET` | ثابت |
| `ارلميت_ريكورد_TYPE_تشيكينج` | `arlmet.record.TYPE_CHECKING` | ثابت |
| `ارلميت_فيرتيكال_G` | `arlmet.vertical.G` | ثابت |
| `ارلميت_فيرتيكال_R_D` | `arlmet.vertical.R_D` | ثابت |
