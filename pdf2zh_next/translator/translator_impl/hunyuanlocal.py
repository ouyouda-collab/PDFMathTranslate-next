from pdf2zh.book_reference import REFERENCE_ECHO, cache_key
from pdf2zh.hunyuan_local import LocalModel, MODEL_ID
from pdf2zh_next.translator.base_translator import BaseTranslator


class HunyuanLocalTranslator(BaseTranslator):
    name = "hunyuan-local"
    cache_key = staticmethod(cache_key)

    def __init__(self, settings, rate_limiter):
        super().__init__(settings, rate_limiter)
        self.local_model = LocalModel()
        self.add_cache_impact_parameters("model", MODEL_ID)

    def do_translate(self, text, rate_limit_params=None):
        return self.local_model.translate(text, self.lang_out)

    def valid_cached_translation(self, translation):
        return not REFERENCE_ECHO.search(translation)
