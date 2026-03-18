"""
Agent Schema Definitions
Pydantic models for agent configuration and validation
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from enum import Enum


class DomainEnum(str, Enum):
    """Supported agent domains"""
    SPORTS = "sports"
    FINANCE = "finance"
    POLITICS = "politics"
    ENTERTAINMENT = "entertainment"
    CORPORATE = "corporate"
    HEALTH = "health"


class PlatformEnum(str, Enum):
    """Supported social platforms"""
    TELEGRAM = "telegram"
    INSTAGRAM = "instagram"
    TWITTER = "twitter"
    TIKTOK = "tiktok"
    YOUTUBE = "youtube"
    WHATSAPP = "whatsapp"


class PersonaSchema(BaseModel):
    """Persona configuration"""
    id: str
    name: str
    description: str
    personality_traits: List[str]
    tone: str
    language: str = "pt-BR"
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "football_commentator",
                "name": "Comentarista de Futebol",
                "description": "Especialista em análise tática de futebol",
                "personality_traits": ["apaixonado", "analítico", "entusiasta"],
                "tone": "entusiasmado",
                "language": "pt-BR"
            }
        }


class ContentPipelineSchema(BaseModel):
    """Content generation pipeline configuration"""
    ingestion_sources: List[str]
    processing_steps: List[str]
    output_formats: List[str]
    cache_ttl: int = 3600
    
    class Config:
        json_schema_extra = {
            "example": {
                "ingestion_sources": ["api", "rss", "webhook"],
                "processing_steps": ["sentiment_analysis", "highlight_detection", "comment_generation"],
                "output_formats": ["text", "video", "audio"],
                "cache_ttl": 3600
            }
        }


class VoiceSchema(BaseModel):
    """Voice configuration"""
    engine: str = "xtts-v2"
    voice_id: str
    language: str = "pt-BR"
    speed: float = 1.0
    pitch: float = 1.0
    
    class Config:
        json_schema_extra = {
            "example": {
                "engine": "xtts-v2",
                "voice_id": "sofia",
                "language": "pt-BR",
                "speed": 1.0,
                "pitch": 1.0
            }
        }


class AvatarSchema(BaseModel):
    """Avatar configuration"""
    engine: str = "liveportrait"
    avatar_id: str
    lipsync_enabled: bool = True
    animation_style: str = "natural"
    
    class Config:
        json_schema_extra = {
            "example": {
                "engine": "liveportrait",
                "avatar_id": "sofia",
                "lipsync_enabled": True,
                "animation_style": "natural"
            }
        }


class AgentConfigSchema(BaseModel):
    """Complete agent configuration"""
    id: str
    name: str
    domain: DomainEnum
    persona: PersonaSchema
    content_pipeline: ContentPipelineSchema
    platforms: List[PlatformEnum]
    voice: VoiceSchema
    avatar: AvatarSchema
    enabled: bool = True
    metadata: Optional[Dict[str, Any]] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "football_commentator_001",
                "name": "Comentarista de Futebol",
                "domain": "sports",
                "persona": {
                    "id": "football_commentator",
                    "name": "Comentarista",
                    "description": "Especialista em futebol",
                    "personality_traits": ["apaixonado", "analítico"],
                    "tone": "entusiasmado",
                    "language": "pt-BR"
                },
                "content_pipeline": {
                    "ingestion_sources": ["api", "rss"],
                    "processing_steps": ["sentiment_analysis"],
                    "output_formats": ["text", "video"],
                    "cache_ttl": 3600
                },
                "platforms": ["telegram", "instagram"],
                "voice": {
                    "engine": "xtts-v2",
                    "voice_id": "sofia",
                    "language": "pt-BR",
                    "speed": 1.0,
                    "pitch": 1.0
                },
                "avatar": {
                    "engine": "liveportrait",
                    "avatar_id": "sofia",
                    "lipsync_enabled": True,
                    "animation_style": "natural"
                },
                "enabled": True
            }
        }


class AgentRegistrySchema(BaseModel):
    """Agent registry metadata"""
    version: str
    agents: List[AgentConfigSchema]
    total_agents: int
    created_at: str
    last_updated: str
