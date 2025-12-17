# GW Quickview - CrewAI Enhanced Edition (Agent 34)

## Overview

This is an enhanced version of [GW Quickview](https://github.com/jkanner/streamlit-dataview) upgraded with **CrewAI multi-agent AI capabilities** for intelligent gravitational wave data analysis.

## What's New

### Three Specialized AI Agents

1. **Time Series Data Analyst**
   - Analyzes temporal features and data quality
   - Identifies transient signals and noise artifacts
   - Recommends optimal time windows

2. **Frequency Domain Specialist**
   - Optimizes band-pass filtering parameters
   - Provides frequency range recommendations
   - Explains spectral characteristics

3. **Time-Frequency Visualization Expert**
   - Interprets Q-transform plots
   - Optimizes Q-values for different source types
   - Identifies chirp patterns and signal evolution

### Analysis Modes

- **Quick Time Series Analysis**: Fast temporal data assessment
- **Parameter Optimization**: AI-recommended visualization settings
- **Comprehensive Event Analysis**: Full multi-agent analysis with astrophysical context

## Project Structure

```
gwquickview-agent34/
├── app.py                      # Original Streamlit application
├── app_crewai.py              # CrewAI-enhanced application
├── agents.py                   # CrewAI agent definitions
├── tasks.py                    # Task definitions for agents
├── crew.py                     # Crew coordination logic
├── helper.py                   # Audio generation utilities
├── requirements.txt            # Dependencies (including CrewAI)
├── CREWAI_UPGRADE.md          # Detailed upgrade documentation
├── DEPLOYMENT_INSTRUCTIONS.md  # Deployment guide
└── README_AGENT34.md          # This file
```

## Installation

### Prerequisites
- Python 3.8+
- OpenAI API key

### Setup

1. **Clone the repository**:
```bash
cd /Users/colinlowenberg/crew
git clone <your-fork-url> gwquickview-agent34
cd gwquickview-agent34
git checkout crewai-upgrade
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Set environment variables**:
```bash
export OPENAI_API_KEY="your-openai-api-key-here"
```

## Usage

### Run Original Application
```bash
streamlit run app.py
```

### Run CrewAI-Enhanced Application
```bash
streamlit run app_crewai.py
```

### Using AI Features

1. Select gravitational wave event or GPS time
2. Configure visualization parameters
3. Check "Enable AI Analysis" in sidebar
4. Select analysis type
5. View AI-generated insights

## Key Features

### Original Features (Preserved)
- Interactive gravitational wave data visualization
- Real-time data download from GWOSC
- Time series plots (raw and processed)
- Whitening and band-pass filtering
- Q-transform (time-frequency) visualizations
- Audio representation of GW signals
- Data export to CSV

### New AI Features
- Intelligent parameter recommendations
- Event-specific analysis and interpretation
- Educational explanations of signal processing
- Astrophysical context for detections
- Multi-perspective data analysis

## Technical Details

### Dependencies

**Original**:
- streamlit==1.37.0
- gwosc==0.7.1
- gwpy==3.0.8
- matplotlib==3.5.3
- astropy==5.3.3
- numpy==1.23.5
- scipy==1.10.0

**Added for CrewAI**:
- crewai>=0.86.0
- langchain-openai>=0.3.0

### Architecture

The CrewAI integration uses:
- GPT-4 for high-quality analysis
- Sequential task execution (Process.sequential)
- Specialized agent roles with distinct expertise
- Cached crew initialization for performance

## Example Events

Try these well-known gravitational wave events:

- **GW150914**: First detection (binary black hole)
- **GW170817**: Binary neutron star merger
- **GW151226**: Second binary black hole detection
- **GW170814**: Three-detector observation

Or use GPS times:
- 1126259462.4 (GW150914)
- 1187008882.4 (GW170817)

## Performance Notes

- Initial crew setup: ~2-5 seconds (cached)
- Quick analysis: ~10-15 seconds
- Parameter optimization: ~15-25 seconds
- Comprehensive analysis: ~30-45 seconds

Times depend on OpenAI API latency and response length.

## Documentation

- **CREWAI_UPGRADE.md**: Comprehensive upgrade documentation
- **DEPLOYMENT_INSTRUCTIONS.md**: GitHub deployment guide
- **Original README**: See README.md for original project info

## Development

### Branch Structure
- `main`: Original application code
- `crewai-upgrade`: Enhanced version with AI agents (current)

### Commit History
- c9ee0a5: Add CrewAI multi-agent system
- d51706a: Add deployment instructions

### Testing

1. Test original functionality:
```bash
streamlit run app.py
```

2. Test CrewAI features:
```bash
streamlit run app_crewai.py
```

3. Try all three analysis modes with different events

## Limitations

- Requires OpenAI API key (costs apply)
- Analysis time depends on API latency
- AI recommendations should be verified by experts
- Not a replacement for rigorous scientific analysis

## Future Enhancements

Potential improvements:
- Support for additional LLM providers
- Agent memory for conversational analysis
- Glitch detection and classification
- Parameter estimation integration
- Batch analysis capabilities
- Export analysis reports

## Credits

### Original Application
- **Author**: [jkanner](https://github.com/jkanner)
- **Repository**: https://github.com/jkanner/streamlit-dataview
- **Data Source**: [GWOSC](https://gwosc.org)

### CrewAI Upgrade
- **Developer**: Agent 34
- **Date**: December 17, 2025
- **Framework**: CrewAI 0.86.0+
- **Tools**: LangChain, OpenAI GPT-4

## Resources

- [GWOSC - Gravitational Wave Open Science Center](https://gwosc.org)
- [CrewAI Documentation](https://docs.crewai.com)
- [GWpy Documentation](https://gwpy.github.io)
- [LIGO Scientific Collaboration](https://www.ligo.org)
- [Original Repository](https://github.com/jkanner/streamlit-dataview)

## License

This project maintains the original license terms. See the original repository for details.

## Contact

For issues or questions:
- CrewAI upgrade: Refer to documentation in this repository
- Original application: See [original repository](https://github.com/jkanner/streamlit-dataview)
- GWOSC data: Visit [GWOSC Help](https://gwosc.org/about/)

---

**Agent 34 CrewAI Upgrade** | December 2025 | Version 1.0
