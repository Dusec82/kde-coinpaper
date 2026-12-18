# Core delivery / Поставка ядра

The ZIP is built offline. The separate Git comparison requires an upstream
repository with all tags. The first alpha uses the original 25-file list.
Later tags must match the reviewed list in delivery.py and runtime.txt.
If upstream changes this list, review and adapt the importer first.

On develop, KDE checks public Core releases twice daily (11:13 and 23:13 UTC).
The newest published release, including a prerelease, needs a successful
Core release run for the same tag and commit. Run the workflow with both
inputs blank to check immediately. A previous PR for the version, even if
closed, prevents automatic resubmission.

Enable PR creation by Actions in KDE. Scheduled checks use the built-in
token. Explicit tag and commit inputs and the optional repository_dispatch
event remain available for manual or immediate delivery.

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

В ветке develop KDE проверяет выпуски Core дважды в сутки (11:13 и 23:13 UTC).
Учитывается последний опубликованный выпуск, включая предварительные версии.
Нужен успешный запуск проверки выпуска Core для того же тега и коммита.
Для немедленной проверки запустите сценарий с обоими пустыми полями.
Если для версии уже открывали PR, даже закрытый, повторного PR не будет.

В KDE разрешите Actions создавать PR. Для проверки по расписанию достаточно
встроенного токена. Сохранены ручной ввод тега и полного хеша и возможность
немедленной доставки через repository_dispatch.

Задание с правами чтения сверяет текущую копию, готовит обновление от develop,
собирает ZIP и запускает тесты. Задание с правом записи повторяет импорт от
того же коммита и открывает PR. При расхождении существующей ветки или
попытке автоматического отката оно останавливается. Если develop изменился,
повторите запуск. Проверьте изменения и работу Plasma. Для отдельного выпуска
обновите версию KDE в метаданных и обеих инструкциях. Для намеренного отката
используйте локальную команду обновления и отдельный PR.
