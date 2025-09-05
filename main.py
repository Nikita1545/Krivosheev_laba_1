import pandas as pd

# 1. Загрузка данных
df = pd.read_csv('ncr_ride_bookings.csv')

# Шаг 1: Загрузка и первичный осмотр данных
print("=" * 80)
print("ШАГ 1: ЗАГРУЗКА И ПЕРВИЧНЫЙ ОСМОТР ДАННЫХ")
print("=" * 80)

# 2. Вывод первых 5 строк
print("Первые 5 строк датасета:")
print(df.head())
print("\n" + "="*80 + "\n")

# 3. Вывод общей информации о датасете
print("Общая информация о датасете:")
print(df.info())
print("\n" + "="*80 + "\n")

# 4. Вывод статистического описания числовых столбцов
print("Статистическое описание числовых столбцов:")
print(df.describe())
print("\n" + "="*80 + "\n")

# 5. Определение количества строк и столбцов
print(f"Количество строк и столбцов в датасете: {df.shape}")
print(f"Количество строк: {df.shape[0]}")
print(f"Количество столбцов: {df.shape[1]}")

# Шаг 3: Выборка и фильтрация данных
print("\n" + "=" * 80)
print("ШАГ 3: ВЫБОРКА И ФИЛЬТРАЦИЯ ДАННЫХ")
print("=" * 80)

print("Доступные столбцы в датасете:")
print(df.columns.tolist())
print("\n" + "-" * 40)

if 'Date' in df.columns and 'Time' in df.columns:
    df['booking_datetime'] = pd.to_datetime(df['Date'] + ' ' + df['Time'])
    print("Столбец booking_datetime создан успешно")
else:
    print("Столбцы Date и/или Time не найдены в датасете")

# 1. Выборка определенных столбцов
print("\n1. Столбцы Booking ID, booking_datetime, Booking Status, Vehicle Type, Payment Method:")
try:
    selected_columns = df[['Booking ID', 'booking_datetime', 'Booking Status', 'Vehicle Type', 'Payment Method']]
    print(selected_columns.head())
except KeyError as e:
    print(f"Ошибка: отсутствует столбец {e}")
print("\n" + "-" * 40)

# 2. Фильтрация бронирований с статусом "Cancelled by Driver"
print("\n2. Бронирования со статусом 'Cancelled by Driver':")
try:
    cancelled_by_driver = df[df['Booking Status'] == 'Cancelled by Driver']
    print(cancelled_by_driver)
    print(f"Количество: {len(cancelled_by_driver)}")
except KeyError:
    print("Столбец 'Booking Status' не найден в датасете")
print("\n" + "-" * 40)

# 3. Фильтрация бронирований с Vehicle Type "Auto" и Booking Value > 500
print("\n3. Бронирования с Vehicle Type 'Auto' и Booking Value > 500:")
try:
    auto_high_value = df[(df['Vehicle Type'] == 'Auto') & (df['Booking Value'] > 500)]
    print(auto_high_value)
    print(f"Количество: {len(auto_high_value)}")
except KeyError as e:
    print(f"Ошибка: отсутствует столбец {e}")
print("\n" + "-" * 40)

# 4. Фильтрация бронирований за март 2024 года
print("\n4. Бронирования за март 2024 года:")
try:
    march_2024 = df[(df['booking_datetime'] >= '2024-03-01') & (df['booking_datetime'] <= '2024-03-31')]
    print(march_2024)
    print(f"Количество: {len(march_2024)}")
except KeyError:
    print("Столбец 'booking_datetime' не найден в датасете")

print("\n" + "=" * 80)
print("ДОПОЛНИТЕЛЬНАЯ ИНФОРМАЦИЯ:")
print("=" * 80)

# Дополнительная информация о данных
try:
    print("\nУникальные статусы бронирований:")
    print(df['Booking Status'].value_counts())
except KeyError:
    print("Столбец 'Booking Status' не найден")

try:
    print("\nУникальные типы транспортных средств:")
    print(df['Vehicle Type'].value_counts())
except KeyError:
    print("Столбец 'Vehicle Type' не найден")

try:
    print("\nУникальные методы оплаты:")
    print(df['Payment Method'].value_counts())
except KeyError:
    print("Столбец 'Payment Method' не найден")

# Информация о пропущенных значениях
print("\n" + "=" * 80)
print("ИНФОРМАЦИЯ О ПРОПУЩЕННЫХ ЗНАЧЕНИЯХ:")
print("=" * 80)
print(df.isnull().sum())