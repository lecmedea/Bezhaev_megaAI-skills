# Авторы, лицензии и благодарности

Составитель и автор общей оболочки: **Сергей Бежаев**. Оригинальные навыки принадлежат их авторам. Этот проект не является официальным продуктом или совместным релизом перечисленных авторов, AI-платформ, Blender или Tesla.

Я постарался выбрать самые лучшие, на мой взгляд, библиотеки для работы с Blender и 3D в вебе и объединить их в одну удобную систему. Это мой авторский выбор, а не независимый рейтинг. Спасибо авторам за их труд, открытые материалы и практические примеры.

| Библиотека | Автор / команда | Что включено | Условия |
|---|---|---|---|
| [blender-to-web](https://github.com/cth9191/blender-to-web) | [cth9191](https://github.com/cth9191) | Указатель на оригинальный навык и зафиксированный revision | Автор явно сохраняет права на собственный код и ассеты. Текст и демо не перепубликуются |
| [blender-web-3d-skill](https://github.com/czlonkowski/blender-web-3d-skill) | [Romuald Członkowski / AiAdvisors](https://github.com/czlonkowski) | Навык, ссылки, скрипты и шаблон веб-просмотра | MIT, оригинальный LICENSE сохранён |
| [blender-web-pipeline](https://github.com/freshtechbro/claudedesignskills/blob/main/.claude/skills/blender-web-pipeline/SKILL.md) | [freshtechbro / Claude Skills Project](https://github.com/freshtechbro) | Только указанный Blender Web Pipeline со своими ресурсами; прочие навыки большого репозитория не заявлены как часть этой подборки | MIT, оригинальный LICENSE сохранён |
| [gpt_3d_skill](https://github.com/grapeot/gpt_3d_skill) | [grapeot](https://github.com/grapeot) | Указатели на router и семь специализированных Markdown-навыков | Лицензия на повторное распространение не найдена; оригинальные тексты и шаблоны не копируются |
| [blender-skills](https://github.com/el4cteo/blender-skills) | [EL4CTEO](https://github.com/EL4CTEO) | Все 28 навыков с ресурсами и общими утилитами | MIT, оригинальный LICENSE сохранён |
| [blender-skills](https://github.com/arjun988/blender-skills) | [arjun988 и blender-skills contributors](https://github.com/arjun988) | Все 94 уникальных навыка; одинаковые копии для Cursor и Claude объединены | MIT, оригинальный LICENSE сохранён |

Точные SHA и пути содержатся в [upstreams.lock.json](upstreams.lock.json). В `library/` у каждого MIT-источника сохранён свой полный LICENSE с исходным copyright. Файлы `SKILL.md` внутри библиотеки переименованы в `GUIDE.md`, ссылки на эти файлы адаптированы: так клиент видит один общий навык и не загружает дубликаты автоматически. Технические руководства сохранены; особенности API и клиентов разбираются общей оболочкой.

Корневая MIT-лицензия распространяется на оригинальный код оболочки и авторские схемы этого проекта. Она не перелицензирует внешние источники. Опциональные checkout в `.upstream/` предназначены для локального чтения; они исключены из Git и не входят в распространяемый архив.

Названия AI-продуктов используются только для описания совместимости. Логотипы платформ, значки одобрения и заявления об аффилированности не используются.

## Анатомия в иллюстративном примере

На рендере `assets/08-blender-example.webp` головы вымышленных рабочих адаптированы из [MakeHuman hm08 base.obj](https://github.com/makehumancommunity/makehuman/blob/master/makehuman/data/3dobjs/base.obj), явно выпущенного под CC0 в сентябре 2020 года. Уведомление называет Data Collection AB, Joel Palmius и Jonas Hauquier. [Текст CC0](https://github.com/makehumancommunity/makehuman/blob/master/LICENSE.ASSETS.md). Базовый меш в эту библиотеку не включён.
