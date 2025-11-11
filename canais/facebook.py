from canais.canal_base import CanalBase

class Facebook(CanalBase):
    def enviar(self, mensagem):
        print(f"[Facebook] Enviando para @{self._identificador}: {mensagem}")
