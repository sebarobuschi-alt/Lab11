import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._lista_stazioni = []
        self._diz_stazioni = {}
    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G.clear()
        if len(self._lista_stazioni) != 0:
            pass
        else:
            for r in DAO.read_all_stazioni():
                self._lista_stazioni.append(r)
                self._diz_stazioni[r.id] = r

        #self.G.add_nodes_from(self._lista_stazioni)
        for e in DAO.read_tratte(year):
            u = self._diz_stazioni[e["id_stazione1"]]
            v = self._diz_stazioni[e["id_stazione2"]]
            self.G.add_edge(u, v, p=e["p"])
        return self.G

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return sorted(list(self.G.nodes()),key = lambda s:s.id)
    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """

        return self.G.degree[node]

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)
    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        #albero = nx.dfs_tree(self.G,start)
        #a = list(albero)
        #a.remove(start)
        lista_nodi = []
        visitati = set()
        def ricorsione(nodo_sorgente):
            visitati.add(nodo_sorgente)
            lista_nodi.append(nodo_sorgente)
            for vicino in nx.neighbors(self.G,nodo_sorgente):
                if vicino not in visitati:
                    ricorsione(vicino)

        ricorsione(start)
        lista_nodi.remove(start)
        b = lista_nodi
        return b