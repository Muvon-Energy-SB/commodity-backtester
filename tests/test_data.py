from datetime import date

from backtester.data import parse_csv


def test_parse_csv_skips_missing_values():
    text = (
        "observation_date,PPOILUSDM\n"
        "1992-01-01,316.5\n"
        "1992-02-01,.\n"
        "1992-03-01,327.2\n"
    )
    rows = parse_csv(text)
    assert rows == [(date(1992, 1, 1), 316.5), (date(1992, 3, 1), 327.2)]
