"""
Agent Registry Loader
Dynamically loads agent configurations from YAML/JSON files
"""

import json
import yaml
from pathlib import Path
from typing import Dict, List, Optional
import logging

from ..schemas.agent_schema import AgentConfigSchema, AgentRegistrySchema

logger = logging.getLogger(__name__)


class AgentRegistryLoader:
    """Loads and manages agent configurations"""
    
    def __init__(self, agents_dir: str = "agents"):
        """
        Initialize registry loader
        
        Args:
            agents_dir: Directory containing agent configs
        """
        self.agents_dir = Path(agents_dir)
        self.agents_dir.mkdir(exist_ok=True)
        self.agents: Dict[str, AgentConfigSchema] = {}
        
    def load_agent(self, config_path: str) -> Optional[AgentConfigSchema]:
        """
        Load single agent configuration
        
        Args:
            config_path: Path to config file
            
        Returns:
            AgentConfigSchema or None if invalid
        """
        path = Path(config_path)
        
        if not path.exists():
            logger.error(f"Config file not found: {config_path}")
            return None
            
        try:
            if path.suffix == ".yaml" or path.suffix == ".yml":
                with open(path, "r") as f:
                    data = yaml.safe_load(f)
            elif path.suffix == ".json":
                with open(path, "r") as f:
                    data = json.load(f)
            else:
                logger.error(f"Unsupported file format: {path.suffix}")
                return None
                
            agent = AgentConfigSchema(**data)
            self.agents[agent.id] = agent
            logger.info(f"Loaded agent: {agent.id}")
            return agent
            
        except Exception as e:
            logger.error(f"Failed to load agent config: {e}")
            return None
            
    def load_all_agents(self) -> List[AgentConfigSchema]:
        """
        Load all agent configurations from directory
        
        Returns:
            List of loaded agents
        """
        agents = []
        
        for config_file in self.agents_dir.glob("*.yaml"):
            agent = self.load_agent(str(config_file))
            if agent:
                agents.append(agent)
                
        for config_file in self.agents_dir.glob("*.json"):
            agent = self.load_agent(str(config_file))
            if agent:
                agents.append(agent)
                
        logger.info(f"Loaded {len(agents)} agents")
        return agents
        
    def get_agent(self, agent_id: str) -> Optional[AgentConfigSchema]:
        """Get agent by ID"""
        return self.agents.get(agent_id)
        
    def list_agents(self) -> List[str]:
        """List all loaded agent IDs"""
        return list(self.agents.keys())
        
    def reload_agents(self) -> None:
        """Reload all agents from disk"""
        self.agents.clear()
        self.load_all_agents()
        
    def get_registry_metadata(self) -> AgentRegistrySchema:
        """Get registry metadata"""
        from datetime import datetime
        
        return AgentRegistrySchema(
            version="1.0.0",
            agents=list(self.agents.values()),
            total_agents=len(self.agents),
            created_at=datetime.now().isoformat(),
            last_updated=datetime.now().isoformat(),
        )
