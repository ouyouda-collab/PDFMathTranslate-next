import unicodedata
from pdf2zh_next.config.model import SettingsModel
from pdf2zh_next.translator.base_rate_limiter import BaseRateLimiter
from pdf2zh_next.translator.base_translator import BaseTranslator


def remove_control_characters(s):
    return "".join(ch for ch in s if unicodedata.category(ch)[0] != "C")


class GoogleTranslator(BaseTranslator):
    name = "google"
    lang_map = {"zh": "zh-CN"}

    def __init__(
        self,
        settings: SettingsModel,
        rate_limiter: BaseRateLimiter,
    ):
        super().__init__(settings, rate_limiter)
        # The parent app's precise bridge supplies its source root via PYTHONPATH.
        from pdf2zh.google_transport import GoogleTranslateTransport

        self.transport = GoogleTranslateTransport(
            self.lang_in, self.lang_out,
            max_workers=settings.translation.pool_max_workers or settings.translation.qps,
        )
        self.add_cache_impact_parameters("endpoint", "google-json-gtx")

    def do_translate(self, text, rate_limit_params: dict = None):
        return remove_control_characters(self.transport.translate(text))
