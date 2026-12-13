import csv
import subprocess
import os

def extract_voice_samples():
    input_csv = "merged_dialogue_ru.csv"
    audio_file = "audio.wav"
    output_dir = "voices"
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Собираем уникальных спикеров и их первый таймкод
    speakers = {}
    with open(input_csv, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            speaker = row['speaker']
            if speaker not in speakers and speaker != "UNKNOWN":
                # Берем таймкод первой реплики
                speakers[speaker] = (float(row['start']), float(row['end']))

    print(f"Найдено спикеров: {len(speakers)}")
    
    for speaker, (start, end) in speakers.items():
        output_file = os.path.join(output_dir, f"{speaker}.wav")
        print(f"Вырезаем образец для {speaker} ({start:.2f}s - {end:.2f}s)...")
        
        # Команда ffmpeg для вырезания куска аудио
        # -ss время начала, -to время конца, -c copy (без перекодирования)
        cmd = [
            "ffmpeg", "-y", "-i", audio_file, 
            "-ss", str(start), "-to", str(end), 
            "-c", "copy", output_file
        ]
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
    print("Готово! Образцы голосов сохранены в папке 'voices'.")

if __name__ == "__main__":
    extract_voice_samples()
