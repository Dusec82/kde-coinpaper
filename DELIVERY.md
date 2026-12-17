# Core delivery / Поставка ядра

The ZIP is built offline. The separate Git comparison requires an upstream
repository with all tags. The first alpha uses the original 25-file list.
Later tags must match the reviewed list in delivery.py and runtime.txt.
If upstream changes this list, review and adapt the importer first.

For GitHub use public Dusec82/coinpaper-core and Dusec82/kde-coinpaper.
Make sure the workflow files exist on the default branches before enabling
dispatch. During initial testing develop holds both workflows. The core sends
`coinpaper-core-release` with `tag` and `commit`. Configure its KDE_DISPATCH_TOKEN
only for the target repo. Enable PR creation by Actions in the KDE repo.
Manual runs of the KDE workflow take the same two fields.

The read-only job verifies the existing pin, prepares a candidate on develop,
builds the ZIP and runs the KDE tests. The write job recreates the import from
the same base and opens a PR. It refuses to overwrite a different branch,
move backwards or publish a release. If develop moves, rerun against the
new base. Review the diff, test Plasma and bump the KDE version in metadata
and both README files before a separate release. Use the same local update
command for an intentional rollback and review it in a separate PR.

## Русский

ZIP собирается без сети. Сверка с Git требует репозитория ядра со всеми тегами.
Для первой альфы сохранён список из 25 файлов. Для новых тегов сверяются
перечни в delivery.py и runtime.txt. Изменения состава требуют проверки
и отдельной адаптации импорта.

Сценарии рассчитаны на публичные Dusec82/coinpaper-core и Dusec82/kde-coinpaper.
До включения событий проверьте наличие файлов Actions на ветках по умолчанию.
На этапе тестирования они находятся в develop. Ядро отправляет событие
`coinpaper-core-release` с полями `tag` и `commit`. Ограничьте KDE_DISPATCH_TOKEN
целевым репозиторием. В KDE разрешите Actions создавать запросы на слияние.
При ручном запуске сценария KDE укажите те же два поля.

Задание с правами чтения сверяет текущую копию, готовит обновление от develop,
собирает ZIP и запускает тесты. Задание с правом записи повторяет импорт от
того же коммита и открывает PR. При расхождении существующей ветки или
попытке автоматического отката оно останавливается. Если develop изменился,
повторите запуск. Проверьте изменения и работу Plasma. Для отдельного выпуска
обновите версию KDE в метаданных и обеих инструкциях. Для намеренного отката
используйте локальную команду обновления и отдельный PR.
