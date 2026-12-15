from __future__ import annotations

import re
from dataclasses import dataclass

import click
from lektor.pluginsystem import Plugin
from lektor.reporter import reporter
from markupsafe import Markup

# Ids in the embed code ("<property id>/<widget id>") are letters and digits only.
# Checking this keeps anything odd in the config out of the page.
CODE_RE = re.compile(r"[A-Za-z0-9]+(?:/[A-Za-z0-9]+)*")

TRUE_VALUES = {"1", "true", "yes", "on"}
FALSE_VALUES = {"0", "false", "no", "off"}

SCRIPT = """\
<script type="text/javascript">
var Tawk_API=Tawk_API||{}, Tawk_LoadStart=new Date();
(function(){
    var s1=document.createElement("script"),s0=document.getElementsByTagName("script")[0];
    s1.async=true;
    s1.src='https://embed.tawk.to/%(code)s';
    s1.charset='UTF-8';
    s1.setAttribute('crossorigin','*');
    s0.parentNode.insertBefore(s1,s0);
})();
</script>
"""


class ConfigError(Exception):
    pass


@dataclass
class TawkConfig:
    enabled: bool = True
    code: str | None = None

    @classmethod
    def from_ini(cls, ini) -> TawkConfig:
        def get(key: str) -> str:
            return (ini.get(key) or "").strip().strip("/")

        enabled = (ini.get("enabled") or "yes").strip().lower()
        if enabled in TRUE_VALUES:
            is_enabled = True
        elif enabled in FALSE_VALUES:
            is_enabled = False
        else:
            raise ConfigError(f"enabled must be yes or no, not {enabled!r}")

        code = get("live_chat_code")
        property_id = get("property_id")
        widget_id = get("widget_id")
        if not code and (property_id or widget_id):
            if not (property_id and widget_id):
                raise ConfigError("property_id and widget_id have to be set together")
            code = f"{property_id}/{widget_id}"
        if code and not CODE_RE.fullmatch(code):
            raise ConfigError(
                f"{code!r} is not a valid tawk.to code, it should look like "
                "property_id/widget_id"
            )
        return cls(enabled=is_enabled, code=code or None)


class TawkPlugin(Plugin):
    name = "Lektor Tawk"
    description = "Lektor plugin that adds the tawk.to live chat widget."

    def on_setup_env(self, **extra):
        config = self.load_config(report=True)
        if config.enabled and not config.code:
            self.warn(
                "live_chat_code is not set, render_tawk() will output nothing. "
                "Add it to configs/tawk.ini"
            )
        self.env.jinja_env.globals["render_tawk"] = self.render_tawk

    def warn(self, message: str) -> None:
        reporter.report_generic(click.style(f"tawk: {message}", fg="yellow"))

    def load_config(self, report: bool = False) -> TawkConfig:
        try:
            return TawkConfig.from_ini(self.get_config())
        except ConfigError as exc:
            if report:
                self.warn(f"{exc}, render_tawk() will output nothing")
            return TawkConfig(enabled=False)

    def render_tawk(self) -> Markup:
        # Read the config here, not once at startup, so Lektor knows pages using
        # render_tawk() depend on configs/tawk.ini.
        config = self.load_config()
        if not config.enabled or not config.code:
            return Markup("")
        return Markup(SCRIPT % {"code": config.code})
