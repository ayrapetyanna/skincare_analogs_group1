import pandas as pd
from main.models import Product

def import_data_from_excel():
    df = pd.read_excel('main/data.xlsx')

    for _, row in df.iterrows():
        Product.objects.create(
            foreign_product=row['Заграничный продукт'],
            domestic_analog=row['Отечественный аналог'],
            product_type=row['Тип продукта'],
            properties=row['Свойства'],
            similar_components=row['Схожие компоненты']
        )

