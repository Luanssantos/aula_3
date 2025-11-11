from canais.canal_base import CanalBase

class Instagram(CanalBase):
    def __init__(self, usuario: str):
        super().__init__(usuario)

    def enviar(self, mensagem):
        print(f"[Instagram] Enviando para @{self._identificador}: {mensagem}")

