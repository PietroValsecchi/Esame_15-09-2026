import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self.G = nx.DiGraph()


    def crea_grafo(self, valore):
        self.G.clear()
        nodi = DAO.get_nodi(valore)
        for n in nodi:
            self.G.add_node(n)
        edge = DAO.get_edges()
        for partenza,arrivo,peso in edge:
            if partenza in nodi:
                if arrivo in nodi:
                    self.G.add_edge(partenza, arrivo, weight=peso)
        return self.G


    def conta_nodi(self, grafo):
        nodi = list(nx.nodes(grafo))
        conto = 0
        for n in nodi:
            conto += 1
        return conto


    def conta_edges(self, grafo):
        edges = list(nx.edges(grafo))
        conto = 0
        for e in edges:
            conto += 1
        return conto

    def nodi(self, grafo):
        nodi = list(nx.nodes(grafo))
        return nodi

    def get_vicini(self, nodo):
        vicini = list(self.G.edges(nodo, data=True))
        vicini_ordinati = sorted(vicini, key=lambda e:e[2]["weight"], reverse=True)
        return vicini_ordinati

    def cerca_percorso(self, valore, partenza):
        self.soglia = valore
        self.punteggio = 0
        percorso = [partenza]
        self.ricorsiva(self.soglia, percorso, self.punteggio)
        return self.percorso, self.punteggio

    def ricorsiva(self, soglia, percorso, punteggio):
        if len(percorso) == soglia:
            ultimo = percorso[-1]
            if self.G.has_edge(ultimo, percorso[0]):
                peso_ritorno = self.G[ultimo][percorso[0]]["weight"]
                punteggio_totale = punteggio + peso_ritorno
                if punteggio_totale > self.punteggio:
                    self.punteggio = punteggio_totale
                    self.percorso = percorso.copy()
                    self.percorso.append(percorso[0])
                    return
        for partenza,arrivo,peso in self.get_vicini(percorso[-1]):
            if arrivo not in percorso:
                punteggio_nuovo = punteggio + peso['weight']
                percorso.append(arrivo)
                self.ricorsiva(self.soglia, percorso, punteggio_nuovo)
                percorso.pop()

    def get_peso(self, nodo1, nodo2):
        peso = self.G[nodo1][nodo2]["weight"]
        return peso



