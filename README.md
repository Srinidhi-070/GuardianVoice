# 🛡️ GuardianVoice

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-orange.svg)](https://streamlit.io/)

**AI-Powered Real-Time Voice Scam Detection System**

GuardianVoice is an intelligent voice monitoring system that protects users from phone scams by analyzing audio conversations in real-time using advanced machine learning and rule-based detection algorithms.

## ✨ Features

- 🎤 **Real-Time Audio Monitoring** - Continuously listens to phone calls and analyzes audio chunks
- 🧠 **AI-Powered Detection** - Combines machine learning classification with rule-based heuristics
- 🔊 **Voice Alerts** - Provides immediate spoken warnings when suspicious activity is detected
- 📊 **Interactive Dashboard** - Web-based monitoring interface with configurable thresholds
- 📝 **Detailed Logging** - Comprehensive incident logging with transcripts and risk scores
- ⚡ **Low Latency** - Processes 6-second audio chunks with minimal delay
- 🔧 **Configurable Thresholds** - Adjustable alert and escalation sensitivity levels

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Microphone access for audio recording
- Speakers/headphones for voice alerts

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/guardianvoice.git
   cd guardianvoice
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download required models**
   ```bash
   python -c "import whisper; whisper.load_model('base')"
   python -c "import spacy; spacy.cli.download('en_core_web_sm')"
   ```

### Training the Model

Train the scam detection classifier:
```bash
python src/trainer.py
```

### Running GuardianVoice

Start the real-time monitoring system:
```bash
python src/run_guardian.py
```

The system will begin monitoring audio input and provide voice alerts for suspicious conversations.

## 📊 Dashboard

Monitor incidents and adjust detection thresholds:

```bash
streamlit run src/dashboard.py
```

Access the dashboard at `http://localhost:8501` to:
- View recent incidents with transcripts and risk scores
- Adjust alert and escalation thresholds
- Review flagged conversations
- Monitor system performance

## 🚀 How It Works

### ⚡ Real-Time Processing Pipeline

```mermaid
flowchart TD
    A[🎤 Audio Input<br/>6s chunks] --> B[🗣️ Speech-to-Text<br/>Whisper AI]
    B --> C[🧠 Analysis Engine]

    C --> D[📋 Rule-Based Detection]
    C --> E[🤖 ML Classification]

    D --> D1[🔍 OTP Requests]
    D --> D2[💰 Money Demands]
    D --> D3[⏰ Urgency Tactics]
    D --> D4[👮 Authority Impersonation]

    E --> E1[📊 TF-IDF Features]
    E1 --> E2[⚖️ Logistic Regression]

    D --> F[🎯 Risk Scoring]
    E --> F

    F --> G{Decision Engine}

    G -->|High Risk ≥0.85| H[🚨 ESCALATE<br/>Voice Alert + Log + Alert]
    G -->|Medium Risk ≥0.6| I[⚠️ WARN<br/>Voice Alert + Log]
    G -->|Low Risk <0.6| J[✅ MONITOR<br/>No Action]

    H --> K[📝 Incident Log]
    H --> L[📢 Alert System]
    I --> K

    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#fff3e0
    style D fill:#e8f5e8
    style E fill:#fce4ec
    style F fill:#fff8e1
    style G fill:#ffebee
    style H fill:#ff5252,color:#fff
    style I fill:#ff9800,color:#fff
    style J fill:#4caf50,color:#fff
```

### 🎭 Detection Engine Breakdown

| Component | Technology | Purpose |
|-----------|------------|---------|
| 🎤 **Audio Capture** | sounddevice + soundfile | Real-time 6-second audio chunks |
| 🗣️ **Speech Recognition** | OpenAI Whisper | Converts speech to text with high accuracy |
| 📋 **Rule Engine** | Custom heuristics | Detects scam patterns (OTP, money, urgency) |
| 🤖 **ML Classifier** | Scikit-learn + TF-IDF | Learns from scam conversation patterns |
| 🎯 **Risk Scorer** | Weighted combination | Combines rule flags + ML probability |
| 🔊 **Voice Alerts** | pyttsx3 TTS | Immediate spoken warnings to user |
| 📊 **Dashboard** | Streamlit | Real-time monitoring and threshold tuning |

### 🎪 Fun Facts

- **⚡ Lightning Fast**: Processes audio in under 2 seconds per chunk
- **🧠 Smart Learning**: ML model trained on 1000+ synthetic scam examples
- **🎯 Precision**: Configurable thresholds from 0.0 to 1.0
- **🔒 Privacy First**: Everything runs locally, no data leaves your device
- **📱 Dashboard Magic**: Adjust settings in real-time via web interface

## 🔧 Configuration

Adjust detection sensitivity in `config.json`:

```json
{
  "ALERT_THRESHOLD": 0.6,
  "ESCALATE_THRESHOLD": 0.85
}
```

- **ALERT_THRESHOLD**: Triggers voice warnings (0.0-1.0)
- **ESCALATE_THRESHOLD**: Triggers alerts and stronger warnings (0.0-1.0)

## 📁 Project Structure

```
guardianvoice/
├── src/
│   ├── audio_listener.py    # Audio recording
│   ├── stt.py              # Speech-to-text (Whisper)
│   ├── detector.py         # Rule-based detection
│   ├── scorer.py           # ML classification
│   ├── run_guardian.py     # Main monitoring loop
│   ├── dashboard.py        # Streamlit dashboard
│   └── trainer.py          # Model training
├── data/
│   └── scam_examples.csv   # Training dataset
├── models/
│   └── classifier/         # Trained ML models
├── logs/                   # Incident logs
├── alerts/                 # Escalation alerts
└── requirements.txt        # Python dependencies
```

## 🎯 Detection Capabilities

### Rule-Based Detection
- OTP/SMS code requests
- Money transfer demands
- Urgency pressure tactics
- Authority impersonation
- Prize/lottery scams

### Machine Learning
- Text classification using TF-IDF features
- Logistic regression model
- Trained on synthetic scam examples
- Continuous learning capability

## 🛡️ Safety & Privacy

- **Local Processing**: All audio processing happens locally
- **No Data Transmission**: Conversations never leave your device
- **Configurable Alerts**: Adjust sensitivity to your needs
- **Detailed Logging**: Keep records for analysis and improvement

## 🤝 Contributing

We welcome contributions! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

GuardianVoice is designed to assist in scam detection but is not foolproof. Always exercise caution with suspicious calls and verify information through trusted channels. This tool should complement, not replace, good security practices.

---

**Stay Safe, Stay Protected** 🛡️📞