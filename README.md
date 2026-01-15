# LearnOnce AI

LearnOnce AI is an intelligent learning assistant that decides *how* a student should learn a topic —  
either through **deep understanding** or **memorization** — and adapts explanations accordingly using AI.


## 🎯 Problem Statement

Students often struggle because they apply the same learning strategy to all subjects and topics.  
However, different concepts require different approaches:
- Some concepts need **deep conceptual understanding**
- Others are better learned through **memorization**

Traditional learning tools do not adapt to this difference, leading to inefficient learning.


## 💡 Solution

LearnOnce AI analyzes the learner’s input and dynamically adapts the learning method. It:
1. Classifies whether a topic requires **understanding** or **memorization**
2. Generates adaptive explanations using a **Large Language Model**
3. Uses **real-life analogies** for conceptual clarity
4. Conducts a **self-check** using AI-generated questions
5. Provides feedback to guide further revision


## 🧠 How LearnOnce AI Works

LearnOnce AI focuses on *how* a concept is taught, not just *what* is taught.

User Input
↓
Rule-Based Learning Mode Classifier
↓
Granite LLM (via Replicate API)
→ Concept Explanation using Real-Life Analogies
→ Mnemonic-Based Explanation (for memorization)
→ AI-Generated Self-Check Questions
↓
Simple Feedback System


## ✨ Key Feature: Real-Life Analogies

For topics that require deep understanding, LearnOnce AI explains concepts using **real-life analogies and relatable examples**.  
This helps learners connect abstract ideas to everyday experiences, improving comprehension and retention.

Example:
- Data Structures explained using **library organization**
- Queues explained using **people standing in a line**

---

## 🤖 AI Model Used

- **IBM Granite (Granite 4.0)**
- Accessed via **Replicate API**
- Used for:
  - Adaptive explanations
  - Question generation

The system uses AI only where it adds value, while keeping the decision logic rule-based and explainable.

---

## 🛠️ Tech Stack

- Python
- Replicate API
- IBM Granite LLM
- Git & GitHub


## ▶️ How to Run the Project

1. Clone the repository  
2. Install dependencies:
   ```bash
   pip install replicate

## Set Replicate API token (Windows PowerShell):

setx REPLICATE_API_TOKEN "your_token_here"

## Run the project:

python main.py