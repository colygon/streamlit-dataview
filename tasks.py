"""
CrewAI Tasks for Gravitational Wave Data Analysis
"""

from crewai import Task


class GWVisualizationTasks:
    """
    Collection of tasks for gravitational wave data visualization agents
    """

    @staticmethod
    def analyze_time_series(agent, detector, gps_time, time_window):
        """
        Task for time series analysis
        """
        return Task(
            description=f"""Analyze the gravitational wave time series data from detector {detector}
            at GPS time {gps_time} over a {time_window} second window.

            Your analysis should include:
            1. Assessment of data quality in the selected time window
            2. Identification of any visible transient signals or noise artifacts
            3. Recommendations for optimal time window adjustment if needed
            4. General interpretation of the raw strain data characteristics

            Provide your analysis in a clear, concise format suitable for display in the application.""",
            agent=agent,
            expected_output="""A detailed analysis of the time series data including data quality
            assessment, signal identification, and recommendations."""
        )

    @staticmethod
    def optimize_frequency_parameters(agent, event_type, current_freq_range):
        """
        Task for frequency domain parameter optimization
        """
        return Task(
            description=f"""Analyze the current frequency filtering parameters for a {event_type} event.
            Current band-pass range: {current_freq_range} Hz.

            Your analysis should include:
            1. Evaluation of whether the current frequency range is optimal for this event type
            2. Recommendations for whitening and band-pass filtering parameters
            3. Explanation of why these parameters are suitable for the gravitational wave source
            4. Potential alternative frequency ranges to consider

            Consider that:
            - Binary black hole mergers typically have signals in 20-400 Hz range
            - Binary neutron star mergers have signals in 10-2000 Hz range
            - Different frequency ranges reveal different aspects of the signal""",
            agent=agent,
            expected_output="""Frequency parameter recommendations with scientific justification
            for the specific event type."""
        )

    @staticmethod
    def interpret_qtransform(agent, event_type, q_value, time_window):
        """
        Task for Q-transform interpretation
        """
        return Task(
            description=f"""Interpret the Q-transform visualization for a {event_type} event
            with Q-value {q_value} over {time_window} seconds.

            Your interpretation should include:
            1. Analysis of the time-frequency structure visible in the Q-transform
            2. Identification of any chirp patterns or characteristic features
            3. Assessment of whether the Q-value is optimal for this source type
            4. Recommendations for Q-value adjustment if needed
            5. Physical interpretation of observed time-frequency features

            Consider that:
            - Lower Q values (5-20) work better for binary black hole mergers
            - Higher Q values (80-120) work better for binary neutron star mergers
            - The Q-value affects the time-frequency resolution trade-off""",
            agent=agent,
            expected_output="""Interpretation of Q-transform features with recommendations
            for optimal visualization parameters."""
        )

    @staticmethod
    def comprehensive_event_analysis(agent, detector, event_name, gps_time):
        """
        Task for comprehensive multi-agent event analysis
        """
        return Task(
            description=f"""Provide a comprehensive analysis of gravitational wave event {event_name}
            observed by detector {detector} at GPS time {gps_time}.

            Synthesize insights from:
            1. Time domain characteristics
            2. Frequency domain properties
            3. Time-frequency evolution

            Your comprehensive report should:
            - Summarize the key features of this gravitational wave event
            - Explain what makes this detection scientifically interesting
            - Provide context about the astrophysical source
            - Offer recommendations for optimal visualization parameters
            - Suggest additional analyses that could provide further insights""",
            agent=agent,
            expected_output="""A comprehensive analysis report synthesizing multiple perspectives
            on the gravitational wave event."""
        )
