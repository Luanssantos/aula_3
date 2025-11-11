from mensagens.mensagem_base import MensagemBase

class MensagemTexto(MensagemBase):
    def __init__(self, texto: str, data_envio: str):
        super().__init__(texto)
        self._data_envio = data_envio

    def __str__(self):
        return f"[Texto] {self._texto} | Enviado em: {self._data_envio}"
