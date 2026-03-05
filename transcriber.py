import logging

from faster_whisper import WhisperModel

logger = logging.getLogger(__name__)

# Loaded once at startup — tiny model runs on CPU with int8 quantisation (~75 MB).
# Swap "tiny" for "base" if you want slightly better accuracy (costs more RAM).
_model = WhisperModel("tiny", device="cpu", compute_type="int8")


def transcribe_audio(audio_path: str) -> str:
    """
    Transcribe an audio file and return the text.
    Returns an empty string on failure.
    """
    try:
        segments, info = _model.transcribe(audio_path, beam_size=5)
        text = " ".join(seg.text for seg in segments).strip()
        logger.info("Transcribed (%s, %.1fs): %s", info.language, info.duration, text)
        return text
    except Exception as exc:
        logger.error("Transcription failed: %s", exc)
        return ""
