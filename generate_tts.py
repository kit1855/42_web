import csv
import os
import torch
from TTS.api import TTS
import time

def generate_tts():
    input_csv = "merged_dialogue_ru.csv"
    voices_dir = "voices"
    output_audio_dir = "tts_output"
    
    if not os.path.exists(output_audio_dir):
        os.makedirs(output_audio_dir)

    # Загружаем XTTS модель (она скачается при первом запуске)
    print("Загрузка модели XTTS (это может занять время)...")
    tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to("cuda")

    with open(input_csv, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    print(f"Начинаем озвучку {len(rows)} реплик...")
    
    for i, row in enumerate(rows):
        speaker = row['speaker']
        text_ru = row['text_ru']
        
        # Пропускаем UNKNOWN или пустой текст
        if speaker == "UNKNOWN" or not text_ru.strip():
            continue

        speaker_wav = os.path.join(voices_dir, f"{speaker}.wav")
        
        # Если для спикера нет образца (например, он не попал в первую выборку)
        if not os.path.exists(speaker_wav):
            print(f"⚠️ Нет образца для {speaker}, пропускаем.")
            continue

        output_file = os.path.join(output_audio_dir, f"line_{i:04d}_{speaker}.wav")
        
        print(f"Озвучка {i+1}/{len(rows)}: {speaker}...")
        
        try:
            # Генерируем аудио
            tts.tts_to_file(
                text=text_ru,
                speaker_wav=speaker_wav,
                language="ru",
                file_path=output_file
            )
        except Exception as e:
            print(f"Ошибка при генерации {i}: {e}")
            
        # Небольшая пауза для охлаждения
        time.sleep(0.5)

    print(f"\nГотово! Файлы озвучки в папке '{output_audio_dir}'")

if __name__ == "__main__":
    generate_tts()
