class MensagemBase:
    def __init__(self, texto: str):
        self._texto = texto

    def __str__(self):
        return f"Mensagem: {self._texto}"
