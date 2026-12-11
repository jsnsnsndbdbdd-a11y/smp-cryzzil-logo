# SMP CryzZIl — логотип для TAB

Ресурспак для Minecraft **1.21.11**, который добавляет логотип сервера
**SMP CryzZIl** в шрифт игры. Используется в шапке TAB (header) вместо
текстового заголовка.

## Файл пака

**`SMP-CryzZIl-Logo.zip`** — готовый ресурспак (9 КБ).

- Прямая ссылка (GitHub Pages):
  `https://jsnsnsndbdbdd-a11y.github.io/smp-cryzzil-logo/SMP-CryzZIl-Logo.zip`
- Зеркало (raw):
  `https://raw.githubusercontent.com/jsnsnsndbdbdd-a11y/smp-cryzzil-logo/main/SMP-CryzZIl-Logo.zip`
- SHA-1: `8ecea898cf949da26a854a16452e97521c720e13`

## Как это работает

В шрифте Minecraft высота строки — ровно **9 px**. Логотип отмасштабирован
до **206×27** и нарезан на **3 полосы по 9 px**. Полосы привязаны к символам
`U+E000`…`U+E002` приватной области Unicode: если поставить эти три
символа на три соседние строки, полосы склеиваются в цельное
изображение без швов.

Ограничения, из-за которых выбран именно такой размер:

- Полоса не может быть шире **256 px** — глифы складываются в атлас
  шрифта 256×256 (`FontTexture.SIZE`), более широкий глиф туда не влезает
  и игра рисует вместо него «квадратик-заглушку». Поэтому 3 полосы по
  27 px высоты (206 px ширины), а не 4 полосы (264 px).
- Высота полосы — ровно 9 px: выше нельзя, соседние строки перекрываются.
- В правом столбце каждой полосы стоит невидимый пиксель (`alpha=1`) —
  иначе Minecraft обрезает глиф по последнему непрозрачному столбцу,
  строки центрируются по-разному и полосы разъезжаются по горизонтали.

Файл `assets/minecraft/font/default.json` сохраняет все стандартные
провайдеры шрифта (`include/space`, `include/default`, `include/unifont`),
поэтому обычный текст в игре не ломается — добавляются только три глифа.

Формат пака — 75 (`min_format`/`max_format`), это ровно 1.21.11.

## Установка на сервер

`server.properties`:

```properties
resource-pack=https://jsnsnsndbdbdd-a11y.github.io/smp-cryzzil-logo/SMP-CryzZIl-Logo.zip
resource-pack-sha1=8ecea898cf949da26a854a16452e97521c720e13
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
        - "<gray>»</gray> <white>Привет,</white> <red>%player%</red> <gray>«</gray>"
```

`\uE000`…`\uE002` — escape-последовательности YAML, TAB отправит символы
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

Скрипт обрежет прозрачные поля, отмасштабирует логотип до 206×27, нарежет
на 3 полосы, соберёт `SMP-CryzZIl-Logo.zip` и напечатает SHA-1.
