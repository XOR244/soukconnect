"""Recherche par mots-clés : un index inversé (mot → références des produits)."""

from collections import defaultdict

from soukconnect.outils import mots_normalises
from soukconnect.produit import Produit

MOTS_IGNORES = {"a", "au", "aux", "d", "de", "des", "du", "en", "et", "l", "la", "le", "les"}


def mots_utiles(texte: str) -> set[str]:
    """Les mots du texte qui aident à chercher, sans accents ni majuscules."""
    return set(mots_normalises(texte)) - MOTS_IGNORES


class IndexTexte:
    """On prépare l'index une fois ; chaque recherche croise ensuite quelques ensembles."""

    def __init__(self) -> None:
        self._skus_par_mot: defaultdict[str, set[str]] = defaultdict(set)
        self._produits: dict[str, Produit] = {}

    def indexer(self, produit: Produit) -> None:
        self._produits[produit.sku] = produit
        for mot in mots_utiles(produit.nom):
            self._skus_par_mot[mot].add(produit.sku)

    def rechercher(self, requete: str) -> list[Produit]:
        """Produits qui contiennent TOUS les mots de la requête, triés par nom."""
        mots = mots_utiles(requete)
        if not mots:
            return []
        # .get() et non [] : chercher un mot inconnu ne doit pas l'ajouter à l'index
        skus = set.intersection(*(self._skus_par_mot.get(mot, set()) for mot in mots))
        return sorted((self._produits[sku] for sku in skus), key=lambda p: p.nom)
