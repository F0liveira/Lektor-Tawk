# Changelog

## 0.2.0 (unreleased)

- The plugin works with Lektor 3.3 and 3.4 again (hooks now accept `**extra`), on Python 3.10 or newer
- A missing `live_chat_code` no longer stops Lektor from starting. You get a warning and `render_tawk()` outputs nothing
- Alternatively set `property_id` and `widget_id` instead of `live_chat_code`
- New `enabled` option, handy for switching the chat off while developing
- The code is checked before it goes into the page, anything other than letters, digits and `/` is rejected
- `render_tawk()` now records a dependency on `configs/tawk.ini`, so pages are rebuilt when you change it
- The script is rendered without the leading indentation
- Move packaging to `pyproject.toml` (hatchling), add tests and CI

## 0.1 (2021-06-10)

First release.
