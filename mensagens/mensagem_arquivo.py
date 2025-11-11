from mensagens.mensagem_base import MensagemBase

class MensagemArquivo(MensagemBase):
    def __init__(self, texto: str, arquivo: str, formato: str):
        super().__init__(texto)
        self._arquivo = arquivo
        self._formato = formato

    def __str__(self):
        return f"[Arquivo] {self._texto} ({self._arquivo}.{self._formato})"
