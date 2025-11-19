import pandas as pd
import os

def read_excel(file_path):

    try:
        if not os.path.isfile(file_path):
            raise FileNotFoundError(f"Файл не найден: {file_path}")

        df = pd.read_excel(
            io=file_path,
            engine="openpyxl"
        )

        print(f"Загружено {df.shape[0]} строк, {df.shape[1]} столбцов.")

        csv_data = df.to_csv(index=False)

        return csv_data

    except Exception as e:
        print(f"Ошибка при загрузке Excel: {type(e).__name__}")

