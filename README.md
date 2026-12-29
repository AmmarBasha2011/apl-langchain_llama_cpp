Last updated: 2026-12-08

# مكتبة langchain_llama_cpp للغة APL

مكتبة langchain_llama_cpp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `langchain_llama_cpp`.

## التثبيت

```
عمار مكتبة تحميل langchain_llama_cpp
```

أو من داخل مشروعك:

```apl
استورد langchain_llama_cpp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `langchain_llama_cpp`، فلازم تكون متسطبة:

```
pip install langchain-llama-cpp
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 23، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لانجتشين_لاما_كب_تشات_موديلس_تشات_لاما` | `langchain_llama_cpp.chat_models.ChatLlama` | دالة |
| `لانجتشين_لاما_كب_تشات_موديلس_تشات_لاما_بيند_تولس` | `langchain_llama_cpp.chat_models.ChatLlama.bind_tools` | دالة |
| `لانجتشين_لاما_كب_تشات_موديلس_تشات_لاما_جلب_سيرفير_ديفاولتس` | `langchain_llama_cpp.chat_models.ChatLlama.get_server_defaults` | دالة |
| `لانجتشين_لاما_كب_تشات_موديلس_تشات_لاما_موديل_بوست_ينيت` | `langchain_llama_cpp.chat_models.ChatLlama.model_post_init` | دالة |
| `لانجتشين_لاما_كب_تشات_موديلس_تشات_لاما_ويث_ستروكتوريد_اوتبوت` | `langchain_llama_cpp.chat_models.ChatLlama.with_structured_output` | دالة |
| `لانجتشين_لاما_كب_تشات_موديلس_ريكويست_فيلد_ناميس` | `langchain_llama_cpp.chat_models.request_field_names` | دالة |
| `لانجتشين_لاما_كب_كونتينت_بلوكس_ترانسلات_كونتينت` | `langchain_llama_cpp.content_blocks.translate_content` | دالة |
| `لانجتشين_لاما_كب_كونتينت_بلوكس_ترانسلات_كونتينت_مقطع` | `langchain_llama_cpp.content_blocks.translate_content_chunk` | دالة |
| `لانجتشين_لاما_كب_وتيلس_بريتي_برينت` | `langchain_llama_cpp.utils.pretty_print` | دالة |
| `لانجتشين_لاما_كب_وتيلس_بريتي_ريبر` | `langchain_llama_cpp.utils.pretty_repr` | دالة |
| `لانجتشين_لاما_كب_يكسيبتيونس_خطأ_فروم_تدفق_يفينت` | `langchain_llama_cpp.exceptions.error_from_stream_event` | دالة |
| `لانجتشين_لاما_كب_يكسيبتيونس_خطأ_فروم_ترانسبورت` | `langchain_llama_cpp.exceptions.error_from_transport` | دالة |
| `لانجتشين_لاما_كب_يكسيبتيونس_خطأ_فروم_ريسبونس` | `langchain_llama_cpp.exceptions.error_from_response` | دالة |
| `لانجتشين_لاما_كب_يكسيبتيونس_خطأ_فروم_كوت_وف_تدفق` | `langchain_llama_cpp.exceptions.error_from_cut_off_stream` | دالة |
| `لانجتشين_لاما_كب_يكسيبتيونس_لاما_API_خطأ` | `langchain_llama_cpp.exceptions.LlamaAPIError` | دالة |
| `لانجتشين_لاما_كب_يكسيبتيونس_لاما_اوثينتيكاتيون_خطأ` | `langchain_llama_cpp.exceptions.LlamaAuthenticationError` | دالة |
| `لانجتشين_لاما_كب_يكسيبتيونس_لاما_بيرميسيون_دينيد_خطأ` | `langchain_llama_cpp.exceptions.LlamaPermissionDeniedError` | دالة |
| `لانجتشين_لاما_كب_يكسيبتيونس_لاما_كونتيكست_وفيرفلو_خطأ` | `langchain_llama_cpp.exceptions.LlamaContextOverflowError` | دالة |
| `لانجتشين_لاما_كب_يكسيبتيونس_لاما_كونيكتيون_خطأ` | `langchain_llama_cpp.exceptions.LlamaConnectionError` | دالة |
| `لانجتشين_لاما_كب_يكسيبتيونس_لاما_معدل_حد_خطأ` | `langchain_llama_cpp.exceptions.LlamaRateLimitError` | دالة |
| `لانجتشين_لاما_كب_يكسيبتيونس_لاما_مهلة_خطأ` | `langchain_llama_cpp.exceptions.LlamaTimeoutError` | دالة |
| `لانجتشين_لاما_كب_يكسيبتيونس_لاما_موديل_نوت_فاوند_خطأ` | `langchain_llama_cpp.exceptions.LlamaModelNotFoundError` | دالة |
| `لانجتشين_لاما_كب_يكسيبتيونس_لاما_ينفاليد_ريكويست_خطأ` | `langchain_llama_cpp.exceptions.LlamaInvalidRequestError` | دالة |
| `لانجتشين_لاما_كب_تشات_موديلس_CHAT_كومبليتيونس` | `langchain_llama_cpp.chat_models.CHAT_COMPLETIONS` | ثابت |
| `لانجتشين_لاما_كب_تشات_موديلس_JSON_فورمات_ينستروكتيونس` | `langchain_llama_cpp.chat_models.JSON_FORMAT_INSTRUCTIONS` | ثابت |
| `لانجتشين_لاما_كب_تشات_موديلس_MAX_RETRY_AFTER` | `langchain_llama_cpp.chat_models.MAX_RETRY_AFTER` | ثابت |
| `لانجتشين_لاما_كب_تشات_موديلس_MAX_RETRY_DELAY` | `langchain_llama_cpp.chat_models.MAX_RETRY_DELAY` | ثابت |
| `لانجتشين_لاما_كب_تشات_موديلس_MODEL_بروفيدير` | `langchain_llama_cpp.chat_models.MODEL_PROVIDER` | ثابت |
| `لانجتشين_لاما_كب_تشات_موديلس_ينيتيال_RETRY_DELAY` | `langchain_llama_cpp.chat_models.INITIAL_RETRY_DELAY` | ثابت |
| `لانجتشين_لاما_كب_كونتينت_بلوكس_MODEL_بروفيدير` | `langchain_llama_cpp.content_blocks.MODEL_PROVIDER` | ثابت |
