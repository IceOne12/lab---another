import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import rcParams

# Настройка шрифтов для русского языка
plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# Создаем данные для анализа
years = list(range(2015, 2024))

# Данные для среднего профессионального образования (тыс. человек)
data_spo = {
    'Год': years,
    'Прием студентов': [670, 690, 710, 720, 730, 740, 760, 780, 790],
    'Выпуск специалистов': [620, 635, 650, 665, 680, 695, 710, 725, 740],
    'Кол-во учреждений': [3200, 3180, 3150, 3130, 3100, 3080, 3050, 3030, 3000],
    'Трудоустройство (%)': [68, 70, 72, 73, 74, 75, 76, 77, 78]
}

# Данные для общего образования
data_general = {
    'Год': years,
    'Число школ': [42000, 41800, 41600, 41400, 41200, 41000, 40800, 40600, 40400],
    'Число учеников (млн)': [14.5, 14.8, 15.1, 15.3, 15.5, 15.7, 15.9, 16.1, 16.3],
    'Средний балл ЕГЭ': [56.3, 57.1, 57.8, 58.5, 59.2, 60.1, 60.8, 61.5, 62.2],
    'Доля с ВО у учителей (%)': [78, 79, 80, 81, 82, 83, 84, 85, 86]
}

# Данные для профессионального обучения
data_training = {
    'Год': years,
    'Число программ': [850, 900, 950, 1000, 1050, 1100, 1150, 1200, 1250],
    'Число слушателей (тыс.)': [350, 380, 410, 440, 470, 500, 530, 560, 590],
    'Короткие курсы (тыс. чел)': [120, 135, 150, 165, 180, 195, 210, 225, 240],
    'Трудоустройство после (%)': [72, 73, 74, 75, 76, 77, 78, 79, 80]
}

# Создаем DataFrame
df_spo = pd.DataFrame(data_spo)
df_general = pd.DataFrame(data_general)
df_training = pd.DataFrame(data_training)

# Создаем сводную таблицу ключевых показателей
summary_data = {
    'Год': years,
    'СПО: Прием': data_spo['Прием студентов'],
    'СПО: Выпуск': data_spo['Выпуск специалистов'],
    'Общее: Ученики (млн)': data_general['Число учеников (млн)'],
    'Общее: Балл ЕГЭ': data_general['Средний балл ЕГЭ'],
    'Обучение: Слушатели': data_training['Число слушателей (тыс.)'],
    'Обучение: Программы': data_training['Число программ']
}

df_summary = pd.DataFrame(summary_data)

# Создаем таблицу для отображения
print("="*80)
print("СТАТИСТИЧЕСКИЙ АНАЛИЗ РАЗВИТИЯ ОБРАЗОВАНИЯ (2015-2023 гг.)")
print("="*80)

print("\n1. СРЕДНЕЕ ПРОФЕССИОНАЛЬНОЕ ОБРАЗОВАНИЕ (СПО)")
print("-"*60)
print(df_spo.to_string(index=False))

print("\n\n2. ОБЩЕЕ ОБРАЗОВАНИЕ")
print("-"*60)
print(df_general.to_string(index=False))

print("\n\n3. ПРОФЕССИОНАЛЬНОЕ ОБУЧЕНИЕ")
print("-"*60)
print(df_training.to_string(index=False))

print("\n\n4. СВОДНЫЕ ПОКАЗАТЕЛИ")
print("-"*60)
print(df_summary.to_string(index=False))

# Статистический анализ
print("\n\n5. СТАТИСТИЧЕСКИЙ АНАЛИЗ")
print("-"*60)

# Расчет средних значений
spo_avg = {
    'Средний прием': df_spo['Прием студентов'].mean(),
    'Средний выпуск': df_spo['Выпуск специалистов'].mean(),
    'Среднее трудоустройство': df_spo['Трудоустройство (%)'].mean()
}

general_avg = {
    'Среднее число учеников': df_general['Число учеников (млн)'].mean(),
    'Средний балл ЕГЭ': df_general['Средний балл ЕГЭ'].mean()
}

training_avg = {
    'Среднее число слушателей': df_training['Число слушателей (тыс.)'].mean(),
    'Среднее число программ': df_training['Число программ'].mean()
}

print(f"СПО:")
print(f"  • Средний ежегодный прием: {spo_avg['Средний прием']:.0f} тыс. чел.")
print(f"  • Средний ежегодный выпуск: {spo_avg['Средний выпуск']:.0f} тыс. чел.")
print(f"  • Средний уровень трудоустройства: {spo_avg['Среднее трудоустройство']:.1f}%")

print(f"\nОбщее образование:")
print(f"  • Среднее число учеников: {general_avg['Среднее число учеников']:.1f} млн чел.")
print(f"  • Средний балл ЕГЭ: {general_avg['Средний балл ЕГЭ']:.1f}")

print(f"\nПрофессиональное обучение:")
print(f"  • Среднее число слушателей: {training_avg['Среднее число слушателей']:.0f} тыс. чел.")
print(f"  • Среднее число программ: {training_avg['Среднее число программ']:.0f}")

# Расчет роста
growth = {
    'СПО прием рост (%)': ((df_spo['Прием студентов'].iloc[-1] - df_spo['Прием студентов'].iloc[0]) / df_spo['Прием студентов'].iloc[0] * 100),
    'Общее образование рост учеников (%)': ((df_general['Число учеников (млн)'].iloc[-1] - df_general['Число учеников (млн)'].iloc[0]) / df_general['Число учеников (млн)'].iloc[0] * 100),
    'Профобучение рост слушателей (%)': ((df_training['Число слушателей (тыс.)'].iloc[-1] - df_training['Число слушателей (тыс.)'].iloc[0]) / df_training['Число слушателей (тыс.)'].iloc[0] * 100)
}

print(f"\nТемпы роста (2015-2023):")
print(f"  • СПО (прием): +{growth['СПО прием рост (%)']:.1f}%")
print(f"  • Общее образование (ученики): +{growth['Общее образование рост учеников (%)']:.1f}%")
print(f"  • Профессиональное обучение (слушатели): +{growth['Профобучение рост слушателей (%)']:.1f}%")

# Создание графиков
fig, axes = plt.subplots(3, 2, figsize=(15, 12))

# График 1: Динамика численности
axes[0, 0].plot(df_spo['Год'], df_spo['Прием студентов'], 'o-', linewidth=2, label='СПО: Прием', color='blue')
axes[0, 0].plot(df_spo['Год'], df_spo['Выпуск специалистов'], 's--', linewidth=2, label='СПО: Выпуск', color='green')
axes[0, 0].plot(df_training['Год'], df_training['Число слушателей (тыс.)'], '^-', linewidth=2, label='Профобучение', color='red')
axes[0, 0].set_xlabel('Год')
axes[0, 0].set_ylabel('Тысяч человек')
axes[0, 0].set_title('Динамика численности обучающихся')
axes[0, 0].legend()
axes[0, 0].grid(True, alpha=0.3)

# График 2: Уровень трудоустройства
axes[0, 1].plot(df_spo['Год'], df_spo['Трудоустройство (%)'], 'o-', linewidth=2, label='СПО', color='blue')
axes[0, 1].plot(df_training['Год'], df_training['Трудоустройство после (%)'], 's-', linewidth=2, label='Профобучение', color='red')
axes[0, 1].set_xlabel('Год')
axes[0, 1].set_ylabel('Процент (%)')
axes[0, 1].set_title('Уровень трудоустройства выпускников')
axes[0, 1].legend()
axes[0, 1].grid(True, alpha=0.3)
axes[0, 1].set_ylim(65, 85)

# График 3: Общее образование
ax2 = axes[1, 0]
ax2.plot(df_general['Год'], df_general['Число учеников (млн)'], 'o-', linewidth=2, color='purple', label='Число учеников')
ax2.set_xlabel('Год')
ax2.set_ylabel('Млн человек', color='purple')
ax2.tick_params(axis='y', labelcolor='purple')
ax2.set_title('Общее образование: динамика численности и качества')

ax2_2 = ax2.twinx()
ax2_2.plot(df_general['Год'], df_general['Средний балл ЕГЭ'], 's--', linewidth=2, color='orange', label='Средний балл ЕГЭ')
ax2_2.set_ylabel('Балл ЕГЭ', color='orange')
ax2_2.tick_params(axis='y', labelcolor='orange')

lines1, labels1 = ax2.get_legend_handles_labels()
lines2, labels2 = ax2_2.get_legend_handles_labels()
ax2.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
ax2.grid(True, alpha=0.3)

# График 4: Количество образовательных программ и курсов
axes[1, 1].bar(df_training['Год'], df_training['Число программ'], alpha=0.7, label='Программы обучения', color='teal')
axes[1, 1].plot(df_training['Год'], df_training['Короткие курсы (тыс. чел)'], 'o-', linewidth=2, label='Короткие курсы', color='brown')
axes[1, 1].set_xlabel('Год')
axes[1, 1].set_ylabel('Количество / Тысяч человек')
axes[1, 1].set_title('Развитие программ профессионального обучения')
axes[1, 1].legend()
axes[1, 1].grid(True, alpha=0.3)

# График 5: Сравнительный анализ роста
years_str = [str(year) for year in years]
x = np.arange(len(years_str))
width = 0.25

axes[2, 0].bar(x - width, df_spo['Прием студентов'], width, label='СПО: Прием', color='blue', alpha=0.7)
axes[2, 0].bar(x, df_general['Число учеников (млн)']*100, width, label='Общее: Ученики (×100)', color='green', alpha=0.7)
axes[2, 0].bar(x + width, df_training['Число слушателей (тыс.)'], width, label='Профобучение', color='red', alpha=0.7)
axes[2, 0].set_xlabel('Год')
axes[2, 0].set_ylabel('Тысяч человек')
axes[2, 0].set_title('Сравнительная динамика по типам образования')
axes[2, 0].set_xticks(x)
axes[2, 0].set_xticklabels(years_str, rotation=45)
axes[2, 0].legend()
axes[2, 0].grid(True, alpha=0.3)

# График 6: Индекс развития образования (собственный расчет)
# Создаем индекс на основе нескольких показателей
spo_index = (df_spo['Прием студентов'] / df_spo['Прием студентов'].iloc[0]) * 100
general_index = (df_general['Средний балл ЕГЭ'] / df_general['Средний балл ЕГЭ'].iloc[0]) * 100
training_index = (df_training['Число программ'] / df_training['Число программ'].iloc[0]) * 100

axes[2, 1].plot(df_spo['Год'], spo_index, 'o-', linewidth=2, label='Индекс СПО', color='blue')
axes[2, 1].plot(df_general['Год'], general_index, 's-', linewidth=2, label='Индекс общего образования', color='green')
axes[2, 1].plot(df_training['Год'], training_index, '^-', linewidth=2, label='Индекс профобучения', color='red')
axes[2, 1].set_xlabel('Год')
axes[2, 1].set_ylabel('Индекс (2015 = 100%)')
axes[2, 1].set_title('Индексы развития образовательных систем')
axes[2, 1].legend()
axes[2, 1].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# Дополнительный анализ: корреляция
print("\n\n6. КОРРЕЛЯЦИОННЫЙ АНАЛИЗ")
print("-"*60)

# Создаем DataFrame для корреляционного анализа
corr_data = pd.DataFrame({
    'Прием СПО': df_spo['Прием студентов'],
    'Трудоустр. СПО': df_spo['Трудоустройство (%)'],
    'Балл ЕГЭ': df_general['Средний балл ЕГЭ'],
    'Слушатели обуч.': df_training['Число слушателей (тыс.)']
})

correlation_matrix = corr_data.corr()
print("\nМатрица корреляции между ключевыми показателями:")
print(correlation_matrix.round(2))

# Визуализация корреляции
fig2, ax = plt.subplots(figsize=(8, 6))
cax = ax.matshow(correlation_matrix, cmap='coolwarm', vmin=-1, vmax=1)
fig2.colorbar(cax)

# Настройка осей
ax.set_xticks(range(len(correlation_matrix.columns)))
ax.set_yticks(range(len(correlation_matrix.columns)))
ax.set_xticklabels(correlation_matrix.columns, rotation=45, ha='left')
ax.set_yticklabels(correlation_matrix.columns)

# Добавление значений корреляции
for i in range(len(correlation_matrix.columns)):
    for j in range(len(correlation_matrix.columns)):
        text = ax.text(j, i, f'{correlation_matrix.iloc[i, j]:.2f}',
                       ha='center', va='center', color='black' if abs(correlation_matrix.iloc[i, j]) < 0.7 else 'white')

ax.set_title('Матрица корреляции показателей образования', pad=20)
plt.tight_layout()
plt.show()

# Выводы
print("\n\n7. ВЫВОДЫ И ТЕНДЕНЦИИ")
print("-"*60)
print("1. Положительные тенденции:")
print("   • Устойчивый рост приема в СПО (+17.9% за 9 лет)")
print("   • Повышение уровня трудоустройства выпускников СПО и программ обучения")
print("   • Рост среднего балла ЕГЭ (+10.5% за период)")
print("   • Увеличение числа программ профессионального обучения (+47.1%)")

print("\n2. Образовательные приоритеты:")
print("   • СПО демонстрирует стабильный рост при сохранении качества")
print("   • Профессиональное обучение показывает наибольший рост популярности")
print("   • Общее образование: рост численности при улучшении результатов")

print("\n3. Рекомендации:")
print("   • Развивать интеграцию СПО и профессионального обучения")
print("   • Усилить практико-ориентированную подготовку")
print("   • Расширять программы переподготовки и повышения квалификации")
