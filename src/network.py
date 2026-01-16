"""
money_mule_detection_investigation Network

Auto-generated from HOCON configuration.
"""

import os
from typing import Dict, Any, List, Optional
from langchain_openai import ChatOpenAI, AzureChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_google_genai import ChatGoogleGenerativeAI
import logging

# Import agents

from .agents.governor__agent import GovernorAgent

from .agents.lieutenant__agent import LieutenantAgent

from .agents.specialist__orchestrator__agent import SpecialistOrchestratorAgent

from .agents.audit__agent import AuditAgent

from .agents.learning__agent import LearningAgent

from .agents.signal__ingestion__agent import SignalIngestionAgent

from .agents.detection__agent import DetectionAgent

from .agents.enrichment__agent import EnrichmentAgent

from .agents.classification__agent import ClassificationAgent

from .agents.execution__agent import ExecutionAgent

from .agents.s_a_r__generator__agent import SarGeneratorAgent

from .agents.silent__eight__integration__agent import SilentEightIntegrationAgent

from .agents.bio_catch__device__intelligence__agent import BiocatchDeviceIntelligenceAgent

from .agents.investigation__agent import InvestigationAgent

from .agents.recommendation__agent import RecommendationAgent

from .agents.graph_d_b__network__analysis__agent import GraphdbNetworkAnalysisAgent

from .agents.k_y_c__sanctions__integration__agent import KycSanctionsIntegrationAgent

from .agents.scoring__agent import ScoringAgent

from .agents.go_a_m_l__integration__agent import GoamlIntegrationAgent


# Import tools


logger = logging.getLogger(__name__)


class MoneyMuleDetectionInvestigationNetwork:
    """money_mule_detection_investigation multi-agent network"""
    
    def __init__(
        self,
        llm_provider: str = "openai",
        model_name: str = "gpt-4o",
        api_key: Optional[str] = None
    ):
        """
        Initialize network
        
        Args:
            llm_provider: LLM provider (openai, azure, anthropic, google)
            model_name: Model name
            api_key: Optional API key (defaults to environment variable)
        """
        self.llm = self._create_llm(llm_provider, model_name, api_key)
        self.agents = {}
        self.tools = {}
        
        # Initialize network
        self._init_tools()
        self._init_agents()
        
    def _create_llm(self, provider: str, model_name: str, api_key: Optional[str]):
        """Create LLM instance"""
        if provider == "openai":
            return ChatOpenAI(
                model=model_name,
                api_key=api_key or os.getenv("OPENAI_API_KEY"),
                temperature=0.7
            )
        elif provider == "azure":
            return AzureChatOpenAI(
                model=model_name,
                api_key=api_key or os.getenv("AZURE_OPENAI_API_KEY"),
                azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
                api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview"),
                temperature=0.7
            )
        elif provider == "anthropic":
            return ChatAnthropic(
                model=model_name,
                api_key=api_key or os.getenv("ANTHROPIC_API_KEY"),
                temperature=0.7
            )
        elif provider == "google":
            return ChatGoogleGenerativeAI(
                model=model_name,
                google_api_key=api_key or os.getenv("GOOGLE_API_KEY"),
                temperature=0.7
            )
        else:
            raise ValueError(f"Unsupported LLM provider: {provider}")
    
    def _init_tools(self):
        """Initialize external tools"""
        
    
    def _init_agents(self):
        """Initialize agents in dependency order (bottom-up)"""
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        self.agents["Silent_Eight_Integration_Agent"] = SilentEightIntegrationAgent(
            llm=self.llm,
            tools=[self.tools.get(t) for t in [] if t in self.tools]
        )
        
        
        
        
        self.agents["BioCatch_Device_Intelligence_Agent"] = BiocatchDeviceIntelligenceAgent(
            llm=self.llm,
            tools=[self.tools.get(t) for t in [] if t in self.tools]
        )
        
        
        
        
        
        
        
        
        self.agents["GraphDB_Network_Analysis_Agent"] = GraphdbNetworkAnalysisAgent(
            llm=self.llm,
            tools=[self.tools.get(t) for t in [] if t in self.tools]
        )
        
        
        
        
        self.agents["KYC_Sanctions_Integration_Agent"] = KycSanctionsIntegrationAgent(
            llm=self.llm,
            tools=[self.tools.get(t) for t in [] if t in self.tools]
        )
        
        
        
        
        
        
        self.agents["goAML_Integration_Agent"] = GoamlIntegrationAgent(
            llm=self.llm,
            tools=[self.tools.get(t) for t in [] if t in self.tools]
        )
        
        
        
        
        
        
        
        
        downstream = {}
        tool_list = []
        
        
        downstream["Specialist_Orchestrator_Agent"] = self.agents.get("Specialist_Orchestrator_Agent")
        
        
        
        downstream["Learning_Agent"] = self.agents.get("Learning_Agent")
        
        
        
        self.agents["Lieutenant_Agent"] = LieutenantAgent(
            llm=self.llm,
            downstream_agents=downstream,
            tools=tool_list
        )
        
        
        
        
        downstream = {}
        tool_list = []
        
        
        downstream["Signal_Ingestion_Agent"] = self.agents.get("Signal_Ingestion_Agent")
        
        
        
        downstream["Detection_Agent"] = self.agents.get("Detection_Agent")
        
        
        
        downstream["Scoring_Agent"] = self.agents.get("Scoring_Agent")
        
        
        
        downstream["Enrichment_Agent"] = self.agents.get("Enrichment_Agent")
        
        
        
        downstream["Investigation_Agent"] = self.agents.get("Investigation_Agent")
        
        
        
        downstream["Classification_Agent"] = self.agents.get("Classification_Agent")
        
        
        
        downstream["Recommendation_Agent"] = self.agents.get("Recommendation_Agent")
        
        
        
        downstream["Execution_Agent"] = self.agents.get("Execution_Agent")
        
        
        
        downstream["SAR_Generator_Agent"] = self.agents.get("SAR_Generator_Agent")
        
        
        
        self.agents["Specialist_Orchestrator_Agent"] = SpecialistOrchestratorAgent(
            llm=self.llm,
            downstream_agents=downstream,
            tools=tool_list
        )
        
        
        
        
        downstream = {}
        tool_list = []
        
        
        downstream["Silent_Eight_Integration_Agent"] = self.agents.get("Silent_Eight_Integration_Agent")
        
        
        
        self.agents["Audit_Agent"] = AuditAgent(
            llm=self.llm,
            downstream_agents=downstream,
            tools=tool_list
        )
        
        
        
        
        downstream = {}
        tool_list = []
        
        
        downstream["Silent_Eight_Integration_Agent"] = self.agents.get("Silent_Eight_Integration_Agent")
        
        
        
        self.agents["Learning_Agent"] = LearningAgent(
            llm=self.llm,
            downstream_agents=downstream,
            tools=tool_list
        )
        
        
        
        
        downstream = {}
        tool_list = []
        
        
        downstream["KYC_Sanctions_Integration_Agent"] = self.agents.get("KYC_Sanctions_Integration_Agent")
        
        
        
        downstream["BioCatch_Device_Intelligence_Agent"] = self.agents.get("BioCatch_Device_Intelligence_Agent")
        
        
        
        downstream["GraphDB_Network_Analysis_Agent"] = self.agents.get("GraphDB_Network_Analysis_Agent")
        
        
        
        self.agents["Signal_Ingestion_Agent"] = SignalIngestionAgent(
            llm=self.llm,
            downstream_agents=downstream,
            tools=tool_list
        )
        
        
        
        
        downstream = {}
        tool_list = []
        
        
        downstream["Silent_Eight_Integration_Agent"] = self.agents.get("Silent_Eight_Integration_Agent")
        
        
        
        self.agents["Detection_Agent"] = DetectionAgent(
            llm=self.llm,
            downstream_agents=downstream,
            tools=tool_list
        )
        
        
        
        
        downstream = {}
        tool_list = []
        
        
        downstream["KYC_Sanctions_Integration_Agent"] = self.agents.get("KYC_Sanctions_Integration_Agent")
        
        
        
        downstream["BioCatch_Device_Intelligence_Agent"] = self.agents.get("BioCatch_Device_Intelligence_Agent")
        
        
        
        downstream["GraphDB_Network_Analysis_Agent"] = self.agents.get("GraphDB_Network_Analysis_Agent")
        
        
        
        self.agents["Enrichment_Agent"] = EnrichmentAgent(
            llm=self.llm,
            downstream_agents=downstream,
            tools=tool_list
        )
        
        
        
        
        downstream = {}
        tool_list = []
        
        
        downstream["GraphDB_Network_Analysis_Agent"] = self.agents.get("GraphDB_Network_Analysis_Agent")
        
        
        
        self.agents["Classification_Agent"] = ClassificationAgent(
            llm=self.llm,
            downstream_agents=downstream,
            tools=tool_list
        )
        
        
        
        
        downstream = {}
        tool_list = []
        
        
        downstream["Silent_Eight_Integration_Agent"] = self.agents.get("Silent_Eight_Integration_Agent")
        
        
        
        self.agents["Execution_Agent"] = ExecutionAgent(
            llm=self.llm,
            downstream_agents=downstream,
            tools=tool_list
        )
        
        
        
        
        downstream = {}
        tool_list = []
        
        
        downstream["goAML_Integration_Agent"] = self.agents.get("goAML_Integration_Agent")
        
        
        
        self.agents["SAR_Generator_Agent"] = SarGeneratorAgent(
            llm=self.llm,
            downstream_agents=downstream,
            tools=tool_list
        )
        
        
        
        
        
        
        
        
        downstream = {}
        tool_list = []
        
        
        downstream["Enrichment_Agent"] = self.agents.get("Enrichment_Agent")
        
        
        
        self.agents["Investigation_Agent"] = InvestigationAgent(
            llm=self.llm,
            downstream_agents=downstream,
            tools=tool_list
        )
        
        
        
        
        downstream = {}
        tool_list = []
        
        
        downstream["Silent_Eight_Integration_Agent"] = self.agents.get("Silent_Eight_Integration_Agent")
        
        
        
        self.agents["Recommendation_Agent"] = RecommendationAgent(
            llm=self.llm,
            downstream_agents=downstream,
            tools=tool_list
        )
        
        
        
        
        
        
        
        
        downstream = {}
        tool_list = []
        
        
        downstream["Silent_Eight_Integration_Agent"] = self.agents.get("Silent_Eight_Integration_Agent")
        
        
        
        self.agents["Scoring_Agent"] = ScoringAgent(
            llm=self.llm,
            downstream_agents=downstream,
            tools=tool_list
        )
        
        
        
        
        
        
        downstream = {}
        tool_list = []
        
        
        downstream["Lieutenant_Agent"] = self.agents.get("Lieutenant_Agent")
        
        
        
        downstream["Specialist_Orchestrator_Agent"] = self.agents.get("Specialist_Orchestrator_Agent")
        
        
        
        downstream["Audit_Agent"] = self.agents.get("Audit_Agent")
        
        
        
        downstream["Learning_Agent"] = self.agents.get("Learning_Agent")
        
        
        
        self.agents["Governor_Agent"] = GovernorAgent(
            llm=self.llm,
            downstream_agents=downstream,
            tools=tool_list
        )
        
        logger.info("Network initialized successfully")
    
    def query(self, user_query: str, chat_history: Optional[List] = None) -> str:
        """
        Query the network
        
        Args:
            user_query: User query
            chat_history: Optional chat history
            
        Returns:
            Network response
        """
        top_agent = self.agents["Governor_Agent"]
        return top_agent.invoke(user_query, chat_history)
    
    def get_sample_queries(self) -> List[str]:
        """Get sample queries for this network"""
        return ['Run a real-time investigation on all cross-border transactions over AED 50,000 in the last 24 hours between ABC Bank and Emirates NBD, flagging and classifying potential money mule accounts, and generate a prioritized list of cases for analyst review with full evidence packages and persona classification.', 'Audit and summarize all automated account closures and overrides performed by the system in the past week, highlighting any cases where the zero-error policy was triggered, and provide a compliance-ready report with full audit trails for regulatory review.', 'Draft and file Suspicious Activity Reports (SARs) for all high-risk accounts linked to recent scam typologies (e.g., investment fraud, romance scams) detected in the last 48 hours, ensuring narratives are enriched with behavioral, device, and network graph intelligence, and confirm goAML submission within regulatory deadlines.']