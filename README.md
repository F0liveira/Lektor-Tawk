# lektor-tawk

A [Lektor](https://www.getlektor.com/) plugin that adds the [tawk.to](https://www.tawk.to/) live chat widget to your site. Once it's enabled you get a `render_tawk()` function for your templates.

## Installation

```
lektor plugins add tawk
```

or add it to your `.lektorproject` file by hand:

```ini
[packages]
lektor-tawk = 0.2.0
```

Lektor 3.3 and the 3.4 betas are supported, on Python 3.10 or newer.

## Configuration

Create `configs/tawk.ini` and put your chat code in it:

```ini
live_chat_code = 5f1234567890abcdef123456/1abcdefgh
```

That's the part of the embed link after `https://embed.tawk.to/`. You can find it in the tawk.to dashboard under Administration → Channels → Chat Widget. The property id is in the same page's URL, and the widget id is in the "Direct Chat Link" and in the embed code.

If you'd rather keep the two ids apart, this does the same thing:

```ini
property_id = 5f1234567890abcdef123456
widget_id = 1abcdefgh
```

To switch the chat off without removing the config, for example while developing, add:

```ini
enabled = no
```

The code can only contain letters, digits and `/`. Anything else is refused, so a typo in the config can't end up as script in your pages.

If the code is missing or invalid, Lektor prints a warning when it starts and `render_tawk()` outputs nothing. (Version 0.1 stopped Lektor with an error instead.)

## In templates

Call `render_tawk()` in the template where you want the chat, usually just before the closing `</body>` of your layout:

```html+jinja
    {{ render_tawk() }}
  </body>
</html>
```

Note that it has to be called with the parentheses. The 0.1 README showed `{{ render_tawk }}`, which doesn't render anything.

## Development

```
uv run noxfile.py
```

runs the tests on Python 3.10 to 3.14 against Lektor 3.3 and 3.4, plus ruff and a build check. For a quick run in your own venv: `pip install -e . lektor pytest && pytest`.

## License

MIT, see [LICENSE](https://github.com/F0liveira/Lektor-Tawk/blob/master/LICENSE).
