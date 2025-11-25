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

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Audio Input   │───▶│   Speech-to-   │───▶│   Analysis      │
│   (6s chunks)   │    │   Text (Whisper)│    │   Engine        │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                                       │
┌─────────────────┐    ┌─────────────────┐             │
│   Rule-Based    │    │   ML            │◀────────────┘
│   Detection     │    │   Classifier    │
│                 │    │   (Logistic     │
│   • OTP requests│    │    Regression)  │
│   • Money demands│    │                 │
│   • Urgency      │    │                 │
│   • Authority    │    └─────────────────┘
└─────────────────┘             │
          │                    │
          └────────────────────┘
                   │
          ┌─────────────────┐
          │   Risk Scoring  │
          │   & Decision    │
          │                 │
          │   • Voice Alert │
          │   • Log Incident│
          │   • Escalate    │
          └─────────────────┘
```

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