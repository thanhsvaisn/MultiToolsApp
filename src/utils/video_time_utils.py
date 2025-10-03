def microseconds_to_time(microseconds, include_milliseconds=True):
    total_seconds = microseconds // 1000000
    milliseconds = (microseconds % 1000000) // 1000
    remaining_microseconds = microseconds % 1000
    
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    
    if hours > 0:
        time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    else:
        time_str = f"{minutes:02d}:{seconds:02d}"
    
    if include_milliseconds and milliseconds > 0:
        time_str += f".{milliseconds:03d}"
    
    return time_str

def time_to_microseconds(time_str):
    parts = time_str.replace(',', '.').split(':')
    
    if len(parts) == 3:  # HH:MM:SS[.mmm]
        hours = int(parts[0])
        minutes = int(parts[1])
        seconds_part = parts[2]
    elif len(parts) == 2:  # MM:SS[.mmm]
        hours = 0
        minutes = int(parts[0])
        seconds_part = parts[1]
    elif len(parts) == 1:  # SS[.mmm]
        hours = 0
        minutes = 0
        seconds_part = parts[0]
    else:
        raise ValueError("Định dạng thời gian không hợp lệ")
    
    if '.' in seconds_part:
        seconds, milliseconds = map(int, seconds_part.split('.'))
        if milliseconds < 100:
            milliseconds *= 10
    else:
        seconds = int(seconds_part)
        milliseconds = 0
    total_microseconds = (
        hours * 3600 * 1000000 + 
        minutes * 60 * 1000000 + 
        seconds * 1000000 + 
        milliseconds * 1000
    )
    
    return total_microseconds
