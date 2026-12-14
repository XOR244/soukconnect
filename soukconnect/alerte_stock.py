"""Alerte de stock bas : un abonné du bus d'événements (pattern Observer)."""

from dataclasses import dataclass

from soukconnect.commande import Commande
from soukconnect.produit import ProduitEnStock


@dataclass(frozen=True)
class Alerte:
    cooperative: str
    sku: str
    stock_restant: int


class AlerteStock:
    """Après chaque commande payée, signale les produits passés sous le seuil."""

    def __init__(self, seuil: int = 5):
        self._seuil = seuil
        self.alertes: list[Alerte] = []

    def sur_commande_payee(self, commande: Commande) -> None:
        for ligne in commande.lignes:
            produit = ligne.produit
            # Seuls les produits en stock ont une quantité à surveiller
            if isinstance(produit, ProduitEnStock) and produit.stock < self._seuil:
                nom = produit.cooperative.nom if produit.cooperative else "Sans coopérative"
                self.alertes.append(Alerte(nom, produit.sku, produit.stock))
