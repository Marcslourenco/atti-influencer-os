"""
Monitoring and Metrics
Track agent performance and health
"""

from typing import Dict, Any
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class AgentMetrics:
    """Tracks metrics for a single agent"""
    
    def __init__(self, agent_id: str):
        """Initialize metrics for agent"""
        self.agent_id = agent_id
        self.total_requests = 0
        self.successful_requests = 0
        self.failed_requests = 0
        self.total_latency = 0.0
        self.created_at = datetime.now()
        
    def record_request(self, success: bool, latency: float) -> None:
        """Record a request"""
        self.total_requests += 1
        self.total_latency += latency
        
        if success:
            self.successful_requests += 1
        else:
            self.failed_requests += 1
            
    def get_metrics(self) -> Dict[str, Any]:
        """Get current metrics"""
        success_rate = (
            self.successful_requests / self.total_requests * 100
            if self.total_requests > 0 else 0
        )
        avg_latency = (
            self.total_latency / self.total_requests
            if self.total_requests > 0 else 0
        )
        
        return {
            "agent_id": self.agent_id,
            "total_requests": self.total_requests,
            "successful_requests": self.successful_requests,
            "failed_requests": self.failed_requests,
            "success_rate": success_rate,
            "avg_latency": avg_latency,
            "created_at": self.created_at.isoformat(),
        }


class PlatformMetrics:
    """Tracks metrics for the entire platform"""
    
    def __init__(self):
        """Initialize platform metrics"""
        self.agents: Dict[str, AgentMetrics] = {}
        self.created_at = datetime.now()
        
    def get_or_create_agent_metrics(self, agent_id: str) -> AgentMetrics:
        """Get or create metrics for agent"""
        if agent_id not in self.agents:
            self.agents[agent_id] = AgentMetrics(agent_id)
        return self.agents[agent_id]
        
    def record_request(self, agent_id: str, success: bool, latency: float) -> None:
        """Record request for agent"""
        metrics = self.get_or_create_agent_metrics(agent_id)
        metrics.record_request(success, latency)
        
    def get_platform_metrics(self) -> Dict[str, Any]:
        """Get platform-wide metrics"""
        total_requests = sum(m.total_requests for m in self.agents.values())
        total_successful = sum(m.successful_requests for m in self.agents.values())
        
        success_rate = (
            total_successful / total_requests * 100
            if total_requests > 0 else 0
        )
        
        return {
            "total_agents": len(self.agents),
            "total_requests": total_requests,
            "total_successful": total_successful,
            "success_rate": success_rate,
            "agents": {
                agent_id: metrics.get_metrics()
                for agent_id, metrics in self.agents.items()
            },
            "created_at": self.created_at.isoformat(),
        }
