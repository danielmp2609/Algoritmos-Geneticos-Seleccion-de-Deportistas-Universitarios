class Deportista:
    def __init__(self, id_jugador, nombre, posicion, velocidad, resistencia, ofensiva, defensa, trabajo_equipo, experiencia):
        self.id = id_jugador
        self.nombre = nombre
        self.posicion = posicion
        self.velocidad = velocidad
        self.resistencia = resistencia
        self.ofensiva = ofensiva
        self.defensa = defensa
        self.trabajo_equipo = trabajo_equipo
        self.experiencia = experiencia

    def obtener_promedio_habilidades(self):
        return (self.velocidad + self.resistencia + self.ofensiva + self.defensa + self.trabajo_equipo + self.experiencia) / 6.0