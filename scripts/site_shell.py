"""Shared public navigation; retain legacy destinations under clear groups."""
import re

SKIP = '<a class="mw-skip-link" href="#main-content">К содержанию</a>'
BAR = '''<header class="mw-header"><div class="mw-header__inner">
<a class="mw-brand" href="index.html" aria-label="MediaWerstak — на главную"><img src="assets/logo_small.png" width="40" height="40" alt=""><span>Media<span class="mw-brand__accent">Werstak</span></span></a>
<button class="mw-menu-toggle" type="button" aria-expanded="false" aria-controls="mw-primary-nav">Меню</button>
<nav class="mw-nav" id="mw-primary-nav" aria-label="Основная навигация"><div class="mw-nav__links">
<details class="mw-nav-group"><summary>Продукт</summary><div class="mw-nav-dropdown"><a href="index.html#product">Обзор продукта</a><a href="index.html#discovery">Хантер трендов</a><a href="cabinet.html">Рабочее пространство</a><a href="https://app.mediawerstak.com/signup/">Попробовать демо</a><a href="features.html">Все возможности</a><a href="integrations.html">MCP и интеграции</a><a href="compute.html">Модели и мощности</a></div></details>
<a href="index.html#solutions">Решения</a><a href="examples.html">Примеры</a>
<details class="mw-nav-group"><summary>Ресурсы</summary><div class="mw-nav-dropdown"><a href="knowledge.html">База знаний</a><a href="download.html">Установка</a><a href="help.html">Инструкция</a><a href="about.html">О проекте</a><a href="support.html">Поддержка</a></div></details>
</div><div class="mw-nav__actions"><a href="support.html">Помощь</a><a class="mw-nav__login" href="https://app.mediawerstak.com/workspace/">Кабинет</a></div></nav></div></header>'''
HEADER = SKIP + BAR
FOOTER = '''<footer class="mw-footer"><div class="mw-footer__inner"><div class="mw-footer__grid">
<div><a class="mw-footer__brand" href="index.html"><img src="assets/logo_small.png" width="38" height="38" alt="">Media<span>Werstak</span></a><p>От замысла до готового выпуска. Ваши материалы, инструменты и рабочий процесс.</p><a href="https://t.me/mediawerstak">Канал проекта</a></div>
<div><h3>Продукт</h3><a href="cabinet.html">Рабочее пространство</a><a href="https://app.mediawerstak.com/signup/">Попробовать демо</a><a href="features.html">Все возможности</a><a href="integrations.html">MCP и интеграции</a><a href="compute.html">Модели и мощности</a><a href="examples.html">Примеры</a><a href="index.html#plans">Варианты работы</a></div>
<div><h3>Знания и инструменты</h3><a href="knowledge.html">База знаний</a><a href="help.html">Инструкция</a><a href="download.html">Установка</a><a href="catalog.html">Каталог направлений</a><a href="channels.html">Каналы и публикации</a><a href="agent.html">Как устроен агент</a></div>
<div><h3>Проект и помощь</h3><a href="about.html">О проекте</a><a href="support.html">Служба поддержки</a><a href="contact.html">Контакты и запуск</a><a href="delivery.html">Доступ и оплата</a><a href="solution.html">Что входит в решение</a><a href="https://link.mediawerstak.com/">Наши площадки</a></div>
</div><div class="mw-footer__bottom"><span>© 2026 MediaWerstak · Not your feed</span><span><a href="legal.html">Условия</a> · <a href="legal.html#privacy">Конфиденциальность</a></span></div></div></footer>'''

def update_shared_shell(root):
    for path in root.glob('*.html'):
        if path.name.startswith('.'):
            continue
        text = path.read_text()
        text = re.sub(r'<header\b[^>]*class="mw-header"[^>]*>.*?</header>', lambda _: BAR, text, count=1, flags=re.S)
        text = re.sub(r'<footer\b[^>]*>.*?</footer>', lambda _: FOOTER, text, count=1, flags=re.S)
        if 'class="mw-skip-link"' not in text:
            text = re.sub(r'(<body\b[^>]*>)', lambda m: m.group(1)+SKIP, text, count=1)
        text = re.sub(r'(assets/site-shell\.(?:css|js))\?v=[A-Za-z0-9-]+', lambda m: m.group(1)+'?v=20261128-info', text)
        path.write_text(text)
