from decimal import Decimal

import pytest

from soukconnect.exceptions import QuantiteInvalide, StockInsuffisant
from soukconnect.panier import Panier


@pytest.fixture
def panier(youssef) -> Panier:
    return Panier(youssef)


def test_un_panier_neuf_est_vide(panier):
    assert panier.est_vide()
    assert panier.sous_total() == Decimal("0")


def test_ajouter_un_produit(panier, huile):
    panier.ajouter(huile, 2)
    assert panier.nombre_articles() == 2
    assert panier.sous_total() == Decimal("299.80")


def test_ajouter_deux_fois_le_meme_produit_cumule_la_quantite(panier, huile):
    panier.ajouter(huile, 1)
    panier.ajouter(huile, 2)
    assert len(panier.lignes) == 1
    assert panier.quantite_de(huile) == 3


def test_on_ne_peut_pas_depasser_le_stock(panier, tajine):  # 5 tajines en stock
    panier.ajouter(tajine, 3)
    with pytest.raises(StockInsuffisant):
        panier.ajouter(tajine, 3)  # 6 > 5
    assert panier.quantite_de(tajine) == 3


def test_une_quantite_nulle_est_refusee(panier, huile):
    with pytest.raises(QuantiteInvalide):
        panier.ajouter(huile, 0)


def test_le_panier_ne_reserve_pas_le_stock(panier, huile):
    panier.ajouter(huile, 4)
    assert huile.stock == 20


def test_retirer_une_partie_puis_tout(panier, huile):
    panier.ajouter(huile, 3)
    panier.retirer(huile, 1)
    assert panier.quantite_de(huile) == 2
    panier.retirer(huile)
    assert panier.est_vide()


def test_retirer_un_produit_absent_leve_une_erreur(panier, huile):
    with pytest.raises(KeyError):
        panier.retirer(huile)


def test_changer_la_quantite(panier, tajine):
    panier.ajouter(tajine, 1)
    panier.changer_quantite(tajine, 4)
    assert panier.quantite_de(tajine) == 4
    with pytest.raises(StockInsuffisant):
        panier.changer_quantite(tajine, 6)


def test_sous_total_de_plusieurs_lignes(panier_rempli):
    assert panier_rempli.sous_total() == Decimal("519.80")
