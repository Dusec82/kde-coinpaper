# Coinpaper Live для Plasma 6 · 0.1.0-alpha.2

[English](README.md) · [Версия ядра](package/contents/core/origin.json) · [Источники](package/contents/core/ORIGIN.md)

Живые обои с котировками BTC, ETH и SOL в долларах. На каждом мониторе можно выбрать Aurora, Landscape, Zen, Terminal или Blueprint и диапазон 1H, 24H, 7D или 30D.

## Установка для проверки

Версия проверена в виртуальном сеансе KWin Wayland на Linux с Plasma 6.8.3, Qt 6.12.1 и Python 3.14. Нужны модуль Plasma 5 Support для Plasma 6 с движком **executable** (пакет plasma5support в Arch), Python 3 с SQLite и TLS, GNU timeout, инструменты KPackage и поддержка шейдеров Qt Quick. Для совпадения с эталоном используйте шрифты Adwaita Sans и JetBrainsMono Nerd Font. Ядро уже включено.

В каталоге с ZIP выполните от обычного пользователя команду установки.

```sh
kpackagetool6 -t Plasma/Wallpaper -i ./org.dusec.coinpaper-0.1.0-alpha.2.zip
```

В параметрах системы откройте «Обои», выберите экран и тип «Coinpaper Live». Можно применить настройки ко всем экранам. Поиск города берёт первое совпадение в локальном справочнике. Подходят «Москва» и «Moscow». Пустое поле соответствует Москве. Отключение анимации сохраняет обновление цен.

Для обновления замените `-i` на `-u` и укажите новый ZIP. Перед удалением переключите все экраны на другие обои.

```sh
kpackagetool6 -t Plasma/Wallpaper -r org.dusec.coinpaper
```

## Данные и ограничения

Пока обои загружены, Plasma запускает короткие задания Python. Каждая активная пара обновляется раз в минуту. Запрос инструмента и диапазона отправляется Coinbase, при сбое — Kraken или Bitstamp. Ключи доступа не нужны. Поиск города локальный. Снимки в `$XDG_CACHE_HOME/kde-coinpaper` (обычно `~/.cache/kde-coinpaper`) сохраняются после удаления пакета. Через 15 минут появляется отметка об устаревании. При сбое следующая попытка выполняется в очередном цикле. Сон, физическое подключение мониторов и нагрузку на рабочем компьютере ещё предстоит проверить.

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
