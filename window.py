import parser as prs


# Считывание данных через поле ввода
def input_excel():
    file_path = '../Project1/data/data_ru.xlsx'
    return prs.read_excel(file_path)


# Функции можешь переназвать
def get_request():
    request = 'Как коррелируют столбцы Часы_сна и Уровень_мотивации?'
    return request
