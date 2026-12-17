"""
TP Le Labyrinthe hanté — algorithmes de plus court chemin.
=========================================================

C'EST LE SEUL FICHIER QUE VOUS DEVEZ MODIFIER.
Remplacez chaque « raise NotImplementedError » par votre code.
Vérifiez votre travail avec :   python tests_algos.py
Puis jouez :                    python jeu.py

La carte est une grille : grille[ligne][colonne] contient un caractère.
Une case est repérée par un tuple (ligne, colonne).

    '#'  mur (infranchissable)
    '.'  sol        coût 1
    'h'  herbe      coût 2
    'b'  boue       coût 5
    '~'  eau        coût 10

Le coût d'un déplacement est le coût de la case dans laquelle on ENTRE.
Le coût d'un chemin [c0, c1, ..., cn] vaut donc cout(c1) + ... + cout(cn).
"""

import heapq
from collections import deque, namedtuple

MUR = '#'

COUTS = {
    '.': 1,
    'h': 2,
    'b': 5,
    '~': 10,
    'P': 1,
    'F': 1,
    'S': 1,
    'o': 1,
}

# Les 4 directions : haut, bas, gauche, droite.
DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

# Résultat renvoyé par chaque algorithme :
#   chemin   : liste de cases de depart à arrivee (incluses), [] si aucun chemin
#   explores : liste des cases dans l'ordre où l'algorithme les a TRAITÉES
#              (sorties de la file / du tas). Sert à l'animation et aux statistiques.
#   cout     : coût total du chemin (float('inf') si aucun chemin)
# Exemple : return Resultat(chemin, explores, 12)
Resultat = namedtuple('Resultat', ['chemin', 'explores', 'cout'])


# ---------------------------------------------------------------------------
# Fonctions fournies
# ---------------------------------------------------------------------------

def cout_chemin(grille, chemin):
    """Coût total d'un chemin (fourni)."""
    if not chemin:
        return float('inf')
    return sum(cout(grille, c) for c in chemin[1:])


def dans_grille(grille, case):
    """Vrai si la case est à l'intérieur de la grille (fourni)."""
    l, c = case
    return 0 <= l < len(grille) and 0 <= c < len(grille[0])


# ---------------------------------------------------------------------------
# Partie 1 — la grille vue comme un graphe
# ---------------------------------------------------------------------------

def cout(grille, case):
    """Renvoie le coût pour ENTRER dans la case (utilisez le dictionnaire COUTS)."""
    ligne, colonne = case
    return COUTS[grille[ligne][colonne]]


def voisins(grille, case):
    """Renvoie la liste des cases voisines franchissables (haut, bas, gauche, droite).

    Une voisine doit être dans la grille et ne pas être un mur.
    """
    ligne, colonne = case
    resultat = []

    for dl, dc in DIRECTIONS:
        voisine = (ligne + dl, colonne + dc)

        if dans_grille(grille, voisine):
            l, c = voisine
            if grille[l][c] != MUR:
                resultat.append(voisine)

    return resultat


def reconstruire_chemin(parents, depart, arrivee):
    """Reconstruit le chemin depart -> arrivee.

    parents[v] = la case d'où l'on vient quand on a atteint v.
    Renvoie [depart, ..., arrivee], ou [] si arrivee n'a jamais été atteinte.
    Indice : partez de arrivee, remontez les parents, puis inversez la liste.
    """
    if depart == arrivee:
        return [depart]

    if arrivee not in parents:
        return []

    chemin = [arrivee]

    while chemin[-1] != depart:
        chemin.append(parents[chemin[-1]])

    chemin.reverse()
    return chemin


# ---------------------------------------------------------------------------
# Partie 2 — BFS et Dijkstra
# ---------------------------------------------------------------------------

def bfs(grille, depart, arrivee):
    """Parcours en largeur : trouve le chemin avec le moins de CASES (ignore les coûts).

    Utilisez une deque (file) : file.append(x) / file.popleft().
    Ajoutez chaque case à `explores` au moment où vous la sortez de la file.
    Le coût du chemin trouvé se calcule avec cout_chemin(grille, chemin).
    """
    file = deque([depart])
    parents = {depart: None}
    explores = []

    while file:
        case = file.popleft()
        explores.append(case)

        if case == arrivee:
            break

        for voisine in voisins(grille, case):
            if voisine not in parents:
                parents[voisine] = case
                file.append(voisine)

    chemin = reconstruire_chemin(parents, depart, arrivee)

    return Resultat(chemin, explores, cout_chemin(grille, chemin))


def dijkstra(grille, depart, arrivee):
    """Dijkstra : trouve le chemin de coût total minimal.

    Utilisez un tas binaire : heapq.heappush(tas, (distance, case)) et
    distance, case = heapq.heappop(tas).
    Attention : une même case peut être plusieurs fois dans le tas ;
    ignorez-la si elle a déjà été traitée.
    Arrêtez-vous dès que l'arrivée sort du tas.
    """
    tas = [(0, depart)]
    distances = {depart: 0}
    parents = {depart: None}
    visites = set()
    explores = []

    while tas:
        distance, case = heapq.heappop(tas)

        if case in visites:
            continue

        visites.add(case)
        explores.append(case)

        if case == arrivee:
            break

        for voisine in voisins(grille, case):
            nouvelle_distance = distance + cout(grille, voisine)

            if nouvelle_distance < distances.get(voisine, float('inf')):
                distances[voisine] = nouvelle_distance
                parents[voisine] = case
                heapq.heappush(tas, (nouvelle_distance, voisine))

    chemin = reconstruire_chemin(parents, depart, arrivee)

    return Resultat(chemin, explores, cout_chemin(grille, chemin))


# ---------------------------------------------------------------------------
# Partie 3 — A*
# ---------------------------------------------------------------------------

def manhattan(a, b):
    """Distance de Manhattan entre deux cases."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grille, depart, arrivee, h=manhattan, poids=1.0):
    """A* : comme Dijkstra, mais le tas est trié par f(n) = g(n) + poids * h(n, arrivee).

    g(n) = coût du meilleur chemin connu de depart à n (comme dist dans Dijkstra).
    poids = 1 : heuristique normale ; poids = 3 : heuristique « gonflée » (partie bonus).
    """
    tas = [(poids * h(depart, arrivee), h(depart, arrivee), depart)]
    distances = {depart: 0}
    parents = {depart: None}
    visites = set()
    explores = []

    while tas:
        priorite, _, case = heapq.heappop(tas)

        if case in visites:
            continue

        visites.add(case)
        explores.append(case)

        if case == arrivee:
            break

        for voisine in voisins(grille, case):
            if voisine in visites:
                continue

            nouvelle_distance = distances[case] + cout(grille, voisine)

            if nouvelle_distance < distances.get(voisine, float('inf')):
                distances[voisine] = nouvelle_distance
                parents[voisine] = case

                f = nouvelle_distance + poids * h(voisine, arrivee)
                heapq.heappush(tas, (f, h(voisine, arrivee), voisine))

    chemin = reconstruire_chemin(parents, depart, arrivee)

    return Resultat(chemin, explores, cout_chemin(grille, chemin))


# Table utilisée par le jeu et le banc d'essai (ne pas modifier).
ALGORITHMES = {
    'BFS': bfs,
    'Dijkstra': dijkstra,
    'A*': astar,
}
