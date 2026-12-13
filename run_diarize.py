from diarize import diarize

# Путь к извлеченному аудио
audio_path = r"D:\trans\audio.wav"

print("Запускаем диаризацию (это может занять несколько минут)...")
# Запускаем анализ
result = diarize(audio_path)

print(f"\nНайдено спикеров: {result.num_speakers}")
print(f"Всего сегментов речи: {len(result.segments)}\n")

# Выводим первые 20 сегментов, чтобы посмотреть, как это выглядит
print("--- Первые 20 реплик ---")
for seg in result.segments[:20]:
    print(f"[{seg.start:.2f}s - {seg.end:.2f}s] Говорит: {seg.speaker}")

# Сохраняем результат в файл, чтобы потом использовать в скрипте
result.to_rttm(r"D:\trans\diarization.rttm")
print("\nРезультат сохранен в D:\\trans\\diarization.rttm")
