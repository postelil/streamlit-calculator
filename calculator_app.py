import streamlit as st

# Устанавливаем заголовок приложения
st.title("Простейший Онлайн-Калькулятор")
st.write("Введите два числа и выберите операцию.")

# Создаем поля для ввода чисел
number1 = st.number_input("Первое число:", value=0.0)
number2 = st.number_input("Второе число:", value=0.0)

# Создаем выпадающий список для выбора операции
operation = st.selectbox("Выберите операцию:", ("Сложение (+)", "Вычитание (-)", "Умножение (*)", "Деление (/)"))

result = 0.0
# Выполняем вычисления
if st.button("Вычислить"):
    if operation == "Сложение (+)":
        result = number1 + number2
    elif operation == "Вычитание (-)":
        result = number1 - number2
    elif operation == "Умножение (*)":
        result = number1 * number2
    elif operation == "Деление (/)":
        # Проверяем деление на ноль
        if number2 != 0:
            result = number1 / number2
        else:
            st.error("Ошибка: Деление на ноль!")
            result = "Невозможно"

    # Выводим результат
    if result != "Невозможно":
        st.success(f"Результат: **{result}**")