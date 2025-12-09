from typing import Optional

class Phone:
    def __init__(self, brand: str, model: str, price: float, color: str, storage_gb: int, is_in_stock: bool) -> None:
        self.brand: str = brand
        self.model: str = model
        self.price: float = price
        self.color: str = color
        self.storage_gb: int = storage_gb
        self.is_in_stock: bool = is_in_stock
    
    def get_full_name(self) -> str:
        return f"{self.brand} {self.model}"
    
    def apply_discount(self, discount_percent: float) -> None:
        if 0 <= discount_percent <= 100:
            discount_amount = self.price * (discount_percent / 100)
            self.price -= discount_amount
            self.price = max(self.price, 0)
        else:
            print(f"Некорректный процент скидки: {discount_percent}%. Должен быть от 0 до 100.")
    
    def check_availability(self) -> str:
        return "В наличии" if self.is_in_stock else "Нет в наличии"
    
    def __str__(self) -> str:
        """
        Возвращает строковое представление объекта.
        """
        availability = "В наличии" if self.is_in_stock else "Нет в наличии"
        return (f"Телефон: {self.get_full_name()}\n"
                f"Цена: {self.price:.2f} руб.\n"
                f"Цвет: {self.color}\n"
                f"Память: {self.storage_gb} ГБ\n"
                f"Статус: {availability}")


def demonstrate_phone_class():
    """
    Демонстрация работы класса Phone.
    """
    print("=" * 50)
    print("ДЕМОНСТРАЦИЯ РАБОТЫ КЛАССА PHONE")
    print("=" * 50)
    
    phone1 = Phone("Apple", "iPhone 17 Pro", 99990.0, "Титановый синий", 256, True)
    phone2 = Phone("Samsung", "Galaxy S24 Ultra", 89990.0, "Черный титан", 512, True)
    phone3 = Phone("Google", "Pixel 8 Pro", 74990.0, "Фарфор", 128, False)
    phone4 = Phone("Xiaomi", "Redmi Note 13", 24990.0, "Лесной зеленый", 256, True)
    
    phones = [phone1, phone2, phone3, phone4]
    
    for i, phone in enumerate(phones, 1):
        print(f"\n{'='*30}")
        print(f"ТЕЛЕФОН #{i}")
        print('='*30)
        
        print(phone)
        
        # Демонстрация отдельных методов
        print(f"\nДополнительная информация:")
        print(f"Полное название: {phone.get_full_name()}")
        print(f"Проверка наличия: {phone.check_availability()}")
        
        # Скидки для некоторых телефонов
        if i == 2:
            print(f"\nПрименяем скидку 15% на {phone.get_full_name()}:")
            print(f"Цена до скидки: {phone.price:.2f} руб.")
            phone.apply_discount(15.0)
            print(f"Цена после скидки: {phone.price:.2f} руб.")
        
        if i == 4:
            print(f"\nПрименяем скидку 10% на {phone.get_full_name()}:")
            print(f"Цена до скидки: {phone.price:.2f} руб.")
            phone.apply_discount(10.0)
            print(f"Цена после скидки: {phone.price:.2f} руб.")
    
    print("\n" + "="*50)
    print("ДОПОЛНИТЕЛЬНЫЕ ТЕСТЫ МЕТОДОВ")
    print("="*50)
    
    # Дополнительные тесты методов
    test_phone = Phone("Test", "Model", 1000.0, "Black", 64, True)
    
    print(f"\nТест get_full_name(): {test_phone.get_full_name()}")
    
    print("\nТест apply_discount():")
    print(f"Начальная цена: {test_phone.price:.2f}")
    
    test_phone.apply_discount(20.0)
    print(f"После скидки 20%: {test_phone.price:.2f}")
    
    test_phone.apply_discount(50.0)
    print(f"После скидки 50%: {test_phone.price:.2f}")
    
    # Тест с некорректным процентом
    test_phone.apply_discount(150.0)
    
    # Тест метода check
    test_phone.is_in_stock = False
    print(f"\nТест check_availability(): {test_phone.check_availability()}")
    test_phone.is_in_stock = True
    print(f"Тест check_availability(): {test_phone.check_availability()}")


if __name__ == "__main__":
    demonstrate_phone_class()
