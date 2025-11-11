from canais.canal_base import CanalBase

class Telegram(CanalBase):
    def __init__(self, identificador: str, tipo_identificador: str = "usuario"):
        super().__init__(identificador)
        self._tipo_identificador = tipo_identificador.lower()

    def enviar(self, mensagem):
        if self._tipo_identificador == "telefone":
            destino = f"número {self._identificador}"
        else:
            destino = f"usuário @{self._identificador}"

        print(f"[Telegram] Enviando para {destino}: {mensagem}")
