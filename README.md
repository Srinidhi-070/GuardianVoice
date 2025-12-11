<div align="center">

# 🛡️ GuardianVoice

<img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&size=22&duration=3000&pause=1000&color=00D4AA&center=true&vCenter=true&width=600&lines=AI-Powered+Scam+Detection;Real-Time+Voice+Monitoring;Protecting+You+24%2F7;Advanced+ML+%2B+Rule+Engine" alt="Typing SVG" />

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-00D4AA?style=for-the-badge)](LICENSE)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Windows](https://img.shields.io/badge/Windows-Ready-0078D4?style=for-the-badge&logo=windows&logoColor=white)]()

<img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="700">

**🚨 AI-Powered Real-Time Voice Scam Detection System 🚨**

GuardianVoice is an intelligent voice monitoring system that protects users from phone scams by analyzing audio conversations in real-time using advanced machine learning and rule-based detection algorithms.

<img src="https://user-images.githubusercontent.com/74038190/212284158-e840e285-664b-44d7-b79b-e264b5e54825.gif" width="400">

</div>

## ✨ Features

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257454-16e3712e-945a-4ca2-b238-408ad0bf87e6.gif" width="100">
</div>

<table>
<tr>
<td width="50%">

### 🎤 **Real-Time Audio Monitoring**
- Continuously listens to phone calls
- Analyzes **15-second** audio chunks
- Minimal latency processing

### 🧠 **AI-Powered Detection** 
- Machine learning classification
- Rule-based heuristics engine
- Advanced pattern recognition

### 🔊 **Voice Alerts**
- Immediate spoken warnings
- Contextual alert messages
- Multi-level severity system

</td>
<td width="50%">

### 📊 **Interactive Dashboard**
- Web-based monitoring interface
- Real-time incident tracking
- Configurable thresholds

### 📝 **Detailed Logging**
- Comprehensive incident logs
- Full conversation transcripts
- Risk score analytics

### 🔧 **Easy Setup**
- One-click Windows launcher
- Automated dependency management
- No technical expertise required

</td>
</tr>
</table>

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257472-08e52665-c503-4bd9-aa20-f5a4dae769b5.gif" width="100">
</div>

## 🚀 Quick Start

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257467-871d32b7-e401-42e8-a166-fcfd7baa4c6b.gif" width="100">
</div>

### 📋 Prerequisites
- 🐍 Python 3.8+
- 🎤 Microphone access for audio recording
- 🔊 Speakers/headphones for voice alerts
- 💻 Windows OS (batch file optimized)

### ⚡ Super Easy Installation

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257465-7ce8d493-cac5-494e-982a-5a9deb852c4b.gif" width="100">
</div>

#### 🎯 **One-Click Setup** (Windows)

1. **📥 Clone the repository**
   ```bash
   git clone https://github.com/Srinidhi-070/GuardianVoice.git
   cd GuardianVoice
   ```

2. **🚀 Run the launcher**
   ```bash
   # Double-click or run:
   run_guardianvoice.bat
   ```

3. **🎮 Choose your option:**
   - `1` → Start GuardianVoice Monitoring
   - `2` → Open Dashboard
   - `3` → Exit

<div align="center">

**🎉 That's it! The batch file handles everything automatically! 🎉**

<img src="https://user-images.githubusercontent.com/74038190/212257460-738ff738-247f-4445-a718-cdd0ca76e2db.gif" width="100">

**✅ Auto-creates virtual environment**  
**✅ Auto-installs dependencies**  
**✅ Auto-downloads AI models**  
**✅ Auto-trains classifier**  
**✅ Launches monitoring system**

</div>

### 🎮 Interactive Menu System

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257467-871d32b7-e401-42e8-a166-fcfd7baa4c6b.gif" width="100">
</div>

The batch file provides an interactive menu:

```
========================================
   GuardianVoice - AI Scam Detection
========================================

1. Start GuardianVoice Monitoring
2. Open Dashboard  
3. Exit

Select option (1-3):
```

**🎯 Choose Option 1** to start real-time monitoring  
**📊 Choose Option 2** to open the web dashboard  
**🚪 Choose Option 3** to exit safely

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257465-7ce8d493-cac5-494e-982a-5a9deb852c4b.gif" width="100">
</div>

### 📊 Dashboard Features

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257463-4d082cb4-7483-4eaf-bc25-6dde2628aabd.gif" width="100">
</div>

Access the dashboard at `http://localhost:8501` to:
- 📈 View real-time incident analytics
- 📝 Review conversation transcripts with risk scores
- ⚙️ Adjust alert and escalation thresholds
- 🔍 Monitor system performance metrics
- 📊 Analyze scam detection patterns

## 🚀 How It Works

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257468-1e9a91f1-b626-4baa-b15d-5c385dfa7763.gif" width="100">
</div>

### ⚡ Real-Time Processing Pipeline

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212284087-bbe7e430-757e-4901-90bf-4cd2ce3e1852.gif" width="500">
</div>

```mermaid
flowchart TD
    A[🎤 Audio Input<br/>15s chunks] --> B[🗣️ Speech-to-Text<br/>Whisper AI]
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

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257454-16e3712e-945a-4ca2-b238-408ad0bf87e6.gif" width="100">
</div>

<table align="center">
<tr><th>🔧 Component</th><th>⚙️ Technology</th><th>🎯 Purpose</th></tr>
<tr><td>🎤 <b>Audio Capture</b></td><td>sounddevice + soundfile</td><td>Real-time 15-second audio chunks</td></tr>
<tr><td>🗣️ <b>Speech Recognition</b></td><td>OpenAI Whisper</td><td>Converts speech to text with high accuracy</td></tr>
<tr><td>📋 <b>Rule Engine</b></td><td>Custom heuristics</td><td>Detects scam patterns (OTP, money, urgency)</td></tr>
<tr><td>🤖 <b>ML Classifier</b></td><td>Scikit-learn + TF-IDF</td><td>Learns from scam conversation patterns</td></tr>
<tr><td>🎯 <b>Risk Scorer</b></td><td>Weighted combination</td><td>Combines rule flags + ML probability</td></tr>
<tr><td>🔊 <b>Voice Alerts</b></td><td>pyttsx3 TTS</td><td>Immediate spoken warnings to user</td></tr>
<tr><td>📊 <b>Dashboard</b></td><td>Streamlit</td><td>Real-time monitoring and threshold tuning</td></tr>
</table>

### 🎪 Amazing Stats

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257465-7ce8d493-cac5-494e-982a-5a9deb852c4b.gif" width="100">
</div>

<div align="center">

| 🏆 **Feature** | 📊 **Performance** |
|:---:|:---:|
| ⚡ **Processing Speed** | Under 2 seconds per chunk |
| 🧠 **Training Data** | 1000+ synthetic scam examples |
| 🎯 **Precision Control** | 0.0 to 1.0 configurable thresholds |
| 🔒 **Privacy Level** | 100% local processing |
| 📱 **Real-time Updates** | Live dashboard configuration |
| 🎤 **Audio Quality** | 15-second enhanced chunks |

</div>

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257460-738ff738-247f-4445-a718-cdd0ca76e2db.gif" width="100">
</div>

## 🔧 Configuration

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257454-16e3712e-945a-4ca2-b238-408ad0bf87e6.gif" width="100">
</div>

### ⚙️ Easy Threshold Adjustment

Create a `config.json` file to customize detection sensitivity:

```json
{
  "ALERT_THRESHOLD": 0.6,
  "ESCALATE_THRESHOLD": 0.85
}
```

<div align="center">

| 🎛️ **Setting** | 📊 **Range** | 🎯 **Purpose** |
|:---:|:---:|:---:|
| **ALERT_THRESHOLD** | 0.0 - 1.0 | 🔔 Triggers voice warnings |
| **ESCALATE_THRESHOLD** | 0.0 - 1.0 | 🚨 Triggers alerts & stronger warnings |

**💡 Pro Tip:** Use the dashboard for real-time threshold tuning!

</div>

## 📁 Project Structure

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257463-4d082cb4-7483-4eaf-bc25-6dde2628aabd.gif" width="100">
</div>

```
🛡️ GuardianVoice/
├── 🚀 run_guardianvoice.bat    # One-click launcher with menu
├── 📋 requirements.txt         # Python dependencies
├── 📖 README.md               # This awesome guide
├── 📂 src/
│   ├── 🎤 audio_listener.py    # Audio recording (15s chunks)
│   ├── 🗣️ stt.py              # Speech-to-text (Whisper AI)
│   ├── 🔍 detector.py         # Rule-based scam detection
│   ├── 🧠 scorer.py           # ML classification engine
│   ├── 🏃 run_guardian.py     # Main monitoring system
│   ├── 📊 dashboard.py        # Streamlit web dashboard
│   ├── 🎓 trainer.py          # Model training pipeline
│   └── 🔊 tts_warn.py         # Voice alert system
├── 📊 data/
│   ├── 📈 scam_examples.csv   # Training dataset
│   └── 📋 scam_dataset.csv    # Extended training data
├── 🤖 models/
│   └── 🧠 classifier/         # Trained ML models
├── 📝 logs/                   # Incident logs (auto-generated)
├── 🚨 alerts/                 # Escalation alerts (auto-generated)
└── 🎭 scenarios/              # Demo & test scenarios
    ├── 📜 demo_collage_lines.txt
    └── 🎯 triggering_scenario.txt
```

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257468-1e9a91f1-b626-4baa-b15d-5c385dfa7763.gif" width="100">
</div>

## 🎯 Detection Capabilities

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257468-1e9a91f1-b626-4baa-b15d-5c385dfa7763.gif" width="100">
</div>

### 🔍 Rule-Based Detection Engine

<div align="center">

| 🚨 **Scam Type** | 🎯 **Detection Pattern** | ⚡ **Response Time** |
|:---:|:---:|:---:|
| 📱 **OTP/SMS Requests** | Code sharing demands | Instant |
| 💰 **Money Transfers** | Payment urgency tactics | Instant |
| ⏰ **Pressure Tactics** | Time-sensitive threats | Instant |
| 👮 **Authority Impersonation** | Fake official claims | Instant |
| 🎰 **Prize/Lottery Scams** | Fake winnings | Instant |

</div>

### 🤖 Machine Learning Engine

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257463-4d082cb4-7483-4eaf-bc25-6dde2628aabd.gif" width="100">
</div>

- 📊 **TF-IDF Feature Extraction** - Advanced text vectorization
- ⚖️ **Logistic Regression Model** - Proven classification algorithm  
- 🎓 **Synthetic Training Data** - 1000+ scam conversation examples
- 🔄 **Continuous Learning** - Adapts to new scam patterns
- 🎯 **High Accuracy** - Minimizes false positives

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257465-7ce8d493-cac5-494e-982a-5a9deb852c4b.gif" width="100">
</div>

## 🛡️ Safety & Privacy

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257472-08e52665-c503-4bd9-aa20-f5a4dae769b5.gif" width="100">
</div>

<div align="center">

### 🔒 **Your Privacy is Our Priority**

<img src="https://user-images.githubusercontent.com/74038190/212284087-bbe7e430-757e-4901-90bf-4cd2ce3e1852.gif" width="400">

</div>

<table align="center">
<tr>
<td width="50%" align="center">

### 🏠 **100% Local Processing**
🔐 All audio processing happens on your device  
🚫 No cloud uploads or external servers  
⚡ Lightning-fast local AI inference

### 🔕 **Zero Data Transmission**
🛡️ Conversations never leave your computer  
📱 No internet required for detection  
🔒 Complete offline functionality

</td>
<td width="50%" align="center">

### ⚙️ **Fully Configurable**
🎛️ Adjust sensitivity to your preferences  
📊 Real-time threshold modifications  
🎯 Personalized alert levels

### 📝 **Secure Logging**
💾 Local incident records only  
🔍 Detailed analysis capabilities  
🗂️ Organized for easy review

</td>
</tr>
</table>

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212257460-738ff738-247f-4445-a718-cdd0ca76e2db.gif" width="100">
</div>

<div align="center">

## 🤝 Contributing

<img src="https://user-images.githubusercontent.com/74038190/212257472-08e52665-c503-4bd9-aa20-f5a4dae769b5.gif" width="100">

**We welcome contributions! Join our mission to fight scams! 🚀**

</div>

### 🎯 How to Contribute:

1. 🍴 **Fork** the repository
2. 🌟 **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. 💾 **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. 📤 **Push** to the branch (`git push origin feature/amazing-feature`)
5. 🎉 **Open** a Pull Request

<div align="center">

### 🏆 Contributors

<img src="https://user-images.githubusercontent.com/74038190/212257467-871d32b7-e401-42e8-a166-fcfd7baa4c6b.gif" width="100">

**Special thanks to all contributors making the internet safer! 🙏**

</div>

---

<div align="center">

## 📄 License

<img src="https://user-images.githubusercontent.com/74038190/212257465-7ce8d493-cac5-494e-982a-5a9deb852c4b.gif" width="100">

**This project is licensed under the MIT License**

See the [LICENSE](LICENSE) file for details.

---

## ⚠️ Important Disclaimer

<img src="https://user-images.githubusercontent.com/74038190/212257460-738ff738-247f-4445-a718-cdd0ca76e2db.gif" width="100">

**GuardianVoice is designed to assist in scam detection but is not foolproof.**

⚠️ Always exercise caution with suspicious calls  
✅ Verify information through trusted channels  
🛡️ This tool should complement, not replace, good security practices

---

<img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="600">

# **Stay Safe, Stay Protected** 🛡️📞

<img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&size=18&duration=2000&pause=1000&color=FF6B6B&center=true&vCenter=true&width=500&lines=Protecting+You+From+Scammers;AI-Powered+Security;Real-Time+Detection;Your+Digital+Guardian" alt="Typing SVG" />

**Made with ❤️ by [Srinidhi-070](https://github.com/Srinidhi-070)**

</div>