# Coinpaper Live для Plasma 6 · 0.1.0

[English](README.md) · [Версия ядра](package/contents/core/origin.json) · [Источники](package/contents/core/ORIGIN.md)

Живые обои с котировками BTC, ETH и SOL в долларах. На каждом мониторе можно выбрать Aurora, Landscape, Zen, Terminal или Blueprint и диапазон 1H, 24H, 7D или 30D.

![Aurora](docs/Aurora.png)

[Скачать ZIP обоев](https://github.com/Dusec82/kde-coinpaper/releases/download/v0.1.0/org.dusec.coinpaper-0.1.0.zip)

<details>
<summary>Другие сцены с тестовыми котировками</summary>

| Landscape | Zen |
| --- | --- |
| ![Landscape](docs/Landscape-small.png) | ![Zen](docs/Zen-small.png) |
| Terminal | Blueprint |
| ![Terminal](docs/Terminal-small.png) | ![Blueprint](docs/Blueprint-small.png) |

</details>

## Установка

Нужны модуль Plasma 5 Support для Plasma 6 с движком **executable** (пакет plasma5support в Arch), Python 3 с SQLite и TLS, GNU timeout, инструменты KPackage и поддержка шейдеров Qt Quick. Для совпадения с эталоном используйте шрифты Adwaita Sans и JetBrainsMono Nerd Font. Ядро уже включено.

Скачайте архив обоев из раздела Assets выпуска. Оставьте ZIP целым. Откройте терминал в папке с архивом и выполните команду без sudo.

```sh
kpackagetool6 -t Plasma/Wallpaper -i ./org.dusec.coinpaper-0.1.0.zip
```

В параметрах системы откройте «Обои», выберите экран и тип «Coinpaper Live». Можно применить настройки ко всем экранам. В сцене Landscape используется первое совпадение в локальном справочнике городов. Подходят «Москва» и «Moscow». Пустое поле соответствует Москве. Отключение анимации сохраняет обновление цен.

Если виджет рабочего стола закрывает время последней котировки, включите «Время котировки по центру» для нужного экрана. Предупреждение об устаревших данных тоже переместится. По умолчанию обе надписи остаются справа.

## Обновление и удаление

Для обновления установленной версии выполните

```sh
kpackagetool6 -t Plasma/Wallpaper -u ./org.dusec.coinpaper-0.1.0.zip
```

Выйдите из сеанса Plasma и войдите снова, чтобы загрузить новую версию. Если вы уже распаковали ZIP, откройте каталог с `metadata.json` и `contents/` и укажите `.` вместо имени архива. При ошибке с пустым именем плагина проверьте путь к файлу. Список установленных обоев покажет `kpackagetool6 -t Plasma/Wallpaper -l`.

Перед удалением переключите все экраны на другие обои.

```sh
kpackagetool6 -t Plasma/Wallpaper -r org.dusec.coinpaper
```

## Данные и ограничения

Пока обои загружены, Plasma запускает короткие задания Python. Каждая активная пара обновляется раз в минуту. Запрос инструмента и диапазона отправляется Coinbase, при сбое — Kraken или Bitstamp. Ключи доступа не нужны. Поиск города локальный. Снимки в `$XDG_CACHE_HOME/kde-coinpaper` (обычно `~/.cache/kde-coinpaper`) сохраняются после удаления пакета. Через 15 минут появляется отметка об устаревании. При сбое следующая попытка выполняется в очередном цикле. На MX Linux с Plasma 6.3.6 Wayland в версии alpha.3 проверены масштабы 125%, 150% и 200%, разные сцены на двух мониторах и выход из сна. Для 0.1.0 установка и перенос настроек проверены в изолированных сеансах Plasma 6.8.3 Wayland. После повторных подключений 4K память процесса Plasma может оставаться повышенной. В лабораторной проверке значительную часть составляли свободные страницы, удерживаемые распределителем памяти.

## Разработка

```sh
python3 build.py
python3 -B -m unittest discover -s tests -v
```

Сборка проверяет [core.lock](core.lock) и сохраняет ZIP в dist.
Команда `python3 -B delivery.py ../coinpaper-core` сравнивает файлы с исходным тегом.
Для обновления или отката в чистой рабочей копии добавьте к этой команде
`--update ТЕГ ПОЛНЫЙ_ХЕШ`, затем повторите сборку и тесты. Нужны оба тега.
Версия пакета KDE меняется отдельно. См. [автоматизацию](DELIVERY.md) и
[лицензии](package/contents/core/ORIGIN.md).
