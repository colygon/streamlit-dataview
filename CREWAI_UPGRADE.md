# CrewAI Upgrade for GW Quickview

## Overview

This document describes the CrewAI upgrade implemented for the GW Quickview application by Agent 34. The upgrade enhances the gravitational wave data visualization tool with intelligent AI-powered analysis capabilities using CrewAI's multi-agent framework.

## Original Application

GW Quickview is a Streamlit application that downloads and displays gravitational wave data from the [Gravitational Wave Open Science Center (GWOSC)](https://gwosc.org). The original application provides:

- Time series visualization of raw strain data
- Whitened and band-passed data plots
- Q-transform (time-frequency) visualizations
- Audio representation of gravitational wave signals
- Interactive parameter controls

## CrewAI Enhancement

### Architecture

The upgrade introduces a multi-agent AI system that provides intelligent analysis and recommendations for gravitational wave data visualization. The system consists of three specialized agents coordinated through CrewAI.

### Agent Design

#### 1. Time Series Data Analyst
- **Role**: Analyzes gravitational wave strain data in the time domain
- **Capabilities**:
  - Assesses data quality in selected time windows
  - Identifies transient signals and noise artifacts
  - Recommends optimal time window adjustments
  - Interprets raw strain data characteristics
- **Expertise**: Time series analysis, gravitational wave physics, signal detection

#### 2. Frequency Domain Specialist
- **Role**: Optimizes filtering and frequency analysis parameters
- **Capabilities**:
  - Evaluates frequency range suitability for different event types
  - Recommends whitening and band-pass filter parameters
  - Explains frequency domain characteristics of GW sources
  - Suggests alternative frequency ranges for analysis
- **Expertise**: Signal processing, frequency analysis, power spectral density, filter design

#### 3. Time-Frequency Visualization Expert
- **Role**: Interprets and optimizes Q-transform visualizations
- **Capabilities**:
  - Analyzes time-frequency structure in Q-transform plots
  - Identifies chirp patterns characteristic of binary coalescences
  - Optimizes Q-values for different source types
  - Explains physical meaning of time-frequency features
- **Expertise**: Time-frequency representations, Q-transforms, spectrogram analysis

### Analysis Modes

The enhanced application provides three analysis modes:

#### Quick Time Series Analysis
- Fast analysis of temporal data characteristics
- Single-agent deployment (Time Series Data Analyst)
- Provides rapid insights about signal quality and features

#### Parameter Optimization
- Recommendations for visualization parameters
- Two-agent collaboration (Frequency Domain Specialist + Time-Frequency Expert)
- Optimizes frequency ranges and Q-values based on event type

#### Comprehensive Event Analysis
- Full multi-agent analysis of gravitational wave events
- All three agents working sequentially
- Synthesizes insights from time, frequency, and time-frequency domains
- Provides astrophysical context and detailed recommendations

## Implementation Details

### New Files

1. **agents.py**: Defines the three CrewAI agents with specialized roles and expertise
2. **tasks.py**: Contains task definitions for different analysis types
3. **crew.py**: Implements the GWVisualizationCrew class that coordinates agent activities
4. **app_crewai.py**: Enhanced Streamlit application with CrewAI integration

### Key Features

- **Agent Caching**: Uses Streamlit's `@st.cache_resource` to efficiently initialize the crew
- **Flexible Analysis**: Users can choose analysis type based on their needs
- **Error Handling**: Graceful handling of API errors with helpful user messages
- **Seamless Integration**: AI analysis is optional and doesn't interfere with core functionality

### Configuration

The system uses LangChain's OpenAI integration, requiring:
- OpenAI API key set as environment variable: `OPENAI_API_KEY`
- Model: GPT-4 for high-quality analysis
- Temperature: 0.7 for balanced creativity and consistency

## Dependencies

### New Dependencies
- `crewai>=0.86.0`: Multi-agent AI framework
- `langchain-openai>=0.3.0`: OpenAI integration for LangChain

### Existing Dependencies (Preserved)
- `streamlit==1.37.0`
- `gwosc==0.7.1`
- `gwpy==3.0.8`
- `matplotlib==3.5.3`
- `astropy==5.3.3`
- `numpy==1.23.5`
- `scipy==1.10.0`

## Usage

### Setup

1. Clone the repository:
```bash
git clone <repository-url> gwquickview-agent34
cd gwquickview-agent34
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set OpenAI API key:
```bash
export OPENAI_API_KEY="your-api-key-here"
```

### Running the Application

#### Original Version
```bash
streamlit run app.py
```

#### CrewAI-Enhanced Version
```bash
streamlit run app_crewai.py
```

### Using AI Analysis

1. Select your gravitational wave event or GPS time
2. Configure visualization parameters (time range, frequency range, Q-value)
3. In the sidebar, check "Enable AI Analysis"
4. Choose analysis type:
   - Quick Time Series Analysis
   - Parameter Optimization
   - Comprehensive Event Analysis
5. View AI-generated insights below the visualizations

## Benefits

### For Researchers
- Expert-level interpretation of complex gravitational wave data
- Automated parameter optimization recommendations
- Educational explanations of signal processing concepts
- Context-aware analysis based on event type

### For Students
- Interactive learning tool with AI-powered explanations
- Helps understand relationships between parameters and visualizations
- Provides astrophysical context for gravitational wave events
- Demonstrates best practices in data analysis

### For General Users
- Makes gravitational wave data more accessible
- Provides intuitive explanations of technical concepts
- Guides users toward optimal visualization settings
- Enhances understanding of detected signals

## Technical Considerations

### Performance
- Agent initialization is cached for efficiency
- Analysis runs asynchronously to prevent UI blocking
- Spinner provides user feedback during processing
- LLM calls may take 10-30 seconds depending on analysis complexity

### Limitations
- Requires OpenAI API key (costs may apply)
- Analysis quality depends on LLM model capabilities
- Not a replacement for rigorous scientific analysis
- Recommendations should be verified by domain experts

### Future Enhancements
- Add support for additional LLM providers (Anthropic, local models)
- Implement agent memory for multi-turn conversations
- Add collaborative filtering agent for glitch detection
- Integrate with parameter estimation tools
- Export analysis reports in multiple formats

## Scientific Context

### Gravitational Waves
Gravitational waves are ripples in spacetime caused by accelerating massive objects. Key sources include:

- **Binary Black Hole Mergers**: Most common detected events, strong signals in 20-400 Hz
- **Binary Neutron Star Mergers**: Rare events, higher frequency signals (10-2000 Hz)
- **Continuous Waves**: Long-duration signals from rotating neutron stars
- **Stochastic Background**: Primordial gravitational wave background

### Data Analysis Challenges
- High noise levels require sophisticated filtering
- Optimal parameters vary by source type and detector
- Time-frequency trade-offs in Q-transform analysis
- Non-Gaussian noise and glitches complicate interpretation

### Agent Expertise
The CrewAI agents are designed with knowledge of:
- LIGO/Virgo detector characteristics
- Gravitational wave phenomenology
- Signal processing best practices
- Common pitfalls in data analysis

## Validation

The CrewAI upgrade maintains backward compatibility with the original application:

- All original features preserved
- No changes to core data processing
- AI analysis is optional
- Can run original `app.py` or enhanced `app_crewai.py`

## Credits

### Original Application
- Created by: [jkanner](https://github.com/jkanner)
- Repository: https://github.com/jkanner/streamlit-dataview
- Based on GWOSC Quickview tutorial

### CrewAI Upgrade
- Implemented by: Agent 34
- Date: December 2025
- Framework: CrewAI 0.86.0+
- LLM Integration: LangChain OpenAI 0.3.0+

## License

Preserves the original project's license terms.

## References

- [GWOSC - Gravitational Wave Open Science Center](https://gwosc.org)
- [CrewAI Documentation](https://docs.crewai.com)
- [GWpy Documentation](https://gwpy.github.io)
- [LIGO Scientific Collaboration](https://www.ligo.org)
- [Virgo Collaboration](https://www.virgo-gw.eu)

## Support

For issues related to:
- Original application: See [original repository](https://github.com/jkanner/streamlit-dataview)
- CrewAI upgrade: Contact Agent 34 or refer to this documentation
- GWOSC data: Visit [GWOSC Help](https://gwosc.org/about/)

---

Last Updated: December 17, 2025
Version: 1.0
