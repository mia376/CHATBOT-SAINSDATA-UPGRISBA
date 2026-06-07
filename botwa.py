import requests
import time

# GREEN API
idInstance = "7107644574"
apiTokenInstance = "1c36998da37042a08aa865012ae748155ca36e76dc0e496db9"

base = f"https://7107.api.greenapi.com/waInstance{idInstance}"


def send_message(chat_id, text):
    url = f"{base}/sendMessage/{apiTokenInstance}"

    payload = {
        "chatId": chat_id,
        "message": text
    }

    requests.post(url, json=payload)


def get_notification():
    url = f"{base}/receiveNotification/{apiTokenInstance}"
    response = requests.get(url)

    try:
        return response.json()
    except:
        return None


def delete_notification(receipt_id):
    url = f"{base}/deleteNotification/{apiTokenInstance}/{receipt_id}"
    requests.delete(url)


print("BOT AKTIF...")

while True:
    try:
        data = get_notification()

        if data:
            print("DATA:", data)

            receipt_id = data.get("receiptId")
            body = data.get("body", {})

            # Hanya proses pesan masuk
            if body.get("typeWebhook") == "incomingMessageReceived":

                sender = body["senderData"]["chatId"]

                msg = (
                    body.get("messageData", {})
                    .get("textMessageData", {})
                    .get("textMessage", "")
                )

                print("PESAN:", msg)

                if "halo" in msg.lower():
                    reply = "Halo 👋 Selamat datang di Chatbot Program Studi Sains Data UPGRISBA."
                else:
                    reply = "Terima kasih. Silakan ketik pertanyaan tentang Program Studi Sains Data."

                send_message(sender, reply)

            # Hapus notifikasi setelah diproses
            if receipt_id:
                delete_notification(receipt_id)

    except Exception as e:
        print("ERROR:", e)

    time.sleep(3)