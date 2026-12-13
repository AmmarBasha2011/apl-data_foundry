"""مولّد تلقائياً — مكتبة data_foundry لـ APL.

مكتبة data_foundry للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية data_foundry، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATA_FOUNDRY_FUNCS = {
    "بيانات_فاوندري_داتاسيت_تشيكس_شغّل_كل_تشيكس": "data_foundry.dataset_checks.run_all_checks",
    "بيانات_فاوندري_ستشيما_بريديكتيف_ML_تاسك_ميتاداتا": "data_foundry.schema.PredictiveMLTaskMetadata",
    "بيانات_فاوندري_ستشيما_بريديكتيف_ML_تاسك_ميتاداتا_ديسكريب": "data_foundry.schema.PredictiveMLTaskMetadata.describe",
    "بيانات_فاوندري_ستشيما_بريديكتيف_ML_سبليتس_ميتاداتا": "data_foundry.schema.PredictiveMLSplitsMetadata",
    "بيانات_فاوندري_ستشيما_بريديكتيف_ML_سبليتس_ميتاداتا_ديسكريب": "data_foundry.schema.PredictiveMLSplitsMetadata.describe",
    "بيانات_فاوندري_ستشيما_داتاسيت_ميتاداتا": "data_foundry.schema.DatasetMetadata",
    "بيانات_فاوندري_ستشيما_داتاسيت_ميتاداتا_ديسكريب": "data_foundry.schema.DatasetMetadata.describe",
    "بيانات_فاوندري_ستشيما_ريسولف_واريهاوس_دير": "data_foundry.schema.resolve_warehouse_dir",
    "بيانات_فاوندري_كوراتيون_ريكومينداتيونس_جلب_ريكومينديد_سبليتس_ديمينسيونس": "data_foundry.curation_recommendations.get_recommended_splits_dimensions",
    "بيانات_فاوندري_كوراتيون_ريكومينداتيونس_جلب_ريكومينديد_مجمّع_سبليتس": "data_foundry.curation_recommendations.get_recommended_grouped_splits",
    "بيانات_فاوندري_كوراتيون_ريكومينداتيونس_جلب_ريكومينديد_يد_سبليتس": "data_foundry.curation_recommendations.get_recommended_iid_splits",
    "بيانات_فاوندري_كوراتيون_ريكومينداتيونس_سوبسامبل_تيمبورال": "data_foundry.curation_recommendations.subsample_temporal",
    "بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير": "data_foundry.curation_container.CuratedContainer",
    "بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_حمّل": "data_foundry.curation_container.CuratedContainer.load",
    "بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_حمّل_تيست_داتاسيت": "data_foundry.curation_container.CuratedContainer.load_test_dataset",
    "بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_ديسكريب": "data_foundry.curation_container.CuratedContainer.describe",
    "بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_ديسكريب_داتاسيت": "data_foundry.curation_container.CuratedContainer.describe_dataset",
    "بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_ديسكريب_كونتينير": "data_foundry.curation_container.CuratedContainer.describe_container",
    "بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_ساف": "data_foundry.curation_container.CuratedContainer.save",
    "بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_قائمة_يكسترا_فيليس": "data_foundry.curation_container.CuratedContainer.list_extra_files",
    "بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_يكسترا_ملف_مسار": "data_foundry.curation_container.CuratedContainer.extra_file_path",
    "بيانات_فاوندري_كوراتيون_كونتينير_كوراتيد_كونتينير_يملك_يكسترا_ملف": "data_foundry.curation_container.CuratedContainer.has_extra_file",
    "بيانات_فاوندري_وتيلس_تشيكسوم_ينكود_بيدانتيك_ميتاداتا": "data_foundry.utils.checksum.encode_pydantic_metadata",
    "بيانات_فاوندري_وتيلس_تشيكسوم_ينكود_داتاسيت": "data_foundry.utils.checksum.encode_dataset",
    "بيانات_فاوندري_يكسامبليس_جلب_توي_كونتينير_مسار": "data_foundry.examples.get_toy_container_path",
    "بيانات_فاوندري_يكسامبليس_حمّل_توي_كونتينير": "data_foundry.examples.load_toy_container",
}

DATA_FOUNDRY_CONSTS = {
    "بيانات_فاوندري_ستشيما_DATA_فاوندري_واريهاوس_ENV": "data_foundry.schema.DATA_FOUNDRY_WAREHOUSE_ENV",
    "بيانات_فاوندري_ستشيما_افتراضي_LOCAL_DATA_DIR": "data_foundry.schema.DEFAULT_LOCAL_DATA_DIR",
    "بيانات_فاوندري_كوراتيون_ريكومينداتيونس_TYPE_تشيكينج": "data_foundry.curation_recommendations.TYPE_CHECKING",
    "بيانات_فاوندري_كوراتيون_كونتينير_افتراضي_LOCAL_DATA_DIR": "data_foundry.curation_container.DEFAULT_LOCAL_DATA_DIR",
    "بيانات_فاوندري_كوليكتيونس_DATA_فاوندري_CACHE_ENV": "data_foundry.collections.DATA_FOUNDRY_CACHE_ENV",
    "بيانات_فاوندري_يكسامبليس_TOY_كونتينير_UUID": "data_foundry.examples.TOY_CONTAINER_UUID",
    "بيانات_فاوندري_يكسامبليس_TOY_كونتينير_فريد_NAME": "data_foundry.examples.TOY_CONTAINER_UNIQUE_NAME",
}

IMPORT_MODULES = ['data_foundry', 'data_foundry.collections', 'data_foundry.curation_container', 'data_foundry.curation_recommendations', 'data_foundry.dataset_checks', 'data_foundry.examples', 'data_foundry.schema', 'data_foundry.utils.checksum']
IMPORT_CHECK = r"(?<![\w.])(?:data_foundry)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATA_FOUNDRY_HELP = [
    "# data_foundry - مكتبة data_foundry للغة APL",
]

_DATA_FOUNDRY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _data_foundry_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATA_FOUNDRY_CONSTS:
        return DATA_FOUNDRY_CONSTS[word]
    if word in DATA_FOUNDRY_FUNCS:
        return DATA_FOUNDRY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATA_FOUNDRY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATA_FOUNDRY_TOKEN.sub(_data_foundry_replace, text)
