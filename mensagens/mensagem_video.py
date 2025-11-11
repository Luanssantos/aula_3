from mensagens.mensagem_base import MensagemBase

class MensagemVideo(MensagemBase):
    def __init__(self, texto: str, arquivo: str, formato: str, duracao: int):
        super().__init__(texto)
        self._arquivo = arquivo
        self._formato = formato
        self._duracao = duracao

    def __str__(self):
        return f"[Vídeo] {self._texto} ({self._arquivo}.{self._formato}, {self._duracao}s)"
