from canais.whatsapp import WhatsApp
from canais.facebook import Facebook
from mensagens.mensagem_texto import MensagemTexto
from mensagens.mensagem_video import MensagemVideo

if __name__ == "__main__":
    msg1 = MensagemTexto("Olá, mundo!", "10/11/2025")
    msg2 = MensagemVideo("Veja isso", "video1", "mp4", 120)

    canal1 = WhatsApp("+5511999999999")
    canal2 = Facebook("luansantosx")

    canal1.enviar(msg1)
    canal2.enviar(msg2)
