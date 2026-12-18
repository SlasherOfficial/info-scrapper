<div align="center">

# Vexis Info Tool

**Free Fire OB56 Player Lookup — API + Web UI**

Made by **Vexirisk**

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone)

</div>

---

## ✨ What it does

Search any Free Fire UID and get back:

- 🪪 Identity — name, level, region, likes, EXP, bio
- 🏆 Rank — BR / CS points & max ranks
- ⚔️ Battle stats — Solo, Duo, Squad
- 🛡️ Guild & Pet
- 🎭 Equipment & skills

---

## 🚀 Run locally

```bash
pip install -r requirements.txt
python app.py
```

Open → **http://localhost:5003**

---

## 🌐 Deploy

Push to GitHub → import on [Vercel](https://vercel.com/new) → deploy. Done.

| URL | What |
|---|---|
| `/` | Web UI |
| `/api` | Status |
| `/info?uid={UID}` | Player lookup |

---

## 📁 Structure

```
├── app.py            # Flask server
├── iad_proto.py      # FF protocol client
├── index.html        # Web UI
├── requirements.txt
├── vercel.json
└── README.md
```

---

## 🧪 Test

```bash
curl "https://your-app.vercel.app/info?uid=1704140050"
```

---

<div align="center">

**Made with ❤️ by Vexirisk**

</div>
