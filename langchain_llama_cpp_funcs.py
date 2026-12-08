"""مولّد تلقائياً — مكتبة langchain_llama_cpp لـ APL.

مكتبة langchain_llama_cpp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_llama_cpp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_LLAMA_CPP_FUNCS = {
    "لانجتشين_لاما_كب_تشات_موديلس_تشات_لاما": "langchain_llama_cpp.chat_models.ChatLlama",
    "لانجتشين_لاما_كب_تشات_موديلس_تشات_لاما_بيند_تولس": "langchain_llama_cpp.chat_models.ChatLlama.bind_tools",
    "لانجتشين_لاما_كب_تشات_موديلس_تشات_لاما_جلب_سيرفير_ديفاولتس": "langchain_llama_cpp.chat_models.ChatLlama.get_server_defaults",
    "لانجتشين_لاما_كب_تشات_موديلس_تشات_لاما_موديل_بوست_ينيت": "langchain_llama_cpp.chat_models.ChatLlama.model_post_init",
    "لانجتشين_لاما_كب_تشات_موديلس_تشات_لاما_ويث_ستروكتوريد_اوتبوت": "langchain_llama_cpp.chat_models.ChatLlama.with_structured_output",
    "لانجتشين_لاما_كب_تشات_موديلس_ريكويست_فيلد_ناميس": "langchain_llama_cpp.chat_models.request_field_names",
    "لانجتشين_لاما_كب_كونتينت_بلوكس_ترانسلات_كونتينت": "langchain_llama_cpp.content_blocks.translate_content",
    "لانجتشين_لاما_كب_كونتينت_بلوكس_ترانسلات_كونتينت_مقطع": "langchain_llama_cpp.content_blocks.translate_content_chunk",
    "لانجتشين_لاما_كب_وتيلس_بريتي_برينت": "langchain_llama_cpp.utils.pretty_print",
    "لانجتشين_لاما_كب_وتيلس_بريتي_ريبر": "langchain_llama_cpp.utils.pretty_repr",
    "لانجتشين_لاما_كب_يكسيبتيونس_خطأ_فروم_تدفق_يفينت": "langchain_llama_cpp.exceptions.error_from_stream_event",
    "لانجتشين_لاما_كب_يكسيبتيونس_خطأ_فروم_ترانسبورت": "langchain_llama_cpp.exceptions.error_from_transport",
    "لانجتشين_لاما_كب_يكسيبتيونس_خطأ_فروم_ريسبونس": "langchain_llama_cpp.exceptions.error_from_response",
    "لانجتشين_لاما_كب_يكسيبتيونس_خطأ_فروم_كوت_وف_تدفق": "langchain_llama_cpp.exceptions.error_from_cut_off_stream",
    "لانجتشين_لاما_كب_يكسيبتيونس_لاما_API_خطأ": "langchain_llama_cpp.exceptions.LlamaAPIError",
    "لانجتشين_لاما_كب_يكسيبتيونس_لاما_اوثينتيكاتيون_خطأ": "langchain_llama_cpp.exceptions.LlamaAuthenticationError",
    "لانجتشين_لاما_كب_يكسيبتيونس_لاما_بيرميسيون_دينيد_خطأ": "langchain_llama_cpp.exceptions.LlamaPermissionDeniedError",
    "لانجتشين_لاما_كب_يكسيبتيونس_لاما_كونتيكست_وفيرفلو_خطأ": "langchain_llama_cpp.exceptions.LlamaContextOverflowError",
    "لانجتشين_لاما_كب_يكسيبتيونس_لاما_كونيكتيون_خطأ": "langchain_llama_cpp.exceptions.LlamaConnectionError",
    "لانجتشين_لاما_كب_يكسيبتيونس_لاما_معدل_حد_خطأ": "langchain_llama_cpp.exceptions.LlamaRateLimitError",
    "لانجتشين_لاما_كب_يكسيبتيونس_لاما_مهلة_خطأ": "langchain_llama_cpp.exceptions.LlamaTimeoutError",
    "لانجتشين_لاما_كب_يكسيبتيونس_لاما_موديل_نوت_فاوند_خطأ": "langchain_llama_cpp.exceptions.LlamaModelNotFoundError",
    "لانجتشين_لاما_كب_يكسيبتيونس_لاما_ينفاليد_ريكويست_خطأ": "langchain_llama_cpp.exceptions.LlamaInvalidRequestError",
}

LANGCHAIN_LLAMA_CPP_CONSTS = {
    "لانجتشين_لاما_كب_تشات_موديلس_CHAT_كومبليتيونس": "langchain_llama_cpp.chat_models.CHAT_COMPLETIONS",
    "لانجتشين_لاما_كب_تشات_موديلس_JSON_فورمات_ينستروكتيونس": "langchain_llama_cpp.chat_models.JSON_FORMAT_INSTRUCTIONS",
    "لانجتشين_لاما_كب_تشات_موديلس_MAX_RETRY_AFTER": "langchain_llama_cpp.chat_models.MAX_RETRY_AFTER",
    "لانجتشين_لاما_كب_تشات_موديلس_MAX_RETRY_DELAY": "langchain_llama_cpp.chat_models.MAX_RETRY_DELAY",
    "لانجتشين_لاما_كب_تشات_موديلس_MODEL_بروفيدير": "langchain_llama_cpp.chat_models.MODEL_PROVIDER",
    "لانجتشين_لاما_كب_تشات_موديلس_ينيتيال_RETRY_DELAY": "langchain_llama_cpp.chat_models.INITIAL_RETRY_DELAY",
    "لانجتشين_لاما_كب_كونتينت_بلوكس_MODEL_بروفيدير": "langchain_llama_cpp.content_blocks.MODEL_PROVIDER",
}

IMPORT_MODULES = ['langchain_llama_cpp', 'langchain_llama_cpp.chat_models', 'langchain_llama_cpp.content_blocks', 'langchain_llama_cpp.exceptions', 'langchain_llama_cpp.utils']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_llama_cpp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_LLAMA_CPP_HELP = [
    "# langchain_llama_cpp - مكتبة langchain_llama_cpp للغة APL",
]

_LANGCHAIN_LLAMA_CPP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_llama_cpp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_LLAMA_CPP_CONSTS:
        return LANGCHAIN_LLAMA_CPP_CONSTS[word]
    if word in LANGCHAIN_LLAMA_CPP_FUNCS:
        return LANGCHAIN_LLAMA_CPP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_LLAMA_CPP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_LLAMA_CPP_TOKEN.sub(_langchain_llama_cpp_replace, text)
