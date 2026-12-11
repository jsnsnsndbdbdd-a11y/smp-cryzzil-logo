# SMP CryzZIl — логотип для TAB

Ресурспак для Minecraft **1.21.11**, который добавляет логотип сервера
**SMP CryzZIl** в шрифт игры. Используется в шапке TAB (header) вместо
текстового заголовка.

## Файл пака

**`SMP-CryzZIl-Logo.zip`** — готовый ресурспак.

- Прямая ссылка (GitHub Pages):
  `https://jsnsnsndbdbdd-a11y.github.io/smp-cryzzil-logo/SMP-CryzZIl-Logo.zip`
- Зеркало (raw):
  `https://raw.githubusercontent.com/jsnsnsndbdbdd-a11y/smp-cryzzil-logo/main/SMP-CryzZIl-Logo.zip`
- SHA-1: `3600cefcfdcecdde33cd0abb974a181e446aa7aa`

## Как это работает

Логотип нарезан на 3 горизонтальные полосы по 9 px — ровно высота строки
шрифта Minecraft. Полосы привязаны к символам `U+E000`, `U+E001`, `U+E002`
приватной области Unicode. Если поставить эти три символа на три соседние
строки, полосы склеиваются в цельное изображение **206×27 px**.

Файл `assets/minecraft/font/default.json` сохраняет все стандартные
провайдеры шрифта (`include/space`, `include/default`, `include/unifont`),
поэтому обычный текст в игре не ломается — добавляются только три глифа.

## Установка на сервер

В `server.properties`:

```properties
resource-pack=https://jsnsnsndbdbdd-a11y.github.io/smp-cryzzil-logo/SMP-CryzZIl-Logo.zip
resource-pack-sha1=3600cefcfdcecdde33cd0abb974a181e446aa7aa
resource-pack-prompt=
require-resource-pack=false
```

После изменения `server.properties` нужен перезапуск сервера.

В `plugins/TAB/config.yml` (шапка таба):

```yaml
header-footer:
  designs:
    default:
      header:
        - "\uE000"
        - "\uE001"
        - "\uE002"
        - "&8» &7Привет, &c&l%player% &8«"
```

Символы `\uE000`–`\uE002` можно вставлять прямо в YAML (это escape-последовательности
YAML) — TAB отправит их клиенту, и клиент отрисует полосы логотипа.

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
