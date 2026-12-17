import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handle_creaGrafo(self, e):
        valore = self._view.txtNumVoliMinimo.value
        try:
            valore = int(valore)
            if valore > 0:
                self._model.crea_grafo(valore)
                self._view.txt_result.controls.clear()
                self._view.txt_result.controls.append(ft.Text(f"Grafo creato: {self._model.conta_nodi(self._model.G)} nodi, {self._model.conta_edges(self._model.G)} archi"))
                self.abilita_pulsanti()
                self.popola_dd()
                self._view._page.update()


            else:
                self._view.show_alert("Inserire un numero positivo!")
                return

        except ValueError:
            self._view.show_alert("Inserire un numero!")

    def abilita_pulsanti(self):
        self._view.ddStatoPartenza.disabled = False
        self._view.btnStatiRaggiungibili.disabled = False
        self._view.txtNumStati.disabled = False
        self._view.btnCercaItinerario.disabled = False
        return

    def popola_dd(self):
        self._view.ddStatoPartenza.options.clear()
        nodi = self._model.nodi(self._model.G)
        for n in nodi:
            self._view.ddStatoPartenza.options.append(ft.dropdown.Option(key=str(n), text=str(str(n))))
        return


    def handle_statiRaggiungibili(self, e):
       partenza = self._view.ddStatoPartenza.value
       vicini = self._model.get_vicini(partenza)
       self._view.txt_result.controls.clear()
       self._view.txt_result.controls.append(ft.Text(f"Stati raggiungibili da {partenza}:"))
       for v in vicini:
            self._view.txt_result.controls.append(ft.Text(f"{v[1]} - {v[2]['weight']} voli"))
       self._view._page.update()

    def handleCercaItinerario(self, e):
        valore = self._view.txtNumStati.value
        try:
            valore = int(valore)
            if valore >= 3 and valore <= 6:
                if valore <= self._model.conta_nodi(self._model.G):
                    partenza = self._view.ddStatoPartenza.value
                    if partenza is None:
                        self._view.show_alert("Selezionare uno stato di partenza!")
                        return
                    percorso,peso = self._model.cerca_percorso(valore, partenza)
                    self._view.txt_result.controls.clear()
                    self._view.txt_result.controls.append(ft.Text("Percorso circolare migliore:"))
                    n=0
                    for i in range(0, len(percorso)-1):
                        n+=1
                        peso_parziale = self._model.get_peso(percorso[i], percorso[i+1])
                        self._view.txt_result.controls.append(ft.Text(f" {n}) {percorso[i]} -> {percorso[i+1]}: {peso_parziale} voli"))
                    self._view.txt_result.controls.append(ft.Text(f"Punteggio complessivo: {peso}"))
                    self._view._page.update()
                else:
                    self._view.show_alert("Il numero non può essere maggiore del numero di nodi!")
                    return
            else:
                self._view.show_alert("Il numero deve essere compreso tra 3 e 6!")
        except ValueError:
            self._view.show_alert("Inserire un numero!")
            return


