import csv
import json
import requests
import time

def translate_text(text, speaker):
    # Промпт для перевода
    prompt = (
        f"Ты — профессиональный переводчик. Переведи следующий текст на русский язык. "
        f"Это реплика персонажа из индийского сериала. "
        f"Текст может быть на английском, хинди или их смеси. Переведи всё на литературный русский. "
        f"Если в тексте есть имена собственные (например, Shiva, Ganesha), оставь их в общепринятой русской транслитерации (Шива, Ганеша). "
        f"Не добавляй ничего от себя, просто переведи. Текст:\n\n{text}"
    )
    
    payload = {
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.1, # Низкая температура для стабильного перевода
        "max_tokens": 500
    }
    
    try:
        response = requests.post("http://127.0.0.1:8080/v1/chat/completions", json=payload, timeout=120)
        response.raise_for_status()
        result = response.json()
        return result['choices'][0]['message']['content'].strip()
    except Exception as e:
        print(f"Ошибка при переводе (Спикер {speaker}): {e}")
        return text # Возвращаем оригинал в случае ошибки

def main():
    input_file = "merged_dialogue.csv"
    output_file = "merged_dialogue_ru.csv"
    
    # Читаем исходный файл
    with open(input_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    
    print(f"Начинаем перевод {len(rows)} реплик...")
    
    translated_rows = []
    for i, row in enumerate(rows):
        print(f"Перевод {i+1}/{len(rows)} (Спикер: {row['speaker']})...")
        
        translated_text = translate_text(row['text'], row['speaker'])
        row['text_ru'] = translated_text # Добавляем колонку с переводом
        translated_rows.append(row)
        
        # Небольшая пауза, чтобы не перегружать сервер
        time.sleep(0.5)
    
    # Сохраняем результат
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        fieldnames = ['start', 'end', 'speaker', 'text', 'text_ru']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(translated_rows)
        
    print(f"\nГотово! Результат сохранен в {output_file}")

if __name__ == "__main__":
    main()
