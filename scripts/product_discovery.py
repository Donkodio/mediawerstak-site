"""Public, read-only discovery showcase used on the product landing page."""

from textwrap import dedent


def discovery_section() -> str:
    """Return the self-contained markup for the interactive discovery section."""
    return dedent(
        """
        <section class="ds-section" id="discovery" aria-labelledby="ds-title">
          <div class="ds-shell">
            <header class="ds-heading">
              <div class="ds-heading-copy">
                <p class="ds-eyebrow">ХАНТЕР · РАЗВЕДКА КОНТЕНТА</p>
                <h2 id="ds-title">Сначала найдите то, что цепляет.</h2>
                <p class="ds-lead">Находите трендовые ролики, исследуйте растущие ниши и рекламные креативы. Разберите подачу и создайте свой сценарий в WERSTAK.</p>
              </div>
              <div class="ds-principle" aria-label="Принцип работы">
                <span>Сигнал</span><i aria-hidden="true"></i><span>Разбор</span><i aria-hidden="true"></i><span>Свой ролик</span>
              </div>
            </header>

            <div class="ds-workbench" data-ds-root>
              <div class="ds-workbench-top">
                <div class="ds-tabs" role="tablist" aria-label="Режим разведки">
                  <button class="ds-tab is-active" id="ds-tab-videos" type="button" role="tab" aria-selected="true" aria-controls="ds-results" data-ds-tab="videos">
                    <svg aria-hidden="true" viewBox="0 0 24 24"><path d="M8 5.5v13l10-6.5z"/></svg>Трендовые видео
                  </button>
                  <button class="ds-tab" id="ds-tab-niches" type="button" role="tab" aria-selected="false" aria-controls="ds-results" tabindex="-1" data-ds-tab="niches">
                    <svg aria-hidden="true" viewBox="0 0 24 24"><path d="M4 17.5 9 12l3.4 3.4L20 7.5M15 7.5h5v5"/></svg>Ниши
                  </button>
                  <button class="ds-tab" id="ds-tab-goods" type="button" role="tab" aria-selected="false" aria-controls="ds-results" tabindex="-1" data-ds-tab="goods">
                    <svg aria-hidden="true" viewBox="0 0 24 24"><path d="m5 8 7-4 7 4v8l-7 4-7-4zM5 8l7 4 7-4m-7 4v8"/></svg>Товарка
                  </button>
                </div>
                <div class="ds-demo-note"><span aria-hidden="true"></span>Демонстрация · условные показатели</div>
              </div>

              <form class="ds-filters" data-ds-filters>
                <label class="ds-search">
                  <span class="ds-sr-only">Поиск по примерам</span>
                  <svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/></svg>
                  <input type="search" name="query" placeholder="Тема, ниша или механика…" autocomplete="off">
                </label>
                <label class="ds-field"><span>Платформа</span><select name="platform" data-ds-platform><option value="all">Все платформы</option><option value="tiktok">TikTok</option><option value="instagram">Instagram</option><option value="youtube">YouTube</option></select></label>
                <label class="ds-field"><span>Ниша</span><select name="niche" data-ds-niche><option value="all">Все ниши</option></select></label>
                <label class="ds-field"><span>Период</span><select name="period"><option value="all">Всё время</option><option value="7">7 дней</option><option value="30" selected>30 дней</option><option value="90">90 дней</option></select></label>
                <label class="ds-field"><span>Сначала</span><select name="sort"><option value="xfactor">X-сигнал</option><option value="velocity">Скорость</option><option value="views">Просмотры</option><option value="fresh">Свежие</option></select></label>
                <button class="ds-reset" type="reset" data-ds-reset aria-label="Сбросить фильтры">Сбросить</button>
              </form>

              <div class="ds-status" aria-live="polite">
                <p><strong data-ds-count>0</strong> <span data-ds-count-label>примеров найдено</span></p>
                <p class="ds-signal-help" data-ds-help>Выше X-сигнал — заметнее отклонение от обычного результата автора в рамках этой демонстрации.</p>
              </div>

              <div class="ds-grid" id="ds-results" role="tabpanel" aria-labelledby="ds-tab-videos" data-ds-results></div>
              <noscript><p class="ds-lead">Включите JavaScript, чтобы посмотреть примеры и попробовать фильтры.</p></noscript>
              <div class="ds-empty" data-ds-empty hidden>
                <svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/></svg>
                <h3>По этим фильтрам примеров нет</h3>
                <p>Сбросьте условия или попробуйте более широкую тему.</p>
                <button type="button" data-ds-empty-reset>Показать всё</button>
              </div>
            </div>

            <div class="ds-workflow" aria-label="Как разведка переходит в производство">
              <div class="ds-workflow-copy">
                <p class="ds-kicker">ОТ СИГНАЛА ДО ГОТОВОГО ФАЙЛА</p>
                <h3>Разведка запускает полный цикл производства.</h3>
                <p>Выберите механику, разберите хук и сцены, адаптируйте под свой голос — сборка продолжится в WERSTAK.</p>
                <a href="features.html">Смотреть все возможности</a>
              </div>
              <ol class="ds-pipeline">
                <li><b>01</b><span><strong>Найти сигнал</strong><small>Видео · ниша · товар</small></span></li>
                <li><b>02</b><span><strong>Разобрать механику</strong><small>Хук · сцены · темп</small></span></li>
                <li><b>03</b><span><strong>Собрать своё</strong><small>Сценарий · голос · визуал</small></span></li>
                <li><b>04</b><span><strong>Отдать в WERSTAK</strong><small>Монтаж · форматы · экспорт</small></span></li>
              </ol>
            </div>

            <ul class="ds-capabilities" aria-label="Возможности разведки и производства">
              <li><span>01</span>Хантер трендов</li><li><span>02</span>Разбор ролика</li><li><span>03</span>Карта ниш</li><li><span>04</span>Товарные углы</li>
              <li><span>05</span>UGC-сценарии</li><li><span>06</span>Стоковые кадры</li><li><span>07</span>Сцены и монтаж</li><li><span>08</span>Озвучка</li>
            </ul>
          </div>
        </section>
        """
    ).strip()


__all__ = ["discovery_section"]
