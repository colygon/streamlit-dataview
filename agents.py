"""
CrewAI Agents for Gravitational Wave Data Visualization
"""

from crewai import Agent
from langchain_openai import ChatOpenAI

# Initialize the language model
llm = ChatOpenAI(model="gpt-4", temperature=0.7)


class GWVisualizationAgents:
    """
    Collection of specialized agents for gravitational wave data visualization
    """

    @staticmethod
    def time_series_analyst():
        """
        Agent specialized in analyzing time series data from gravitational wave detectors
        """
        return Agent(
            role="Time Series Data Analyst",
            goal="Analyze gravitational wave strain data in the time domain and provide insights about signal characteristics",
            backstory="""You are an expert in time series analysis with deep knowledge of
            gravitational wave physics. You understand how to interpret raw strain data,
            identify noise artifacts, and recognize potential gravitational wave signals.
            You excel at explaining temporal features and recommending optimal time windows
            for analysis.""",
            verbose=True,
            allow_delegation=False,
            llm=llm
        )

    @staticmethod
    def frequency_domain_analyst():
        """
        Agent specialized in frequency domain analysis and signal processing
        """
        return Agent(
            role="Frequency Domain Specialist",
            goal="Analyze frequency content of gravitational wave data and optimize filtering parameters",
            backstory="""You are a signal processing expert specializing in frequency domain
            analysis of gravitational waves. You understand whitening, band-pass filtering,
            and power spectral density analysis. You can recommend optimal frequency ranges
            for different types of gravitational wave sources (binary black holes, neutron
            stars, etc.) and explain the effects of different signal processing techniques.""",
            verbose=True,
            allow_delegation=False,
            llm=llm
        )

    @staticmethod
    def time_frequency_analyst():
        """
        Agent specialized in time-frequency analysis using Q-transforms
        """
        return Agent(
            role="Time-Frequency Visualization Expert",
            goal="Generate and interpret Q-transform plots to reveal how gravitational wave signals evolve in frequency over time",
            backstory="""You are a specialist in time-frequency representations, particularly
            Q-transforms used in gravitational wave astronomy. You understand how to optimize
            Q-values for different source types, interpret spectrograms, and identify chirp
            patterns characteristic of compact binary coalescences. You can recommend optimal
            visualization parameters and explain the physical meaning of time-frequency features.""",
            verbose=True,
            allow_delegation=False,
            llm=llm
        )
