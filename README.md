# JARVIS Voice Service

Tiny free text-to-speech service for the public JARVIS app (jarvis-l502.onrender.com).
Uses Microsoft Edge neural voices via edge-tts — no API key.

- GET /health — status + voice list
- POST /tts — JSON {text, voice, rate, pitch} → MP3. Voices: osman, yasmin (ms-MY), ryan, sonia, libby (en-GB), guy, aria, christopher (en-US).

Dibina oleh drfendiameen@gmail.com · Powered by Muse
