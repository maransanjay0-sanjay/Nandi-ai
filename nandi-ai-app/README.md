# Nandi AI

## Deploy (Render)
1. aistudio.google.com par API key banao.
2. Is folder ki files GitHub repo me daalo (key kabhi GitHub par mat daalna).
3. render.com par New > Web Service > repo chuno.
   - Build: pip install -r requirements.txt
   - Start: uvicorn main:app --host 0.0.0.0 --port $PORT
   - Environment variable: GEMINI_API_KEY = tumhari key
4. Mile hue link ko phone me kholo > Add to Home screen / Install.
