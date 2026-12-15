from setuptools import setup

setup(
    name="lektor-tawk",
    version="0.1",
    author="Fabio Oliveira",
    author_email="lopesoliveirafabio@hotmail.com",
    url="https://github.com/F0liveira/Lektor-Tawk",
    license="MIT",
    description="Lektor plugin to add Tawk to a website.",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    keywords="Lektor plugin",
    py_modules=["lektor_tawk"],
    classifiers=["Framework :: Lektor", "Environment :: Plugins"],
    entry_points={"lektor.plugins": ["tawk = lektor_tawk:TawkPlugin"]},
)
