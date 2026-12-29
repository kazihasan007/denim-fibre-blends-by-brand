import pytest

from fibres import GROUPS, load_jeans, parse_label


def test_different_names_for_one_fibre_are_joined():
    assert parse_label("98% cotton, 2% spandex") == parse_label("98% cotton, 2% elastane")


def test_cellulosic_fibres_are_added_together():
    assert parse_label("60% cotton, 25% rayon, 15% modal")["cellulosic"] == 40


@pytest.mark.parametrize("bad", ["90% cotton, 5% spandex", "98% cotton, 2% mystery", "cotton"])
def test_bad_labels_are_refused(bad):
    with pytest.raises(ValueError):
        parse_label(bad)


def test_every_brand_has_one_pair_per_range_and_cut():
    jeans = load_jeans()
    assert len(jeans) == 80 and jeans["brand"].nunique() == 20
    assert (jeans.groupby(["brand", "range", "cut"]).size() == 1).all()


def test_only_one_label_in_the_source_misses_100_percent():
    assert (load_jeans()[GROUPS].sum(axis=1) != 100).sum() == 1
