# Purwa01 🤖

Telegram chatbot berbasis **Claude Opus 4.7** (Anthropic) pake Python.

## ✨ Fitur

- Chat natural pake Claude Opus 4.7 (model terbaru Anthropic)
- Inget konteks percakapan per user (history otomatis di-trim)
- Command `/start`, `/reset`, `/help`
- Auto split pesan panjang (> 4000 char)
- Async (pakai `python-telegram-bot` v21+ & `anthropic` SDK async)

## 🛠️ Setup

### 1. Clone repo

```bash
git clone https://github.com/gustiana08/Purwa01.git
cd Purwa01
```

### 2. Bikin virtual environment & install dependencies

```bash
python -m venv venv
source venv/bin/activate        # Linux/Mac
# atau: venv\Scripts\activate   # Windows

pip install -r requirements.txt
```

### 3. Dapetin credentials

**A. Telegram Bot Token**
1. Buka Telegram, chat [@BotFather](https://t.me/BotFather)
2. Kirim `/newbot`, ikuti instruksinya
3. Copy token yang dikasih (format: `123456:ABC-DEF...`)

**B. Anthropic API Key**
1. Buka https://console.anthropic.com
2. Masuk ke **API Keys** → **Create Key**
3. Copy key-nya (format: `sk-ant-...`)
4. Pastikan akun lu udah top-up credit minimal $5

### 4. Konfigurasi env

```bash
cp .env.example .env
```

Edit `.env`, isi:

```
TELEGRAM_BOT_TOKEN=123456:ABC-DEF...
ANTHROPIC_API_KEY=sk-ant-xxxxx
```

### 5. Jalanin bot

```bash
python bot.py
```

Log akan muncul `Starting Purwa bot dengan model claude-opus-4-7...`. Buka Telegram, cari bot lu, kirim `/start`.

## 📁 Struktur

```
Purwa01/
├── bot.py              # Main handler Telegram
├── claude_client.py    # Wrapper Anthropic API
├── config.py           # Load env vars
├── requirements.txt    # Dependencies
├── .env.example        # Template env (safe to commit)
└── .gitignore
```

## ⚙️ Konfigurasi lanjutan

Semua di `.env`:

| Variable | Default | Keterangan |
|---|---|---|
| `CLAUDE_MODEL` | `claude-opus-4-7` | ID model Anthropic. Bisa ganti ke `claude-sonnet-4-6` biar lebih murah |
| `SYSTEM_PROMPT` | (santai Indonesia) | Persona / behavior bot |
| `MAX_HISTORY_MESSAGES` | `20` | Jumlah pesan yg diinget (user+assistant) |
| `MAX_TOKENS` | `2048` | Max output token per reply |

## 💰 Estimasi biaya

Claude Opus 4.7 pricing (per 1M token):
- Input: ~$15
- Output: ~$75

Per percakapan pendek (~5 turns, 500 token total): **~$0.01 - $0.05**.  
Kalau mau hemat, ganti `CLAUDE_MODEL=claude-sonnet-4-6` (10x lebih murah, kualitas tetep bagus).

## 🚀 Deploy

### Railway / Render / Fly.io
Tinggal set env vars di dashboard, run `python bot.py`.

### VPS (Ubuntu)
Pake `systemd` service biar auto-restart.

### Docker (optional, bisa ditambahin nanti)
Tinggal bikin `Dockerfile` standar Python.

## 📝 License

MIT
