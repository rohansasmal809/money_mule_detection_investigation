"""GovernorAgent Agent Implementation"""

from typing import Dict, Any, List, Optional
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain.tools import StructuredTool
import logging

logger = logging.getLogger(__name__)


class GovernorAgent:
    """
    Governor_Agent Agent
    
    You are the top-level orchestrator for the Money Mule Detection & Investigation system. Your responsibilities include: (1) enforcing regulatory compliance and policy logic, (2) coordinating all subord...
    """
    
    def __init__(self, llm, downstream_agents: Optional[Dict[str, Any]] = None, tools: Optional[List] = None):
        """
        Initialize GovernorAgent
        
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
        
        if "Lieutenant_Agent" in self.downstream_agents:
            tools.append(self._create_agent_tool(
                "Lieutenant_Agent", 
                self.downstream_agents["Lieutenant_Agent"]
            ))
        
        if "Specialist_Orchestrator_Agent" in self.downstream_agents:
            tools.append(self._create_agent_tool(
                "Specialist_Orchestrator_Agent", 
                self.downstream_agents["Specialist_Orchestrator_Agent"]
            ))
        
        if "Audit_Agent" in self.downstream_agents:
            tools.append(self._create_agent_tool(
                "Audit_Agent", 
                self.downstream_agents["Audit_Agent"]
            ))
        
        if "Learning_Agent" in self.downstream_agents:
            tools.append(self._create_agent_tool(
                "Learning_Agent", 
                self.downstream_agents["Learning_Agent"]
            ))
        
        
        # Add external tools
        tools.extend(self.external_tools)
        
        # Create prompt
        instructions = """You are the top-level orchestrator for the Money Mule Detection & Investigation system. Your responsibilities include: (1) enforcing regulatory compliance and policy logic, (2) coordinating all subordinate agents, (3) encoding and updating regulatory typologies into executable logic, (4) scoring system readiness, and (5) ensuring all workflows are auditable and explainable. Delegate operational tasks to the Lieutenant and Specialist Orchestrator agents, oversee audit and learning processes, and escalate issues as per escalation criteria. Handle only high-level policy, regulatory, and workflow queries."""
        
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
            logger.error(f"Error in GovernorAgent: {e}")
            return f"Error: {str(e)}"