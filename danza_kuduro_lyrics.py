"""
Danza Kuduro - Don Omar ft. Lucenzo
Lyrics with exact timestamps that sync with the song
"""

import time

# LRC format lyrics with timestamps (synced with the actual song)
lrc_lyrics = """[00:52.17]La mano arriba
[00:54.03]Cintura sola
[00:55.90]Da media vuelta
[00:57.76]Danza Kuduro
[00:59.62]No te canse' ahora
[01:01.48]Que esto solo empieza
[01:03.34]Mueve la cabeza
[01:05.20]Danza Kuduro
[01:07.06]La mano arriba
[01:08.92]Cintura sola
[01:10.78]Da media vuelta
[01:12.64]Danza Kuduro
[01:14.50]No te canse' ahora
[01:16.35]Que esto solo empieza
[01:18.21]Mueve la cabeza
[01:19.81]Danza Kuduro
[01:21.40]¿Quién puede domar la fuerza del mal que se mete por tus venas? (oh)
[01:25.14]Lo caliente del sol que se te metió y no te deja quieta, nena
[01:28.86]¿Quién puede parar eso que, al bailar, descontrola tus caderas?
[01:32.31]Y ese fuego que quema por dentro y lento, te convierte en fiera
[01:36.56]Con la mano arriba
[01:38.42]Cintura sola
[01:40.28]Da media vuelta
[01:42.14]Y sacude duro
[01:44.00]No te quite' ahora
[01:45.59]Que esto solo empieza
[01:47.72]Mueve la cabeza
[01:49.57]Y sacude duro
[01:51.43]La mano arriba
[01:53.03]Cintura sola
[01:54.90]Da media vuelta
[01:56.76]Danza Kuduro
[01:58.62]No te canse' ahora
[02:00.48]Que esto solo empieza
[02:02.34]Mueve la cabeza
[02:04.46]Oi, oi, oi, oi-oi, oi, oi
[02:08.18]Ven a bailar kuduro, vamos danzar kuduro
[02:11.92]Oi, oi, oi, oi-oi, oi, oi
[02:15.38]Esa morena de allí quiere bailar kuduro
[02:19.35]Oi, oi, oi
[02:20.95]La mano arriba
[02:22.81]Cintura sola
[02:24.40]Da media vuelta
[02:26.26]Danza Kuduro
[02:28.12]No te canse' ahora
[02:30.26]Que esto solo empieza
[02:32.12]Mueve la cabeza
[02:33.98]Danza Kuduro
[02:35.57]La mano arriba
[02:37.44]Cintura sola
[02:39.29]Da media vuelta
[02:41.15]Danza Kuduro
[02:43.01]No te canse' ahora
[02:44.87]Que esto solo empieza
[02:46.73]Mueve la cabeza
[02:48.33]Danza Kuduro
[02:49.93]¿Quién puede domar la fuerza del mal que se mete por tus venas? (oh)
[02:53.65]Lo caliente del sol que se te metió y no te deja quieta, nena
[02:57.37]¿Quién puede parar eso que, al bailar, descontrola tus caderas?
[03:00.82]Y ese fuego que quema por dentro y lento
[03:03.49]Oi, oi, oi, oi-oi, oi, oi
[03:07.22]Ven a bailar kuduro, vamos danzar kuduro
[03:10.93]Oi, oi, oi, oi-oi, oi, oi
[03:14.65]Esa morena de allá quiere bailar kuduro
[03:18.38]Oi, oi, oi
[03:19.97]...
[03:21.83]La mano arriba
[03:23.69]Cintura sola
[03:25.54]Da media vuelta
[03:27.40]Danza Kuduro
[03:29.26]No te canse' ahora
[03:31.12]Que esto solo empieza
[03:32.98]Mueve la cabeza
[03:34.84]Danza Kuduro
[03:36.44]La mano arriba
[03:38.29]Cintura sola
[03:40.15]Da media vuelta
[03:42.02]Danza Kuduro
[03:43.87]No te canse' ahora
[03:45.74]Que esto solo empieza
[03:47.59]Mueve la cabeza
[03:49.19]Danza Kuduro"""

def parse_lrc(lyrics_text):
    """Parse LRC format and return list of (timestamp in seconds, line) tuples"""
    parsed = []
    for line in lyrics_text.strip().split('\n'):
        if '[' in line:
            # Extract timestamp and text
            timestamp_str = line[line.index('[')+1:line.index(']')]
            text = line[line.index(']')+1:].strip()
            if text and text != "...":
                # Convert timestamp to seconds
                parts = timestamp_str.split(':')
                minutes = float(parts[0])
                seconds = float(parts[1])
                total_seconds = minutes * 60 + seconds
                parsed.append((total_seconds, text))
    # Sort by timestamp
    parsed.sort(key=lambda x: x[0])
    return parsed

def print_lyrics_in_real_time():
    """Print lyrics in real-time with correct delays like the actual song"""
    lyrics = parse_lrc(lrc_lyrics)
    
    print("=" * 60)
    print("DANZA KUDURO - Don Omar ft. Lucenzo")
    print("=" * 60)
    print()
    print("Starting... (lyrics will sync with the song)")
    print("-" * 60)
    
    # Calculate initial delay to start at 00:52.17
    start_delay = lyrics[0][0]
    if start_delay > 0:
        print(f"Waiting {start_delay:.2f} seconds for intro...")
        time.sleep(start_delay)
    
    # Print each line with appropriate delay
    for i, (timestamp, line) in enumerate(lyrics):
        print(line)
        # Calculate delay to next line
        if i < len(lyrics) - 1:
            next_timestamp = lyrics[i + 1][0]
            delay = next_timestamp - timestamp
            if delay > 0:
                time.sleep(delay)
    
    print("-" * 60)
    print("Song finished!")

if __name__ == "__main__":
    print_lyrics_in_real_time()