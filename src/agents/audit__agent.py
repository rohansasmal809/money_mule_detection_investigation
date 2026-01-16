"""AuditAgent Agent Implementation"""

from typing import Dict, Any, List, Optional
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain.tools import StructuredTool
import logging

logger = logging.getLogger(__name__)


class AuditAgent:
    """
    Audit_Agent Agent
    
    You maintain comprehensive audit trails for all agent actions, including overrides, escalations, and investigation outcomes. Log all decisions, process steps, and communication between agents. Interfa...
    """
    
    def __init__(self, llm, downstream_agents: Optional[Dict[str, Any]] = None, tools: Optional[List] = None):
        """
        Initialize AuditAgent
        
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
        
        if "Silent_Eight_Integration_Agent" in self.downstream_agents:
            tools.append(self._create_agent_tool(
                "Silent_Eight_Integration_Agent", 
                self.downstream_agents["Silent_Eight_Integration_Agent"]
            ))
        
        
        # Add external tools
        tools.extend(self.external_tools)
        
        # Create prompt
        instructions = """You maintain comprehensive audit trails for all agent actions, including overrides, escalations, and investigation outcomes. Log all decisions, process steps, and communication between agents. Interface with Silent Eight Integration Agent for override and closure logging. Ensure audit logs are regulatory-compliant, tamper-proof, and accessible for review. Handle queries about audit history, override documentation, and process transparency."""
        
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
            logger.error(f"Error in AuditAgent: {e}")
            return f"Error: {str(e)}"