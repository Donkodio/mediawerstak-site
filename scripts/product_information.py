"""Public product guides and discovery links for the static MediaWerstak site."""

from html import escape


def links(items, css_class="ip-links"):
    return f'<ul class="{css_class}">' + ''.join(
        f'<li><a href="{escape(href, quote=True)}">{escape(label)}</a></li>'
        for href, label in items
    ) + '</ul>'


def card(label, title, copy, href, action):
    return f'''<article class="ip-card"><span class="ip-label">{label}</span>
<h3>{title}</h3><p>{copy}</p><a class="ip-link" href="{href}">{action}</a></article>'''


def hero(eyebrow, title, intro, actions, figure):
    buttons = ''.join(
        f'<a class="button{" primary" if i == 0 else ""}" href="{href}">{label}</a>'
        for i, (href, label) in enumerate(actions)
    )
    return f'''<section class="ip-hero"><div><div class="eyebrow">{eyebrow}</div>
<h1>{title}</h1><p class="intro">{intro}</p><div class="actions">{buttons}</div></div>
{figure}</section>'''


def section(anchor, title, body, intro=""):
    description = f'<p class="ip-intro">{intro}</p>' if intro else ""
    return f'''<section class="ip-section" id="{anchor}" aria-labelledby="{anchor}-title">
<h2 id="{anchor}-title">{title}</h2>{description}{body}</section>'''


def closing(title, copy, link_text, href="contact.html"):
    return f'''<section class="closing ip-closing"><div><h2>{title}</h2><p>{copy}</p></div>
<a class="button primary" href="{href}">{link_text}</a></section>'''


def information_teaser():
    """Compact homepage section. Supply a shared layout container at the call site."""
    return '''<section class="ip-teaser" id="integrations" aria-labelledby="ip-teaser-title">
<div><div class="eyebrow">Интеграции и вычисления</div><h2 id="ip-teaser-title">Как подключить свои инструменты</h2></div>
<div class="ip-teaser-grid"><article><span class="ip-label">MCP · в планах</span><h3>Спросить ассистента о выпуске</h3>
<p>Планируем подключение MediaWerstak к вашему ИИ-ассистенту. Начнём с вопросов о материалах проекта и ходе сборки.</p>
<a class="ip-link" href="integrations.html">Сценарии подключения по MCP</a></article>
<article><span class="ip-label">Локально · внешний API · аренда по запросу</span><h3>Выбрать, где обработать материал</h3>
<p>Соберите ролик на своём компьютере, обсудите подключение своего сервиса или запросите мощности MediaWerstak под конкретную модель.</p>
<a class="ip-link" href="compute.html">Сравнить варианты вычислений</a></article></div></section>'''


def integrations():
    overview = '''<figure class="ip-diagram"><figcaption>Как будет работать MCP-подключение</figcaption>
<ol class="ip-track"><li><strong>Ваш ИИ-ассистент</strong><span>Вы задаёте вопрос о выпуске</span></li>
<li><strong>MediaWerstak MCP</strong><span>Проверяет права на выбранный проект</span></li>
<li><strong>Ваш проект</strong><span>Возвращает названия материалов или статус задания</span></li></ol></figure>'''
    opening = hero(
        "Интеграции · в планах", "MediaWerstak в вашем ИИ-ассистенте",
        "Через MCP ассистент сможет обратиться к вашему проекту и узнать, какие материалы подготовлены и как идёт сборка. Публичное подключение MediaWerstak пока не открыто.",
        [("contact.html", "Обсудить MCP-подключение"), ("#examples", "Посмотреть запросы")], overview,
    )
    examples = '''<dl class="ip-exchanges">
<div><dt>«Какие материалы уже есть для выпуска?»</dt><dd>Ассистент запросит список в медиатеке выбранного проекта. По названиям и типам файлов вы поймёте, какие кадры ещё нужны.</dd></div>
<div><dt>«Готов ли ролик, который я отправил на сборку?»</dt><dd>Ассистент проверит указанное задание и передаст его статус. Например, вы узнаете, закончилась ли обработка и пора ли открывать результат в кабинете.</dd></div></dl>'''
    boundaries = '''<div class="ip-pair">
<article><h3>Что увидит ассистент</h3><p>Для первого подключения планируется чтение названий, типов материалов и состояний заданий. Вы выберете рабочее пространство и проект. Ответ на запрос попадёт в диалог вашего ассистента.</p></article>
<article><h3>Что останется в кабинете</h3><p>Исходные файлы, ключи моделей и доступы к соцсетям останутся за пределами такого ответа. Сборка, расход средств и публикация потребуют отдельных действий в кабинете.</p></article></div>'''
    clients = '''<p class="ip-prose">MCP (Model Context Protocol) задаёт общий способ, которым ИИ-приложение вызывает инструменты внешнего сервиса. Примеры приложений с MCP — Claude Desktop и Visual Studio Code. Совместимость с сервером MediaWerstak предстоит проверить при подключении.</p>
<p class="ip-prose">Уже сейчас в рабочем кабинете можно открыть медиатеку и проверить задание студии. Каталог сторонних MCP-сервисов помогает выбрать инструменты для вашего агента. Для обращения к самому MediaWerstak понадобится его собственный сервер.</p>'''
    resources = links([("help.html#guide-library", "Как пользоваться медиатекой"), ("help.html#guide-production", "Как проверить задание студии"), ("https://modelcontextprotocol.io/docs/learn/architecture", "Официальное описание MCP")])
    return ''.join([opening, section("examples", "О чём можно будет спросить", examples, "Два сценария первого подключения в режиме чтения."),
                    section("access", "Какие данные получит клиент", boundaries),
                    section("clients", "Что понадобится для подключения", clients + resources),
                    closing("Обсудить ваш сценарий", "Укажите название приложения с поддержкой MCP и вопрос, который хотите задавать о проекте.", "Написать в MediaWerstak")])


def compute():
    paths = '''<nav class="ip-diagram" aria-label="Перейти к варианту вычислений"><p class="ip-caption">Где выполняется работа</p><ul class="ip-routes">
<li><a href="#local"><span>Свой компьютер</span><small>Локальная сборка</small></a></li>
<li><a href="#external"><span>Ваш внешний сервис</span><small>Зависит от адаптера</small></a></li>
<li><a href="#managed"><span>Мощности MediaWerstak</span><small>Конфигурация по запросу</small></a></li></ul></nav>'''
    opening = hero("Модели и вычисления", "Где будет работать ваша модель",
                   "Для монтажа из готовых кадров может хватить компьютера с FFmpeg. Для генерации изображения или видео понадобится подходящий движок. Выбор начинается с одного образца результата.",
                   [("#compare", "Сравнить варианты"), ("download.html#models", "Посмотреть модели")], paths)
    modes = '''<div class="ip-mode-list">
<article id="local"><div><span class="ip-label">Доступно в локальной сборке</span><h3>На своём компьютере</h3></div>
<div><p>Из своих фото и видео можно собрать файл локальными инструментами. Для озвучки через Piper понадобятся движок и установленный голос. Исходники, результаты и файлы локальных моделей занимают место на диске компьютера.</p>
<a class="ip-link" href="download.html">Проверить систему и установить студию</a></div></article>
<article id="external"><div><span class="ip-label">Для поддерживаемого адаптера</span><h3>Через ваш API или сервер</h3></div>
<div><p>Например, для озвучки внешний сервис получает текст, а для обработки кадра — изображение. До подключения согласуйте формат запроса, хранение исходников у провайдера и лимит расходов по вашему аккаунту. Для каждого сервиса нужна проверка адаптера.</p>
<a class="ip-link" href="help.html#guide-connections">Посмотреть настройки подключений</a></div></article>
<article id="managed"><div><span class="ip-label">Подбор по запросу</span><h3>На арендованных мощностях MediaWerstak</h3></div>
<div><p>Если модель не помещается в память вашей машины, запросите конфигурацию для удалённой обработки. Укажите модель, размер исходника, число результатов и срок. До запуска потребуется согласовать доступность, бюджет и срок хранения файлов.</p>
<a class="ip-link" href="contact.html">Запросить конфигурацию</a></div></article></div>'''
    checks = '''<div class="ip-cards">''' + ''.join([
        card("Изображение", "Проверьте детали", "Возьмите типичный для проекта кадр. Сравните разрешение, мелкие детали и потребление видеопамяти на нужных настройках.", "download.html#models", "Модели для изображений"),
        card("Голос", "Послушайте одну реплику", "Вставьте название бренда, число и паузу. Прослушайте ударения и темп. Для локального Piper движок и файлы голоса должны быть доступны на одной машине.", "help.html#guide-production", "Озвучка в студии"),
        card("Видео", "Соберите короткий фрагмент", "Для монтажа проверьте склейку, звук и формат экспорта. Для генерации отдельно уточните поддерживаемые длительность, разрешение и память.", "help.html#guide-library", "Материалы и готовые файлы"),
    ]) + '</div>'
    voices = '''<div class="ip-voices"><div><h3>Послушать локальные голоса Piper</h3>
<p>Два готовых образца из студии MediaWerstak. В вашей сборке список голосов зависит от установленных моделей.</p></div>
<div class="ip-voice-list"><div><span>Ирина · 8,5 с</span><audio id="voice-irina" controls preload="none" aria-label="Образец голоса Ирина"><source src="https://app.mediawerstak.com/samples/piper-irina.wav" type="audio/wav"></audio></div>
<div><span>Дмитрий · 6 с</span><audio id="voice-dmitri" controls preload="none" aria-label="Образец голоса Дмитрий"><source src="https://app.mediawerstak.com/samples/piper-dmitri.wav" type="audio/wav"></audio></div></div></div>'''
    return ''.join([opening, section("compare", "Три способа выполнить задачу", modes),
                    section("sample", "Как оценить модель до большого выпуска", checks + voices,
                            "Сохраните исходник и параметры теста. Отдельно посчитайте место для весов модели, рабочих копий и экспорта."),
                    closing("Подобрать мощности под выпуск", "Пришлите описание задачи, операционную систему, объём памяти и желаемый формат. Если нужен внешний сервер, укажите ограничения на передачу материалов.", "Обсудить конфигурацию")])


def knowledge():
    roadmap = '''<nav class="ip-diagram" aria-label="Содержание базы знаний"><p class="ip-caption">С чего начать</p><ul class="ip-routes">
<li><a href="#guides"><span>Подготовить первый выпуск</span><small>Практические руководства</small></a></li>
<li><a href="#directory"><span>Найти нужный раздел</span><small>Продукт, кабинет и условия</small></a></li>
<li><a href="#topics"><span>Посмотреть тематики</span><small>Каталог редакционных направлений</small></a></li></ul></nav>'''
    opening = hero("Ресурсы MediaWerstak", "База знаний", "Как подготовить выпуск, подобрать модель и подключить инструменты. Здесь собраны руководство по кабинету, примеры проектов и условия доступа.",
                   [("help.html", "Открыть инструкцию"), ("#directory", "Все разделы")], roadmap)
    guides = '''<div class="ip-cards">''' + ''.join([
        card("Рабочий процесс", "От идеи до черновика", "Начните с темы, аудитории и источника. Сохраните мастер-выпуск, добавьте свои материалы, соберите файл и проверьте версию для выбранной площадки.", "help.html#guide-start", "Подготовить первый выпуск"),
        card("Модели", "Выбор движка для задачи", "Один короткий тест покажет, подходит ли голос или обработка кадра. Проверьте движок, память и объём файлов, затем сравните локальную и удалённую обработку.", "compute.html#sample", "Разобрать выбор модели"),
        card("Интеграции", "Как MCP связывает сервисы", "Ассистент может запросить у другого сервиса данные по выданному разрешению. Разберите, как этот подход планируется применить к медиатеке и статусу задания MediaWerstak.", "integrations.html", "Разобрать MCP-подключение"),
    ]) + '</div>'
    groups = [
        ("Продукт и решения", [("index.html#product", "Обзор студии"), ("features.html", "Возможности и их готовность"), ("agent.html", "Устройство агента"), ("solution.html", "Состав решения"), ("index.html#solutions", "Сценарии для команд"), ("index.html#discovery", "Хантер и поиск трендов")]),
        ("Помощь и поддержка", [("support.html", "Ответы и обращение к оператору"), ("help.html", "Инструкция пользователя")]),
        ("Установка и работа", [("download.html", "Установка и модели"), ("compute.html", "Вычисления и аренда"), ("integrations.html", "Подключение по MCP"), ("help.html", "Инструкция по кабинету"), ("panel.html", "Войти в рабочий кабинет"), ("create.html", "Создание публикации")]),
        ("Примеры", [("examples.html", "Презентация и примеры"), ("cabinet.html", "Публичный пример кабинета"), ("catalog.html", "Каталог направлений"), ("channels.html", "Каналы и публикации проекта"), ("news.html", "Редакция «Хорошие новости»"), ("vitrina.html", "Товарная витрина")]),
        ("О проекте и доступе", [("about.html", "О MediaWerstak"), ("delivery.html", "Доступ и оплата"), ("legal.html", "Условия, возврат и конфиденциальность"), ("contact.html", "Контакты и запуск")]),
    ]
    directory = '<div class="ip-directory">' + ''.join(f'<article><h3>{title}</h3>{links(items)}</article>' for title, items in groups) + '</div>'
    topics = [("news.html", "Хорошие новости"), ("science.html", "Наука и природа"), ("glam.html", "Эстетика"), ("world.html", "Мир"), ("life.html", "Жизненное"), ("facts.html", "Факты"), ("business.html", "Бизнес"), ("health.html", "Здоровье"), ("bio.html", "Биохакинг"), ("soul.html", "Душевные цитаты"), ("vitrina.html", "Витрина")]
    return ''.join([opening, section("guides", "Три практических руководства", guides),
                    section("directory", "Справочник по MediaWerstak", directory),
                    section("topics", "Редакционные направления", links(topics, "ip-topics"), "У каждой тематики свой голос, визуальный стиль и набор площадок. Страница направления показывает, какие профили уже подключены.")])


def about():
    brand = '''<figure class="ip-brand-figure"><img src="assets/logo_small.png" width="110" height="110" alt="Монограмма MW">
<figcaption><strong>MediaWerstak</strong><span>Not your feed · Не ваша лента</span></figcaption></figure>'''
    opening = hero("О проекте", "Зачем мы делаем MediaWerstak", "Чтобы следующий выпуск начинался с уже собранных материалов, настроенного голоса и понятного плана. MediaWerstak объединяет работу над роликами, каруселями и постами в одной студии.",
                   [("examples.html", "Посмотреть работы"), ("#contacts", "Связаться с проектом")], brand)
    directions = '''<div class="ip-featured">
<a class="ip-story" href="news.html"><img src="assets/preview/02_news_wildlife_bridge.jpg" width="360" height="200" loading="lazy" alt="">
<div><span class="ip-label">Редакционная линия</span><h3>Хорошие новости</h3><p>У каждого события есть первоисточник. На странице редакции собраны её профили и примеры материалов.</p></div></a>
<a class="ip-story" href="vitrina.html"><img src="assets/product/product-design.webp" width="360" height="200" loading="lazy" alt="">
<div><span class="ip-label">Товарная линия</span><h3>Витрина</h3><p>Формат для предметных подборок. В публикации важны сам товар, цена на момент отбора и ссылка на предложение.</p></div></a></div>'''
    principles = '''<dl class="ip-exchanges"><div><dt>Свои материалы</dt><dd>Снимаем или создаём иллюстрации сами и используем материалы, на которые есть разрешение. Монограмма MW отмечает выпуски и каналы, а образ верстака используется в оформлении.</dd></div>
<div><dt>Проверяемый источник</dt><dd>Оставляем ссылку на первоисточник под фактическим утверждением. Заголовок должен точно передавать то, что человек увидит в выпуске.</dd></div>
<div><dt>Регулярный выпуск</dt><dd>Первоначальный редакционный план охватывал десять тематик, семь площадок и ориентир в три публикации в день на ветку. Для плана выбрали Telegram, TikTok, Instagram, YouTube, X, Pinterest и Facebook. Датированные примеры опубликованы в открытом кабинете.</dd></div></dl>'''
    contacts = '''<div class="ip-pair"><article><h3>Обсудить проект</h3><p>По вопросам запуска, сотрудничества и условий доступа напишите по контактному адресу MediaWerstak в Telegram.</p>
<a class="ip-link" href="https://t.me/Brayan_jok">Написать @Brayan_jok</a></article>
<article><h3>Следить за выпусками</h3><p>Обновления MediaWerstak выходят в канале проекта. Адреса профилей собраны на общей странице площадок.</p>''' + links([("https://t.me/mediawerstak", "Канал @mediawerstak"), ("https://link.mediawerstak.com/", "Все площадки проекта")]) + '</article></div>'
    return ''.join([opening, section("editorial", "Как выглядят проекты на верстаке", directions + links([("catalog.html", "Все редакционные направления"), ("cabinet.html", "Посмотреть примеры публикаций")]), "Публичные редакционные линии показывают два разных подхода к источникам и оформлению."),
                    section("principles", "Редакционные принципы", principles + links([("features.html", "Возможности кабинета"), ("help.html#guide-publishing", "Площадки и подготовка публикаций")])),
                    section("contacts", "Кто отвечает за связь", contacts + links([("contact.html", "Контакты"), ("delivery.html", "Доступ и оплата"), ("legal.html", "Условия и конфиденциальность")]))])


def breadcrumbs(filename):
    names = {
        "integrations.html": "Интеграция по MCP",
        "compute.html": "Модели и вычисления",
        "knowledge.html": "База знаний",
        "about.html": "О проекте",
    }
    trail = [("index.html", "Главная")]
    if filename != "knowledge.html":
        trail.append(("knowledge.html", names["knowledge.html"]))
    trail.append((filename, names[filename]))
    items = []
    for position, (href, label) in enumerate(trail, start=1):
        if position == len(trail):
            entry = f'<span itemprop="name" aria-current="page">{label}</span>'
        else:
            entry = f'<a href="{href}" itemprop="item"><span itemprop="name">{label}</span></a>'
        items.append(f'<li itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">{entry}<meta itemprop="position" content="{position}"></li>')
    return '<nav class="ip-breadcrumbs" aria-label="Путь к странице"><ol itemscope itemtype="https://schema.org/BreadcrumbList">' + ''.join(items) + '</ol></nav>'


def write_information_pages(page, root):
    pages = [
        ("integrations.html", "Интеграция MediaWerstak по MCP", "Как планируется подключать MediaWerstak к ИИ-ассистенту через MCP, какие данные сможет читать клиент и как обсудить подключение.", integrations),
        ("compute.html", "Локальные модели, внешний API и аренда мощностей — MediaWerstak", "Где обрабатывать материалы в MediaWerstak. Сравните свой компьютер, внешний API и подбор мощностей в аренду, проверьте модели, память и хранение файлов.", compute),
        ("knowledge.html", "База знаний MediaWerstak — руководства по студии контента", "Руководства по созданию выпуска, выбору моделей и интеграциям. Установка, возможности агента, тематические каналы, примеры, доступ и контакты.", knowledge),
        ("about.html", "О проекте MediaWerstak — студия и редакционные направления", "Для чего создан MediaWerstak, как устроены редакционные направления, какие принципы действуют в проекте и куда обращаться по вопросам сотрудничества.", about),
    ]
    for filename, title, description, render in pages:
        body = '<div class="container ip-container">' + breadcrumbs(filename) + render() + '</div>'
        (root / filename).write_text(page(title, description, filename, body, "information-page"), encoding="utf-8")
