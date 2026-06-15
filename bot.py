import os
import time
import vk_api
from vk_api.bot_longpoll import VkBotLongPoll, VkBotEventType

TOKEN = os.getenv("VK_TOKEN")
GROUP_ID = int(os.getenv("VK_GROUP_ID", "73675403"))

vk_session = vk_api.VkApi(token=TOKEN)
vk = vk_session.get_api()
longpoll = VkBotLongPoll(vk_session, GROUP_ID)

print("Bot iniciado com sucesso.")

def responder_topico(topic_id, mensagem):
    vk.board.addComment(
        group_id=GROUP_ID,
        topic_id=topic_id,
        message=mensagem,
        from_group=1
    )

for event in longpoll.listen():
    try:
        if event.type == VkBotEventType.BOARD_POST_NEW:
            post = event.object

            texto = post.get("text", "").strip().lower()
            user_id = post.get("from_id")
            topic_id = post.get("topic_id")

            if texto == "!c":
                responder_topico(
                    topic_id,
                    f"[id{user_id}|Você] foi citado(a)!"
                )

            elif texto == "!ajuda":
                responder_topico(
                    topic_id,
                    "Comandos disponíveis:\n\n!c - cita você\n!ajuda - mostra os comandos"
                )

            elif texto == "!regras":
                responder_topico(
                    topic_id,
                    "Regras da comunidade:\n\n1. Respeite os membros.\n2. Sem spam.\n3. Use os tópicos corretos."
                )

    except Exception as erro:
        print("Erro:", erro)
        time.sleep(5)
