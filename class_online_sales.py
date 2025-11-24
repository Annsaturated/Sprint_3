import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items  
    

    def add_item_to_cheque(self, name):
        try:
            if len(name) == 0 or len(name) > 40:
                raise ValueError("Нельзя добавить товар, если в его названии нет символов или их больше 40")        
            if name not in self.__item_price:
                raise NameError("Позиция отсутствует в товарном справочнике")
            else:
                self.__name_items.append(name)
                self.__number_items += 1
        except ValueError as e:
            print (e)


    def delete_item_from_check(self, name):
        try:
            if name not in self.__name_items:
                raise NameError ("Позиция отсутствует в чеке")
            else:
                self.__name_items.remove(name)
                self.__number_items -= 1
        except ValueError as e:
            print (e)
    

    def check_amount(self):
        total = []
        for i in self.__name_items:
            if i in self.__item_price:
                total.append(self.__item_price[i])
        
        total_sum = sum(total)
        
        if len(self.__name_items) > 10:
            return total_sum * 0.9  # 100% - 10% = 90% = 0.9
        else:
            return total_sum


    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []

        # товары с налоговой ставкой 20%
        for i in self.__name_items:
            if i in self.__tax_rate and self.__tax_rate[i] == 20:
                twenty_percent_tax.append(i)
        
        # рассчитываем сумму цен для этих товаров
        for i in twenty_percent_tax:
            if i in self.__item_price:
                total.append(self.__item_price[i])
        
        # применяем скидку, если общее количество товаров в чеке больше 10
        if len(self.__name_items) > 10:
            total_sum = sum(total) * 0.9  # Применяем скидку 10%
        else:
            total_sum = sum(total)
        
        # сумма * 0.2
        nds = total_sum * 0.2
        return nds


    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        
        # товары с налоговой ставкой 10%
        for i in self.__name_items:
            if i in self.__tax_rate and self.__tax_rate[i] == 10:
                ten_percent_tax.append(i)
        
        # рассчитываем сумму цен для этих товаров
        for i in ten_percent_tax:
            if i in self.__item_price:
                total.append(self.__item_price[i])
        
        # применяем скидку, если общее количество товаров в чеке больше 10
        if len(self.__name_items) > 10:
            total_sum = sum(total) * 0.9  # Применяем скидку 10%
        else:
            total_sum = sum(total)
        
        # сумма * 0.1
        nds = total_sum * 0.1
        return nds


    def total_tax(self):
        # сумма товаров со ставкой 20% и со ставкой 10%
        total_nds = self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()
        return total_nds


    @staticmethod
    def get_telephone_number(telephone_number):
        telephone_str = str(telephone_number)
    # проверяем, что строка состоит только из цифр
        if not telephone_str.isdigit():
            raise ValueError("Необходимо ввести цифры")
        if len(telephone_str) == 10:
            return f"+7{telephone_str}"
        elif len(telephone_str) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        
        
    #метод добавлен в класс
    @staticmethod
    def get_date_and_time():
        date_and_time = []
        now = datetime.datetime.now()
        date = [
            ['часы', lambda x: x.hour],
            ['минуты', lambda x: x.minute],
            ['день', lambda x: x.day],
            ['месяц', lambda x: x.month],
            ['год', lambda x: x.year]
        ]
    
        for item in date:
            name = item[0]
            value = item[1](now)  # вызываем лямбда-функцию с параметром now
            date_and_time.append(f'{name}: {value}')
    
        return date_and_time