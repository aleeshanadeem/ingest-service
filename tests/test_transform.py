from ingest.transform import normalise_email


def test_normalise_email_regression() -> None:
    assert normalise_email("  Aleesha.Nadeem@Northwind.COM \n") == (
        "aleesha.nadeem@northwind.com"
    )