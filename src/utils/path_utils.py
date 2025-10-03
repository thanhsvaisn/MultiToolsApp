from pathlib import Path
from typing import List

def list_video_files(folder: Path) -> List[str]:
    exts = {".mp4", ".mov", ".mkv", ".avi", ".webm", ".m4v", ".wmv"}
    return [str(p) for p in folder.glob("**/*") if p.suffix.lower() in exts and p.is_file()]

def list_audio_files(folder: Path) -> List[str]:
    exts = {".mp3", ".wav", ".ogg", ".m4a", ".flac", ".aac"}
    return [str(p) for p in folder.glob("**/*") if p.suffix.lower() in exts and p.is_file()]

def is_valid_video_file(path: str) -> bool:
    video_exts = {".mp4", ".mov", ".mkv", ".avi", ".webm", ".m4v", ".wmv"}
    return Path(path).suffix.lower() in video_exts

def is_valid_audio_file(path: str) -> bool:
    audio_exts = {".mp3", ".wav", ".ogg", ".m4a", ".flac", ".aac"}
    return Path(path).suffix.lower() in audio_exts