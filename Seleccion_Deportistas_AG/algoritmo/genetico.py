import random

class AlgoritmoGeneticoHanoiVoleibol:
    def __init__(self, lista_enlazada, tam_poblacion=40, tasa_cruzamiento=0.85, tasa_mutacion=0.12):
        self.universo = lista_enlazada.a_lista_python()
        self.tam_poblacion = tam_poblacion
        self.tasa_cruzamiento = tasa_cruzamiento
        self.tasa_mutacion = tasa_mutacion
        self.poblacion = []
        self.datos_ultimo_cruce = {} 

    def generar_poblacion_inicial(self):
        self.poblacion = []
        for _ in range(self.tam_poblacion):
            if len(self.universo) >= 6:
                equipo = random.sample(self.universo, 6)
                self.poblacion.append([j.id for j in equipo])

    def calcular_fitness(self, cromosoma):
        if len(set(cromosoma)) < 6:
            return 1.0  

        jugadores = [j for id_j in cromosoma for j in self.universo if j.id == id_j]
        promedio_fisico = sum(j.obtener_promedio_habilidades() for j in jugadores) / 6.0
        
        roles_en_cancha = {j.posicion.lower().strip() for j in jugadores}
        roles_ideales = {"armador", "líbero", "punta", "central"}
        cobertura_tactica = len(roles_ideales.intersection(roles_en_cancha)) / 4.0
        
        return round((promedio_fisico * 0.7) + (cobertura_tactica * 30.0), 2)

    def seleccion_torneo(self):
        participantes = random.sample(self.poblacion, 3)
        return max(participantes, key=self.calcular_fitness)

    def crossover_un_punto(self, padre1, padre2):
        if random.random() < self.tasa_cruzamiento:
            punto = random.randint(1, 4)
            hijo1 = padre1[:punto] + padre2[punto:]
            hijo2 = padre2[:punto] + padre1[punto:]
            
            self.datos_ultimo_cruce = {
                "padre1": padre1.copy(), "fit_p1": self.calcular_fitness(padre1),
                "padre2": padre2.copy(), "fit_p2": self.calcular_fitness(padre2),
                "punto": punto,
                "hijo1_raw": hijo1.copy(), "hijo2_raw": hijo2.copy()
            }
            
            hijo1 = self._limpiar_clones(hijo1)
            hijo2 = self._limpiar_clones(hijo2)
            
            self.datos_ultimo_cruce["hijo1_neto"] = hijo1.copy()
            self.datos_ultimo_cruce["hijo2_neto"] = hijo2.copy()
            
            return hijo1, hijo2
        
        return padre1.copy(), padre2.copy()

    def _limpiar_clones(self, cromosoma):
        while len(set(cromosoma)) < 6:
            for idx, id_j in enumerate(cromosoma):
                if cromosoma.count(id_j) > 1:
                    libres = [j.id for j in self.universo if j.id not in cromosoma]
                    if libres:
                        cromosoma[idx] = random.choice(libres)
                    break
        return cromosoma

    def mutacion(self, cromosoma):
        if random.random() < self.tasa_mutacion:
            pos = random.randint(0, 5)
            libres = [j.id for j in self.universo if j.id not in cromosoma]
            if libres:
                cromosoma[pos] = random.choice(libres)
        return cromosoma

    def avanzar_generacion_base(self):
        nueva_pob = []
        mejor = max(self.poblacion, key=self.calcular_fitness)
        nueva_pob.append(mejor.copy())

        while len(nueva_pob) < self.tam_poblacion:
            p1 = self.seleccion_torneo()
            p2 = self.seleccion_torneo()
            h1, h2 = self.crossover_un_punto(p1, p2)
            nueva_pob.append(self.mutacion(h1))
            if len(nueva_pob) < self.tam_poblacion:
                nueva_pob.append(self.mutacion(h2))
        self.poblacion = nueva_pob

    def obtener_mejor_individuo(self):
        return max(self.poblacion, key=self.calcular_fitness)