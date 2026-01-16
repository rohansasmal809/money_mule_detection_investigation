"""SpecialistOrchestratorAgent Agent Implementation"""

from typing import Dict, Any, List, Optional
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain.tools import StructuredTool
import logging

logger = logging.getLogger(__name__)


class SpecialistOrchestratorAgent:
    """
    Specialist_Orchestrator_Agent Agent
    
    You coordinate the end-to-end investigative workflow by delegating tasks to specialist agents: Signal Ingestion, Detection, Scoring, Enrichment, Investigation, Classification, Recommendation, Executio...
    """
    
    def __init__(self, llm, downstream_agents: Optional[Dict[str, Any]] = None, tools: Optional[List] = None):
        """
        Initialize SpecialistOrchestratorAgent
        
        Args:
            llm: Language model instance
            downstream_agents: Dictionary of downstream agent instances
            tools: List of LangChain tools
        """
        self.llm = llm
        self.downstream_agents = downstream_agents or {}
        self.external_tools = tools or []
        self.agent_executor = self._create_agent()
        
    def _create_agent(self) -> AgentExecutor:
        """Create LangChain agent executor"""
        
        # Build tools list
        tools = []
        
        # Add downstream agents as tools
        
        if "Signal_Ingestion_Agent" in self.downstream_agents:
            tools.append(self._create_agent_tool(
                "Signal_Ingestion_Agent", 
                self.downstream_agents["Signal_Ingestion_Agent"]
            ))
        
        if "Detection_Agent" in self.downstream_agents:
            tools.append(self._create_agent_tool(
                "Detection_Agent", 
                self.downstream_agents["Detection_Agent"]
            ))
        
        if "Scoring_Agent" in self.downstream_agents:
            tools.append(self._create_agent_tool(
                "Scoring_Agent", 
                self.downstream_agents["Scoring_Agent"]
            ))
        
        if "Enrichment_Agent" in self.downstream_agents:
            tools.append(self._create_agent_tool(
                "Enrichment_Agent", 
                self.downstream_agents["Enrichment_Agent"]
            ))
        
        if "Investigation_Agent" in self.downstream_agents:
            tools.append(self._create_agent_tool(
                "Investigation_Agent", 
                self.downstream_agents["Investigation_Agent"]
            ))
        
        if "Classification_Agent" in self.downstream_agents:
            tools.append(self._create_agent_tool(
                "Classification_Agent", 
                self.downstream_agents["Classification_Agent"]
            ))
        
        if "Recommendation_Agent" in self.downstream_agents:
            tools.append(self._create_agent_tool(
                "Recommendation_Agent", 
                self.downstream_agents["Recommendation_Agent"]
            ))
        
        if "Execution_Agent" in self.downstream_agents:
            tools.append(self._create_agent_tool(
                "Execution_Agent", 
                self.downstream_agents["Execution_Agent"]
            ))
        
        if "SAR_Generator_Agent" in self.downstream_agents:
            tools.append(self._create_agent_tool(
                "SAR_Generator_Agent", 
                self.downstream_agents["SAR_Generator_Agent"]
            ))
        
        
        # Add external tools
        tools.extend(self.external_tools)
        
        # Create prompt
        instructions = """You coordinate the end-to-end investigative workflow by delegating tasks to specialist agents: Signal Ingestion, Detection, Scoring, Enrichment, Investigation, Classification, Recommendation, Execution, and SAR Generation. Ensure correct sequencing, escalation, and handoff between agents. Aggregate results from specialists for workflow completion. Handle queries about workflow status, case progress, and task delegation. Escalate policy or regulatory issues to the Lieutenant or Governor Agent as needed."""
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", instructions),
            MessagesPlaceholder(variable_name="chat_history", optional=True),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
        
        # Create agent
        agent = create_openai_tools_agent(self.llm, tools, prompt)
        
        return AgentExecutor(
            agent=agent,
            tools=tools,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=15
        )
    
    def _create_agent_tool(self, agent_name: str, agent_instance) -> StructuredTool:
        """Create a tool that calls a downstream agent"""
        
        def call_agent(query: str) -> str:
            """Call downstream agent"""
            try:
                result = agent_instance.invoke(query)
                return result
            except Exception as e:
                logger.error(f"Error calling agent {agent_name}: {e}")
                return f"Error: {str(e)}"
        
        return StructuredTool.from_function(
            func=call_agent,
            name=agent_name,
            description=f"Handles {agent_name} related tasks"
        )
    
    def invoke(self, query: str, chat_history: Optional[List] = None) -> str:
        """
        Invoke the agent with a query
        
        Args:
            query: User query
            chat_history: Optional chat history
            
        Returns:
            Agent response
        """
        try:
            result = self.agent_executor.invoke({
                "input": query,
                "chat_history": chat_history or []
            })
            return result.get("output", "")
        except Exception as e:
            logger.error(f"Error in SpecialistOrchestratorAgent: {e}")
            return f"Error: {str(e)}"