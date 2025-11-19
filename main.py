import re
import window as wd
from model_init import init_model
from gigachat import GigaChat


def answer():

    # Достаю датасет по excel, модельку и запрос пользователя
    df = wd.input_excel()
    model = init_model()
    req = wd.get_request()

    # system_prompt = f"""Ты умный помощник для студентов компьютерных технологий, разговаривающий на русском языке.
    #     Составь ответ на основе следующих данных, это столбец: {col} и данные из него:
    #     {context}
    #
    #     Ответь на вопрос, который задаёт пользователь, исходя из полученных данных. Опирайся только на информацию из датасета.
    #     Ответ должен быть без спец слов и похожим на человеческий.
    #     """

    system_prompt = f"""Ты умный помощник для студентов компьютерных технологий, разговаривающий на русском языке.
            Составь ответ на основе следующих данных, опирайся только на них:
            {df[:10]}
            \nВопрос: {req} 
            \nОтвет должен быть без спец слов и похожим на человеческий. Ответь коротко и по делу, чтобы студент понял.
            """

    output = model(
        prompt=f"{system_prompt}\nВопрос: {req}\nОтвет:",
        max_tokens=256,
        temperature=0.7,
        stop=["\n\n", "</s>", "[INST]"]
    )

    text = output["choices"][0]["text"]

    match = re.search(r"(.+[.!?])", text, flags=re.S)
    if match:
        text = match.group(1)

    return text

    # # Укажите ключ авторизации, полученный в личном кабинете, в интерфейсе проекта GigaChat API
    # with GigaChat(credentials="", verify_ssl_certs=False) as giga:
    #     response = giga.chat(system_prompt)
    #
    # return response.choices[0].message.content



print(answer())