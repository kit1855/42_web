import re
import csv

def parse_srt(srt_path):
    with open(srt_path, 'r', encoding='utf-8') as f:
        content = f.read()
    # Ищем блоки: номер, таймкод, текст
    blocks = re.findall(r'\d+\n(\d{2}:\d{2}:\d{2},\d{3}) --> (\d{2}:\d{2}:\d{2},\d{3})\n(.*?)(?=\n\d+\n|\Z)', content, re.DOTALL)
    
    subtitles = []
    for start_str, end_str, text in blocks:
        # Переводим таймкод в секунды
        start_sec = time_to_sec(start_str)
        end_sec = time_to_sec(end_str)
        # Убираем лишние теги из текста
        clean_text = re.sub(r'<[^>]+>', '', text).strip().replace('\n', ' ')
        subtitles.append({'start': start_sec, 'end': end_sec, 'text': clean_text})
    return subtitles

def time_to_sec(time_str):
    h, m, s = time_str.replace(',', '.').split(':')
    return int(h) * 3600 + int(m) * 60 + float(s)

def parse_rttm(rttm_path):
    segments = []
    with open(rttm_path, 'r') as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) >= 8 and parts[0] == "SPEAKER":
                start = float(parts[3])
                duration = float(parts[4])
                speaker = parts[7]
                segments.append({'start': start, 'end': start + duration, 'speaker': speaker})
    return segments

def find_speaker(subs_start, subs_end, rttm_segments):
    # Ищем спикера, чей интервал пересекается с текстовой репликой
    best_speaker = "UNKNOWN"
    max_overlap = 0
    for seg in rttm_segments:
        overlap_start = max(subs_start, seg['start'])
        overlap_end = min(subs_end, seg['end'])
        overlap = max(0, overlap_end - overlap_start)
        
        if overlap > max_overlap:
            max_overlap = overlap
            best_speaker = seg['speaker']
    return best_speaker

def main():
    print("Парсинг SRT...")
    subtitles = parse_srt("Devon Ke Dev Mahadev.e371.HD.srt")
    
    print("Парсинг RTTM...")
    rttm_segments = parse_rttm("diarization.rttm")
    
    print("Слияние данных...")
    results = []
    for sub in subtitles:
        speaker = find_speaker(sub['start'], sub['end'], rttm_segments)
        results.append({
            'start': f"{sub['start']:.2f}",
            'end': f"{sub['end']:.2f}",
            'speaker': speaker,
            'text': sub['text']
        })

    # Сохраняем в CSV
    with open("merged_dialogue.csv", 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['start', 'end', 'speaker', 'text'])
        writer.writeheader()
        writer.writerows(results)
        
    print(f"Готово! Обработано {len(results)} реплик. Результат в merged_dialogue.csv")

if __name__ == "__main__":
    main()
