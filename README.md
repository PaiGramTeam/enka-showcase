# enka-showcase

An async Python client for public [Enka.Network](https://enka.network/) showcases.
Requires Python 3.11 or newer. No account credentials or game data files are needed.

## Installation

```sh
uv add git+https://github.com/PaiGramTeam/enka-showcase
```

## Usage

```python
import asyncio

from enka_showcase import EnkaClient


async def main() -> None:
    async with EnkaClient(user_agent="ExampleBot/1.0") as client:
        showcase = await client.get_genshin_showcase(800000001)
        print(showcase.player.nickname, showcase.ttl)
        for character in showcase.characters:
            print(character.id, character.level)


asyncio.run(main())
```

Use your application's own User-Agent. Cache each response for at least its
`ttl` in seconds before querying the same game and UID again.

| Game | Client method | Public builds |
| --- | --- | --- |
| Genshin Impact | `get_genshin_showcase` | `showcase.characters` |
| Honkai: Star Rail | `get_starrail_showcase` | `showcase.characters` and `showcase.support` |
| Zenless Zone Zero | `get_zzz_showcase` | `showcase.agents` |

The game modules `enka_showcase.genshin`, `enka_showcase.starrail` and
`enka_showcase.zzz` expose Pydantic models. Save a snapshot with
`showcase.model_dump_json(by_alias=True, exclude_unset=True)` and reload it
with the corresponding model's `model_validate_json` method.

Catch `enka_showcase.EnkaException` for all client failures. In
`enka_showcase.errors`, `EnkaError` includes a stable `code` and optional
`status_code`. Transport failures raise `NetworkError`, including `TimedOut`.

## Development

Run `uv run --locked pytest -q` for the offline tests and `uv build --no-sources`
to build the wheel and source distribution. Pushing a tag matching the project
version (for example, `v0.1.0`) publishes to PyPI after tests pass.

Extracted from [SIMNet](https://github.com/PaiGramTeam/SIMNet) under the MIT license.
