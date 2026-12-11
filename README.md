# SMP CryzZIl — логотип для TAB

Ресурспак для Minecraft **1.21.11**, который добавляет логотип сервера
**SMP CryzZIl** в шрифт игры. Используется в шапке TAB (header) вместо
текстового заголовка.

## Файл пака

**`SMP-CryzZIl-Logo.zip`** — готовый ресурспак (12 КБ).

- Прямая ссылка (GitHub Pages):
  `https://jsnsnsndbdbdd-a11y.github.io/smp-cryzzil-logo/SMP-CryzZIl-Logo.zip`
- Зеркало (raw):
  `https://raw.githubusercontent.com/jsnsnsndbdbdd-a11y/smp-cryzzil-logo/main/SMP-CryzZIl-Logo.zip`
- SHA-1: `a2ef710b91efb3c0f00658b14285fcc4a72656a3`

## Как это работает

В шрифте Minecraft высота строки — ровно **9 px**. Логотип отмасштабирован
до **264×36** и нарезан на **4 полосы по 9 px**. Полосы привязаны к символам
`U+E000`…`U+E003` приватной области Unicode: если поставить эти четыре
символа на четыре соседние строки, полосы склеиваются в цельное
изображение без швов.

В правом столбце каждой полосы стоит невидимый пиксель (`alpha=1`) —
он нужен, чтобы у всех глифов была одинаковая ширина (265 px). Иначе
Minecraft обрезает глиф по последнему непрозрачному столбцу, строки
центрируются по-разному и полосы разъезжаются по горизонтали.

Файл `assets/minecraft/font/default.json` сохраняет все стандартные
провайдеры шрифта (`include/space`, `include/default`, `include/unifont`),
поэтому обычный текст в игре не ломается — добавляются только четыре глифа.

Формат пака — 75 (`min_format`/`max_format`), это ровно 1.21.11.

## Установка на сервер

`server.properties`:

```properties
resource-pack=https://jsnsnsndbdbdd-a11y.github.io/smp-cryzzil-logo/SMP-CryzZIl-Logo.zip
resource-pack-sha1=a2ef710b91efb3c0f00658b14285fcc4a72656a3
require-resource-pack=false
```

После изменения `server.properties` нужен перезапуск сервера.

`plugins/TAB/config.yml` (шапка таба):

```yaml
header-footer:
  designs:
    default:
      header:
        - "\uE000"
        - "\uE001"
        - "\uE002"
        - "\uE003"
        - "<gray>»</gray> <white>Привет,</white> <red>%player%</red> <gray>«</gray>"
```

`\uE000`…`\uE003` — escape-последовательности YAML, TAB отправит символы
клиенту, а клиент с ресурспаком отрисует полосы логотипа.

## Структура репозитория

| Путь | Что это |
|---|---|
| `SMP-CryzZIl-Logo.zip` | Готовый ресурспак |
| `pack/` | Исходники пака (`pack.mcmeta`, шрифт, текстуры) |
| `logo.png` | Исходное изображение логотипа |
| `build_pack.py` | Скрипт сборки zip из `logo.png` |
| `preview.png` | Превью логотипа на тёмном фоне |

## Пересборка

```bash
py build_pack.py
```

Скрипт обрежет прозрачные поля, отмасштабирует логотип до 264×36, нарежет
на 4 полосы, соберёт `SMP-CryzZIl-Logo.zip` и напечатает SHA-1.
