# 🌍 M MUN Formatter

A **cloud-based Model United Nations (MUN) Document Formatter** that converts messy delegate input into properly structured diplomatic documents in real-time.

Built for **live MUN conferences**, this tool helps delegates quickly generate professionally formatted:

- Draft Resolutions (HMUN style)
- Joint Public Directives (Crisis style)
- PNA Bills

---

## 🚀 Live Application

👉 https://moazzin-mun-formatter.streamlit.app/

---

## 🧠 Project Vision

During Model United Nations conferences, delegates often struggle with:

- Formatting resolutions correctly under time pressure
- Structuring preambulatory and operative clauses
- Maintaining diplomatic tone
- Avoiding syntax and structural errors

**Moazzin MUN Formatter solves this by:**

✔ Converting raw text into structured diplomatic documents  
✔ Automatically separating clauses  
✔ Applying MUN-specific formatting rules  
✔ Exporting ready-to-submit Word documents  

---

## ⚙️ Features

### 🏛️ Committee Support
- United Nations Security Council (UNSC)
- United Nations Human Rights Council (UNHRC)
- United Nations Commission on the Status of Women (UNCSW)
- DISEC
- UNICEF
- Crisis Committees

---

### 📄 Document Types
- Draft Resolution (HMUN-style formatting)
- Joint Public Directive (Crisis format)
- PNA Bill (Section-based structure)

---

### 🧹 Smart Text Processing
- Removes extra spaces and noise
- Fixes punctuation (commas, full stops, semicolons)
- Capitalizes sentences properly
- Preserves meaning (no destructive AI rewriting)

---

### 🏗️ Document Structure Engine
Automatically organizes:

#### Draft Resolution
- Preambulatory Clauses
- Operative Clauses (numbered + semicolon rules)

#### Joint Public Directive
- Action-based structured directives

#### PNA Bill
- Section-based legislative format

---

### 📥 Export Feature
- Download formatted document as `.docx`
- Ready for submission in MUN conferences
- Clean Word formatting (headings + structure preserved)

---

### 🎨 UI Design
- Royal dark blue theme (primary)
- Golden accent highlights (buttons & titles)
- Clean white text
- Professional diplomatic interface
- Sidebar control panel with branding

---

## 🧱 Tech Stack

- **Python**
- **Streamlit** (UI framework)
- **python-docx** (Word document generation)
- **Regex (re module)** for text cleaning
- **GitHub + Streamlit Cloud** for deployment

---

## 📁 Project Structure

```
Moazzin MUN Formatter/
│
├── app.py
├── requirements.txt
├── README.md
│
├── formatter/
│   ├── cleaner.py
│   ├── classifier.py
│   ├── formatter.py
│   ├── exporter.py
│   └── ai_enhancer.py
│
├── mun_rules/
│   └── (MUN formatting rules reference)
│
├── outputs/
│   └── feedback.json
│
├── assets/
└── .streamlit/
    └── config.toml
```

---

## 🧠 How It Works

```
User Input
   ↓
Text Cleaner (fix spacing & punctuation)
   ↓
Smart Classifier (preambles vs clauses)
   ↓
Formatting Engine (MUN structure rules)
   ↓
DOCX Exporter (Word document generation)
   ↓
Download Ready File
```

---

## 🧪 Example Input

```
recognizing international cooperation
help poor countries
encourages states to act quickly
```

---

## 📤 Output

```
DRAFT RESOLUTION

Committee: UNSC

PREAMBULATORY CLAUSES
Recognizing international cooperation,

OPERATIVE CLAUSES
1. Encourages Member States to provide assistance;
2. Requests immediate action;
```

---

## 🎯 Purpose

This tool is designed for:

- MUN Delegates
- Crisis Committee Participants
- Debate Competitions
- Political simulation events
- Educational diplomacy training

---

## 👨‍💻 Developer

**Moazzin Hussain & Muhammad Mujab Bin Muzahar**

- Built entirely as a full-stack Python project
- Designed for real-time MUN conference usage
- Focused on speed, simplicity, and structure

---

## ⚠️ Disclaimer

This tool assists with formatting only.
It does not replace human judgment, debate strategy, or diplomatic writing skills.

---

## ⭐ Future Improvements (Optional)

- AI-powered clause rewriting (optional upgrade)
- Multi-language support
- Real-time collaboration mode
- PDF export option
- Mobile-friendly UI optimization

---

## 📌 Status

```
Version: 1.0
Status: Production Ready
Deployment: Live on Streamlit Cloud
```

---

## 🏁 Final Note

If this tool helps your MUN performance, use it freely during conferences.

Built with focus, iteration, and real-world usability in mind.
```

---

If you want next-level polish later, I can also help you:
- :contentReference[oaicite:0]{index=0}
- :contentReference[oaicite:1]{index=1}
- or :contentReference[oaicite:2]{index=2}

But for now — your project is officially **complete and presentation-ready**. 🚀
