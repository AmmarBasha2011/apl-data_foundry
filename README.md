# مكتبة data_foundry للغة APL

مكتبة data_foundry للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `data_foundry`.

## التثبيت

```
عمار مكتبة تحميل data_foundry
```

أو من داخل مشروعك:

```apl
استورد data_foundry
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `data_foundry`، فلازم تكون متسطبة:

```
pip install data-foundry
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 26، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيانات_فاوندري_داتاسيت_تشيكس_شغّل_كل_تشيكس` | `data_foundry.dataset_checks.run_all_checks` | دالة |
| `بيانات_فاوندري_ستشيما_بريديكتيف_ML_تاسك_ميتاداتا` | `data_foundry.schema.PredictiveMLTaskMetadata` | دالة |
| `بيانات_فاوندري_ستشيما_بريديكتيف_ML_تاسك_ميتاداتا_ديسكريب` | `data_foundry.schema.PredictiveMLTaskMetadata.describe` | دالة |
| `بيانات_فاوندري_ستشيما_بريديكتيف_ML_سبليتس_ميتاداتا` | `data_foundry.schema.PredictiveMLSplitsMetadata` | دالة |
| `بيانات_فاوندري_ستشيما_بريديكتيف_ML_سبليتس_ميتاداتا_ديسكريب` | `data_foundry.schema.PredictiveMLSplitsMetadata.describe` | دالة |
| `بيانات_فاوندري_ستشيما_داتاسيت_ميتاداتا` | `data_foundry.schema.DatasetMetadata` | دالة |
| `بيانات_فاوندري_ستشيما_داتاسيت_ميتاداتا_ديسكريب` | `data_foundry.schema.DatasetMetadata.describe` | دالة |
| `بيانات_فاوندري_ستشيما_ريسولف_واريهاوس_دير` | `data_foundry.schema.resolve_warehouse_dir` | دالة |
| `بيانات_فاوندري_كوراتيون_ريكومينداتيونس_جلب_ريكومينديد_سبليتس_ديمينسيونس` | `data_foundry.curation_recommendations.get_recommended_splits_dimensions` | دالة |
| `بيانات_فاوندري_كوراتيون_ريكومينداتيونس_جلب_ريكومينديد_مجمّع_سبليتس` | `data_foundry.curation_recommendations.get_recommended_grouped_splits` | دالة |
| `بيانات_فاوندري_كوراتيون_ريكومينداتيونس_جلب_ريكومينديد_يد_سبليتس` | `data_foundry.curation_recommendations.get_recommended_iid_splits` | دالة |
| `بيانات_فاوندري_كوراتيون_ريكومينداتيونس_سوبسامبل_تيمبورال` | `data_foundry.curation_recommendations.subsample_temporal` | دالة |
| `بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير` | `data_foundry.curation_container.CuratedContainer` | دالة |
| `بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_حمّل` | `data_foundry.curation_container.CuratedContainer.load` | دالة |
| `بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_حمّل_تيست_داتاسيت` | `data_foundry.curation_container.CuratedContainer.load_test_dataset` | دالة |
| `بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_ديسكريب` | `data_foundry.curation_container.CuratedContainer.describe` | دالة |
| `بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_ديسكريب_داتاسيت` | `data_foundry.curation_container.CuratedContainer.describe_dataset` | دالة |
| `بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_ديسكريب_كونتينير` | `data_foundry.curation_container.CuratedContainer.describe_container` | دالة |
| `بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_ساف` | `data_foundry.curation_container.CuratedContainer.save` | دالة |
| `بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_قائمة_يكسترا_فيليس` | `data_foundry.curation_container.CuratedContainer.list_extra_files` | دالة |
| `بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_يكسترا_ملف_مسار` | `data_foundry.curation_container.CuratedContainer.extra_file_path` | دالة |
| `بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_يملك_يكسترا_ملف` | `data_foundry.curation_container.CuratedContainer.has_extra_file` | دالة |
| `بيانات_فاوندري_وتيلس_تشيكسوم_ينكود_بيدانتيك_ميتاداتا` | `data_foundry.utils.checksum.encode_pydantic_metadata` | دالة |
| `بيانات_فاوندري_وتيلس_تشيكسوم_ينكود_داتاسيت` | `data_foundry.utils.checksum.encode_dataset` | دالة |
| `بيانات_فاوندري_يكسامبليس_جلب_توي_كونتينير_مسار` | `data_foundry.examples.get_toy_container_path` | دالة |
| `بيانات_فاوندري_يكسامبليس_حمّل_توي_كونتينير` | `data_foundry.examples.load_toy_container` | دالة |
| `بيانات_فاوندري_ستشيما_DATA_فاوندري_واريهاوس_ENV` | `data_foundry.schema.DATA_FOUNDRY_WAREHOUSE_ENV` | ثابت |
| `بيانات_فاوندري_ستشيما_افتراضي_LOCAL_DATA_DIR` | `data_foundry.schema.DEFAULT_LOCAL_DATA_DIR` | ثابت |
| `بيانات_فاوندري_كوراتيون_ريكومينداتيونس_TYPE_تشيكينج` | `data_foundry.curation_recommendations.TYPE_CHECKING` | ثابت |
| `بيانات_فاوندري_كوراتيون_كونتينير_افتراضي_LOCAL_DATA_DIR` | `data_foundry.curation_container.DEFAULT_LOCAL_DATA_DIR` | ثابت |
| `بيانات_فاوندري_كوليكتيونس_DATA_فاوندري_CACHE_ENV` | `data_foundry.collections.DATA_FOUNDRY_CACHE_ENV` | ثابت |
| `بيانات_فاوندري_يكسامبليس_TOY_كونتينير_UUID` | `data_foundry.examples.TOY_CONTAINER_UUID` | ثابت |
| `بيانات_فاوندري_يكسامبليس_TOY_كونتينير_فريد_NAME` | `data_foundry.examples.TOY_CONTAINER_UNIQUE_NAME` | ثابت |
