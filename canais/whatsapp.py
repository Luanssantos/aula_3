from canais.canal_base import CanalBase

class WhatsApp(CanalBase):
    def enviar(self, mensagem):
        print(f"[WhatsApp] Enviando para {self._identificador}: {mensagem}")
