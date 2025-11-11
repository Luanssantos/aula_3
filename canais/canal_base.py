class CanalBase:
    def __init__(self, identificador: str):
        self._identificador = identificador

    def enviar(self, mensagem):
        raise NotImplementedError("Método enviar() deve ser implementado.")
