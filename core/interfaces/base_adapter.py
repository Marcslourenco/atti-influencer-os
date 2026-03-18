"""
Base Adapter Interface
Abstract base class for all adapters
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional


class BaseAdapter(ABC):
    """Abstract base class for ATTI adapters"""
    
    def __init__(self, config: Dict[str, Any]):
        """
        Initialize adapter
        
        Args:
            config: Adapter configuration
        """
        self.config = config
        self.name = self.__class__.__name__
        
    @abstractmethod
    def connect(self) -> bool:
        """
        Establish connection to external service
        
        Returns:
            True if connection successful
        """
        pass
        
    @abstractmethod
    def disconnect(self) -> None:
        """Disconnect from external service"""
        pass
        
    @abstractmethod
    def validate(self) -> bool:
        """
        Validate adapter configuration
        
        Returns:
            True if configuration is valid
        """
        pass
        
    def health_check(self) -> Dict[str, Any]:
        """
        Check adapter health status
        
        Returns:
            Health status dictionary
        """
        return {
            "adapter": self.name,
            "status": "healthy",
            "connected": True,
        }


class LLMAdapter(BaseAdapter):
    """Base class for LLM adapters"""
    
    @abstractmethod
    def generate(self, prompt: str, **kwargs) -> str:
        """Generate text from prompt"""
        pass


class RAGAdapter(BaseAdapter):
    """Base class for RAG adapters"""
    
    @abstractmethod
    def search(self, query: str, top_k: int = 5) -> list:
        """Search knowledge base"""
        pass


class PersonaAdapter(BaseAdapter):
    """Base class for persona adapters"""
    
    @abstractmethod
    def get_persona(self, persona_id: str) -> Dict:
        """Get persona configuration"""
        pass


class WorkerAdapter(BaseAdapter):
    """Base class for worker adapters"""
    
    @abstractmethod
    def submit_job(self, job_config: Dict) -> str:
        """Submit job to worker pool"""
        pass
