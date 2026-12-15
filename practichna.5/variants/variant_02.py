"""Практична робота 5. Задача 2. Навігація.

Правила: student.md, розділ «Опис задач», задача 2.
Відкриті тести: pytest -k T02
Попередній перегляд у браузері: python preview.py НОМЕР_ВАРІАНТА
"""

from html import escape
import re

_ID_RE = re.compile(r"^[a-z][a-z0-9-]*$")


def build_nav(site: dict) -> str:
    """Повертає фрагмент HTML: меню <nav> для сайту, описаного словником site."""
    if not isinstance(site, dict):
        raise ValueError("Немає розділів")

    sections = site.get("sections")
    if not isinstance(sections, list) or not sections:
        raise ValueError("Немає розділів")

    items_html: list[str] = []
    for sec in sections:
        if not isinstance(sec, dict):
            raise ValueError("Некоректний розділ")

        sec_id = sec.get("id")
        if not isinstance(sec_id, str) or not _ID_RE.match(sec_id):
            raise ValueError(f"Некоректний id: {sec_id}")

        title = sec.get("title")
        if not isinstance(title, str) or not title.strip():
            raise ValueError(f"Порожній заголовок: {sec_id}")

        safe_id = escape(sec_id, quote=True)
        safe_title = escape(title.strip())
        items_html.append(f'<li><a href="#{safe_id}">{safe_title}</a></li>')

    items_html.append('<li><a href="#contact">Зв\'язок</a></li>')

    return '<nav id="site-nav"><ul>' + "".join(items_html) + "</ul></nav>"
