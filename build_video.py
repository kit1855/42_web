import csv
import os
import subprocess
import json

def build_final_video():
    video_input = "Devon Ke Dev Mahadev.e371.HD.mp4"
    audio_dir = "tts_output"
    csv_file = "merged_dialogue_ru.csv"
    final_video = "Devon_Ke_Dev_Mahadev_RUS.mp4"

    print("Чтение таймкодов...")
    # Создаем папку для временных аудиофайлов
    temp_dir = "temp_audio"
    if not os.path.exists(temp_dir):
        os.makedirs(temp_dir)

    # Читаем CSV и подготавливаем данные
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Список для хранения путей к аудиофайлам и их временных позиций
    audio_clips = []

    for i, row in enumerate(rows):
        speaker = row['speaker']
        start_time = float(row['start'])
        
        # Файл, который мы сгенерировали
        tts_file = os.path.join(audio_dir, f"line_{i:04d}_{speaker}.wav")
        
        if os.path.exists(tts_file):
            audio_clips.append((tts_file, start_time))

    if not audio_clips:
        print("Не найдено ни одного озвученного файла. Проверьте папку tts_output.")
        return

    print(f"Найдено {len(audio_clips)} озвученных реплик. Начинаем наложение...")

    # Формируем команду ffmpeg для сложного микширования
    # 1. Входной видеофайл (0)
    # 2. Все аудиофайлы (от 1 до N)
    cmd = ["ffmpeg", "-y", "-i", video_input]
    
    for audio_file, _ in audio_clips:
        cmd.extend(["-i", audio_file])

    # Строим фильтр для задержки каждого аудиофайла на нужное время
    filter_complex = ""
    for idx, (audio_file, start_time) in enumerate(audio_clips):
        # idx + 1, потому что 0 - это видео
        # adelay принимает миллисекунды
        delay_ms = int(start_time * 1000)
        filter_complex += f"[{idx+1}:a]adelay={delay_ms}|{delay_ms}[a{idx}];"
    
    # Микшируем все аудиодорожки в одну
    # Количество аудиофайлов = len(audio_clips)
    inputs = "".join([f"[a{i}]" for i in range(len(audio_clips))])
    filter_complex += f"{inputs}amix=inputs={len(audio_clips)}:duration=longest:dropout_transition=0[outa]"

    cmd.extend([
        "-filter_complex", filter_complex,
        "-map", "0:v",      # Берем видео из первого входного файла
        "-map", "[outa]",   # Берем наш микшированный звук
        "-c:v", "copy",     # Видео копируем без перекодирования (быстро)
        "-c:a", "aac",      # Аудио кодируем в AAC (стандарт для MP4)
        "-b:a", "192k",     # Битрейт аудио
        "-shortest",        # Обрезать по самому короткому потоку (видео)
        final_video
    ])

    print("Запуск ffmpeg (это может занять несколько минут)...")
    # Выводим команду, чтобы видеть прогресс
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
    
    for line in process.stdout:
        if "frame=" in line or "time=" in line:
            print(line.strip(), end='\r')

    process.wait()
    
    if process.returncode == 0:
        print(f"\nГотово! Видео сохранено как: {final_video}")
    else:
        print("\nПроизошла ошибка при сборке видео.")

if __name__ == "__main__":
    build_final_video()
