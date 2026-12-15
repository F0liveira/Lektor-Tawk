import re


def test_renders_the_embed_script(build, write_config):
    write_config("live_chat_code = abc123/def456\n")
    html = build()
    assert "s1.src='https://embed.tawk.to/abc123/def456';" in html
    assert "var Tawk_API=Tawk_API||{}" in html
    assert html.count("<script") == 1
    # inside the body, not escaped
    assert re.search(r"<body>.*<script type=\"text/javascript\">", html, re.DOTALL)


def test_property_and_widget_id(build, write_config):
    write_config("property_id = abc123\nwidget_id = default\n")
    assert "https://embed.tawk.to/abc123/default'" in build()


def test_plugin_is_registered(project_path):
    from lektor.project import Project

    env = Project.from_file(str(project_path / "test.lektorproject")).make_env()
    assert set(env.plugins) == {"tawk"}
    plugin = env.plugins["tawk"]
    assert plugin.name == "Lektor Tawk"
    assert plugin.description


def test_missing_config_file_warns_and_renders_nothing(build, messages):
    html = build()
    assert "tawk.to" not in html
    assert "<script" not in html
    assert any("live_chat_code is not set" in m for m in messages)


def test_missing_code_warns_and_renders_nothing(build, write_config, messages):
    write_config("enabled = yes\n")
    html = build()
    assert "<script" not in html
    assert any("live_chat_code is not set" in m for m in messages)


def test_invalid_code_warns_and_renders_nothing(build, write_config, messages):
    write_config("live_chat_code = abc/def'; alert(1)\n")
    html = build()
    assert "<script" not in html
    assert "alert" not in html
    assert any("not a valid tawk.to code" in m for m in messages)


def test_disabled_renders_nothing_without_a_warning(build, write_config, messages):
    write_config("live_chat_code = abc123/def456\nenabled = no\n")
    html = build()
    assert "<script" not in html
    assert not messages


def test_changing_the_config_rebuilds_the_page(build, write_config):
    write_config("live_chat_code = abc123/one\n")
    assert "abc123/one" in build()
    write_config("live_chat_code = abc123/second\n")
    html = build()
    assert "abc123/second" in html
    assert "abc123/one" not in html
