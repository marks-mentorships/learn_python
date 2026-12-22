import io
from contextlib import redirect_stdout

import pytest

from checks.helpers import check, load, run_script


def test_price_line():
    price_line = load("stage3", "price_report").price_line
    check("price_line('B0001', 2550000)", price_line("B0001", 2_550_000), "B0001: 2,550,000 VND (100.39 USD)")
    check("price_line('B0044', 1000000)", price_line("B0044", 1_000_000), "B0044: 1,000,000 VND (39.37 USD)")


def test_uses_the_imported_functions():
    module = load("stage3", "price_report")
    for name in ("to_usd", "format_vnd"):
        if getattr(getattr(module, name, None), "__module__", "") != "price_tools":
            pytest.fail(f"write `from price_tools import format_vnd, to_usd` at the top ({name} is missing)")


def test_import_prints_nothing():
    with redirect_stdout(io.StringIO()) as out:
        load("stage3", "price_report")
    check("the text printed when the file is imported", out.getvalue(), "")


def test_running_it_prints_the_line():
    check("the text printed by the script", run_script("stage3", "price_report").stdout.strip(), "B0001: 2,550,000 VND (100.39 USD)")
