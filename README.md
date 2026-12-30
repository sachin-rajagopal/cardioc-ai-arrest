# Cardioc AI Arrest — Cardiac Arrest Risk Awareness Prototype

By **Sachin Rajagopal**, B.Tech AI & Data Science student at RIT Chennai.

> **⚠️ Important disclaimer:** This is a student learning prototype for **awareness only**. It is **NOT a medical device**, **NOT for diagnosis**, and **NOT a substitute for a doctor**. If you or someone near you has chest pain, severe breathlessness, or collapses, call emergency **108 / 112** immediately and start CPR if trained.

## Problem

Cardiac emergency warning signs can be missed, and people may delay seeking help. Cardioc AI Arrest is a first-year student prototype that explores how simple symptom questions can help people recognise possible warning signs early and seek help fast. The long-term idea is an awareness tool for India, in simple English and Tamil.

## Features

- Simple command-line program in Python (`main.py`), no libraries needed.
- Asks: age, chest pain, breathlessness, sweating, and pulse rate.
- Gives a **rule-based** risk level: Low / Medium / High.
- If risk is High, it clearly advises calling emergency **108 / 112** immediately.

This version uses fixed rules written by hand. It is **not** a trained machine-learning model, and no accuracy is claimed. It is for awareness only — not a medical device and not for diagnosis.

Roadmap ideas include a Tamil language option, a simple web version, and learning proper ML with a public, approved dataset and medical guidance.

## Tech used

- Python (rule-based, no libraries needed)

## Live/demo link

- Live app: https://cardiocaipredictor.ai.studio/

Open the link in any browser — no download needed.

## How to run

1. Open the live link above, or
2. Clone this repository and run the Python program:

```bash
git clone https://github.com/sachin-rajagopal/cardioc-ai-arrest.git
cd cardioc-ai-arrest
python main.py
```

Answer each question and read the risk level and advice. If the risk is High, call **108 / 112** immediately.
