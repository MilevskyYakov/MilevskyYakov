"""Case cards content. Source: Карьера/«Кейсы — IT-проекты и автоматизация».

Each case: slug, link path on kairos-ai.ru, and per-language (title, tag, desc, result).
"""

SITE = "https://kairos-ai.ru"

CLIENT = [
    ("marketplace", "cases/marketplace-review-automation",
     {"en": ("Marketplace support", "SALES", "Reviews and questions from 3 marketplaces in one flow: classification and an SKU knowledge base.", "routine replies auto, hard → human"),
      "ru": ("Маркетплейсы", "ПРОДАЖИ", "Отзывы и вопросы с трёх маркетплейсов в одном потоке: классификация и база знаний по SKU.", "типовое - AI, сложное - человеку")}),
    ("avito", "cases/ai-sales-manager-avito",
     {"en": ("AI sales · Avito", "SALES", "Qualifies buyers: task, timeline, budget and order details, then hands over with a summary.", "sales start with full context"),
      "ru": ("AI-продажник · Avito", "ПРОДАЖИ", "Квалифицирует покупателя: задача, сроки, бюджет, параметры. Передаёт продавцу с резюме.", "продавец сразу в контексте")}),
    ("calls", "cases/call-analytics",
     {"en": ("Call analytics", "SALES", "Transcribes sales calls and extracts needs, objections, price and outcome.", "coaching reports for managers"),
      "ru": ("Аналитика звонков", "ПРОДАЖИ", "Расшифровка звонков: потребности, возражения, цена и итог разговора.", "разборы для руководителя")}),
    ("rag", "cases/rag-telegram-agent",
     {"en": ("RAG agent · Telegram", "SUPPORT", "Company docs indexed for semantic search; the bot clarifies and answers from sources.", "edge cases go to a specialist"),
      "ru": ("RAG-агент · Telegram", "ПОДДЕРЖКА", "Документы компании в смысловом индексе; бот уточняет вопрос и отвечает по источникам.", "сложное - специалисту")}),
    ("lawyer", "cases/ai-lawyer",
     {"en": ("AI lawyer", "LEGAL", "First-pass contract review: flags disputed clauses and drafts a redline summary.", "final call stays with the lawyer"),
      "ru": ("AI-юрист", "ЮРИСТЫ", "Первичный разбор договоров: спорные условия и черновик протокола разногласий.", "решение остаётся за юристом")}),
    ("leasing", "cases/leasing-offer-scoring",
     {"en": ("Leasing scoring", "FINTECH", "Questionnaire, scoring and offer matching; a RAG bot explains terms and documents.", "pre-matched offers per request"),
      "ru": ("Подбор лизинга", "ФИНТЕХ", "Опрос, скоринг и подбор предложений; RAG-бот объясняет условия и документы.", "варианты под каждую заявку")}),
    ("books", "cases/children-books",
     {"en": ("Children's books", "PRODUCTION", "Pipeline from text and illustrations to layout and print-ready files.", "editor review before print"),
      "ru": ("Детские книги", "ПРОИЗВОДСТВО", "Процесс от текста и иллюстраций до вёрстки и файлов для типографии.", "редактор проверяет до печати")}),
    ("cleaning", "cases/cleaning",
     {"en": ("Cleaning ops system", "MY LEAD", "Found the client, ran interviews, defined and built with AI: sites, schedules, timesheets.", "delivered to the client"),
      "ru": ("Учёт клининга", "МОЙ ПРОЕКТ", "Привёл клиента, провёл интервью, собрал с AI: объекты, графики, табели, сводки.", "передано заказчику")}),
    ("estore", "",
     {"en": ("Construction e-store", "NDA · PM", "Led 4 specialists in Jira sprints; proposed a 1C ↔ storefront workspace as one source of truth.", "launched and handed over"),
      "ru": ("Магазин стройкомпании", "NDA · PM", "Руководил 4 специалистами, спринты в Jira; предложил связку 1С ↔ сайт с единым источником.", "запущен и передан")}),
]

PRODUCTS = [
    ("vizi", "products/vizi",
     {"en": ("ViZi PRO", "CLIENT", "Ceiling and lighting visualization, pricing and proposal right at the site visit.", "phase accepted & paid · 2026"),
      "ru": ("ViZi PRO", "КЛИЕНТ", "Визуализация потолка и света, расчёт и КП прямо на замере.", "этап принят и оплачен · 2026")}),
    ("pisar", "products/pisar",
     {"en": ("Pisar", "PARTNER", "Professional reports as a managed service: intake, statuses, expert review, delivery.", "pilots accepted by clients"),
      "ru": ("Писарь", "ПАРТНЁР", "Профессиональные отчёты как услуга: приём, статусы, проверка экспертом, выдача.", "пилоты приняты клиентами")}),
    ("memento", "products/memento",
     {"en": ("Memento", "IN DEV", "Private event albums from guests' phones: join by link or QR, no app install.", "own product"),
      "ru": ("Memento", "В РАБОТЕ", "Приватный альбом праздника глазами гостей: вход по ссылке или QR без приложения.", "собственный продукт")}),
    ("finance", "products/finance-inbox",
     {"en": ("Finance Inbox", "IN DEV", "Text, voice, photos and bank files become transactions to review. AI never edits confirmed sums.", "own product"),
      "ru": ("Finance Inbox", "В РАБОТЕ", "Текст, голос, фото и выписки превращаются в операции. AI не меняет подтверждённые суммы.", "собственный продукт")}),
    ("ytdl", "products/youtube-downloader",
     {"en": ("YouTube Downloader", "TOOL", "Video, audio or subtitles via Telegram with format choice; big files via protected link.", "internal team tool"),
      "ru": ("YouTube Downloader", "ИНСТРУМЕНТ", "Видео, аудио или субтитры через Telegram с выбором формата; большое - по ссылке.", "внутренний инструмент")}),
]


def url(path: str) -> str:
    return f"{SITE}/{path}" if path else SITE
