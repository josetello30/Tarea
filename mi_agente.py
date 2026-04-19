from entorno import Agente


class MiAgente(Agente):

    def __init__(self):
        super().__init__(nombre="Mi Agente")
        self.memoria = set()  # guarda posiciones visitadas

    def al_iniciar(self):
        pass

    def decidir(self, percepcion):

        pos = percepcion['posicion']
        self.memoria.add(pos)

        movimientos = {
            'arriba': (-1, 0),
            'abajo': (1, 0),
            'izquierda': (0, -1),
            'derecha': (0, 1)
        }

        # 1. Si hay meta cerca → ir directo
        #  ACCIONES = ['arriba', 'abajo', 'izquierda', 'derecha']
        for direccion in self.ACCIONES:
            if percepcion.get(direccion) == 'meta':
                return direccion

        #En caso se encuentre direccion hacia la meta
        if 'direccion_meta' in percepcion:
            vert,horiz=percepcion['direccion_meta']
            for direccion in [vert,horiz]:
                if percepcion.get(direccion) == 'libre':
                    dx,dy= movimientos [direccion]
                nueva_pos = (pos[0]+dx,pos[1]+dy)
                if nueva_pos not in self.memoria:
                    return direccion
        # 3. Explorar casillas no visitadas
        for direccion in self.ACCIONES:
            if percepcion.get(direccion) == 'libre':
                dx, dy = movimientos[direccion]
                nueva_pos = (pos[0] + dx, pos[1] + dy)

                if nueva_pos not in self.memoria:
                    return direccion

        # 4. Si todo fue visitado → moverse igual (backtracking)
        for direccion in self.ACCIONES:
            if percepcion.get(direccion) == 'libre':
                return direccion

        # 5. Caso extremo (no debería pasar)
        return 'arriba'