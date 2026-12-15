import pytest
from inifile import IniFile

from lektor_tawk import ConfigError
from lektor_tawk import TawkConfig


@pytest.fixture
def ini(tmp_path):
    def make(text):
        path = tmp_path / "tawk.ini"
        path.write_text(text, encoding="utf-8")
        return IniFile(str(path))

    return make


def test_defaults(ini):
    assert TawkConfig.from_ini(ini("")) == TawkConfig(enabled=True, code=None)


def test_live_chat_code(ini):
    config = TawkConfig.from_ini(ini("live_chat_code = abc123/def456\n"))
    assert config == TawkConfig(enabled=True, code="abc123/def456")


def test_surrounding_slashes_and_spaces_are_ignored(ini):
    config = TawkConfig.from_ini(ini("live_chat_code =  /abc123/default/ \n"))
    assert config.code == "abc123/default"


def test_property_and_widget_id(ini):
    config = TawkConfig.from_ini(ini("property_id = abc123\nwidget_id = def456\n"))
    assert config.code == "abc123/def456"


def test_live_chat_code_wins_over_ids(ini):
    config = TawkConfig.from_ini(
        ini("live_chat_code = one/two\nproperty_id = abc\nwidget_id = def\n")
    )
    assert config.code == "one/two"


def test_ids_have_to_come_together(ini):
    with pytest.raises(ConfigError, match="together"):
        TawkConfig.from_ini(ini("property_id = abc123\n"))
    with pytest.raises(ConfigError, match="together"):
        TawkConfig.from_ini(ini("widget_id = abc123\n"))


@pytest.mark.parametrize(
    "code",
    [
        "abc/def'; alert(1); //",
        'abc/def"></script><script>alert(1)</script>',
        "abc def/ghi",
        "abc?x=1/def",
        "https://embed.tawk.to/abc/def",
        "abc//def",
        "ab-c/def",
    ],
)
def test_invalid_codes_are_refused(ini, code):
    with pytest.raises(ConfigError, match="not a valid"):
        TawkConfig.from_ini(ini(f"live_chat_code = {code}\n"))


@pytest.mark.parametrize("value", ["yes", "true", "1", "on", "YES"])
def test_enabled_true(ini, value):
    assert TawkConfig.from_ini(ini(f"enabled = {value}\n")).enabled is True


@pytest.mark.parametrize("value", ["no", "false", "0", "off", "No"])
def test_enabled_false(ini, value):
    assert TawkConfig.from_ini(ini(f"enabled = {value}\n")).enabled is False


def test_enabled_must_be_a_boolean(ini):
    with pytest.raises(ConfigError, match="enabled"):
        TawkConfig.from_ini(ini("enabled = maybe\n"))
