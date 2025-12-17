"""
CrewAI Crew Configuration for Gravitational Wave Data Visualization
"""

from crewai import Crew, Process
from agents import GWVisualizationAgents
from tasks import GWVisualizationTasks


class GWVisualizationCrew:
    """
    Crew for coordinating gravitational wave data visualization agents
    """

    def __init__(self):
        self.agents = GWVisualizationAgents()
        self.tasks_manager = GWVisualizationTasks()

    def analyze_event(self, detector, event_name, gps_time, time_window, freq_range, q_value):
        """
        Run a comprehensive analysis of a gravitational wave event using all agents

        Args:
            detector: Detector name (e.g., 'H1', 'L1', 'V1')
            event_name: Event name (e.g., 'GW150914')
            gps_time: GPS timestamp of the event
            time_window: Time window in seconds
            freq_range: Frequency range tuple (min, max)
            q_value: Q-value for Q-transform

        Returns:
            Dictionary containing analysis results from all agents
        """
        # Initialize agents
        time_series_agent = self.agents.time_series_analyst()
        frequency_agent = self.agents.frequency_domain_analyst()
        time_freq_agent = self.agents.time_frequency_analyst()

        # Determine event type based on event name or provide generic
        event_type = self._determine_event_type(event_name)

        # Create tasks
        time_series_task = self.tasks_manager.analyze_time_series(
            agent=time_series_agent,
            detector=detector,
            gps_time=gps_time,
            time_window=time_window
        )

        frequency_task = self.tasks_manager.optimize_frequency_parameters(
            agent=frequency_agent,
            event_type=event_type,
            current_freq_range=freq_range
        )

        qtransform_task = self.tasks_manager.interpret_qtransform(
            agent=time_freq_agent,
            event_type=event_type,
            q_value=q_value,
            time_window=time_window
        )

        # Create and run crew
        crew = Crew(
            agents=[time_series_agent, frequency_agent, time_freq_agent],
            tasks=[time_series_task, frequency_task, qtransform_task],
            process=Process.sequential,
            verbose=True
        )

        result = crew.kickoff()

        return result

    def quick_analysis(self, detector, gps_time, time_window):
        """
        Run a quick time series analysis

        Args:
            detector: Detector name
            gps_time: GPS timestamp
            time_window: Time window in seconds

        Returns:
            Analysis result
        """
        time_series_agent = self.agents.time_series_analyst()

        task = self.tasks_manager.analyze_time_series(
            agent=time_series_agent,
            detector=detector,
            gps_time=gps_time,
            time_window=time_window
        )

        crew = Crew(
            agents=[time_series_agent],
            tasks=[task],
            process=Process.sequential,
            verbose=True
        )

        result = crew.kickoff()
        return result

    def optimize_visualization(self, event_type, freq_range, q_value, time_window):
        """
        Get recommendations for optimal visualization parameters

        Args:
            event_type: Type of gravitational wave event
            freq_range: Current frequency range
            q_value: Current Q-value
            time_window: Time window in seconds

        Returns:
            Dictionary with recommendations from frequency and time-frequency agents
        """
        frequency_agent = self.agents.frequency_domain_analyst()
        time_freq_agent = self.agents.time_frequency_analyst()

        freq_task = self.tasks_manager.optimize_frequency_parameters(
            agent=frequency_agent,
            event_type=event_type,
            current_freq_range=freq_range
        )

        qtransform_task = self.tasks_manager.interpret_qtransform(
            agent=time_freq_agent,
            event_type=event_type,
            q_value=q_value,
            time_window=time_window
        )

        crew = Crew(
            agents=[frequency_agent, time_freq_agent],
            tasks=[freq_task, qtransform_task],
            process=Process.sequential,
            verbose=True
        )

        result = crew.kickoff()
        return result

    def _determine_event_type(self, event_name):
        """
        Determine the type of gravitational wave event based on name
        """
        event_name_lower = event_name.lower()

        # Binary black hole mergers
        if any(x in event_name_lower for x in ['gw150914', 'gw151226', 'gw170104', 'gw170814']):
            return "Binary Black Hole Merger"

        # Binary neutron star merger
        if 'gw170817' in event_name_lower:
            return "Binary Neutron Star Merger"

        # Default
        return "Compact Binary Coalescence"
