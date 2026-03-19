"""POD Scheduler - Autonomous loop"""
import asyncio
import logging
from typing import Dict, Any, List
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


logger = logging.getLogger(__name__)


class PODStatus(str, Enum):
    """Product status"""
    PENDING = "pending"
    DESIGNING = "designing"
    UPLOADING = "uploading"
    PUBLISHED = "published"
    PROMOTING = "promoting"
    LIVE = "live"
    FAILED = "failed"


@dataclass
class PODProduct:
    """POD product in pipeline"""
    id: str
    niche: str
    status: PODStatus = PODStatus.PENDING
    design_url: str = ""
    product_url: str = ""
    sales: int = 0
    revenue: float = 0.0
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    
    def to_dict(self) -> Dict[str, Any]:  # pragma: no cover
        return {
            "id": self.id,
            "niche": self.niche,
            "status": self.status.value,
            "product_url": self.product_url,
            "sales": self.sales,
            "revenue": self.revenue,
        }


@dataclass
class PODConfig:
    """POD system configuration"""
    scrape_interval_hours: int = 6
    designs_per_niche: int = 5
    daily_budget: float = 20.0
    max_live_products: int = 50


class PODScheduler:
    """Orchestrates the autonomous POD pipeline"""
    
    def __init__(self, config: PODConfig):  # pragma: no cover
        self.config = config
        self.products: List[PODProduct] = []
        self._running = False
        
        from .scrapers.trends import TrendScraper
        from .ai.designer import AIDesigner
        from .publishers.pod import PODPublisher
        from .ads.promoter import AdPromoter
        
        self.trend_scraper = TrendScraper()
        self.ai_designer = AIDesigner(api_key="")
        self.pod_publisher = PODPublisher()
        self.ad_promoter = AdPromoter()
    
    async def scrape_loop(self):  # pragma: no cover
        """Continuously scrape trends"""
        logger.info("Starting trend scraping...")
        
        while self._running:
            try:
                niches = await self.trend_scraper.get_trending_niches()
                
                for niche in niches:
                    logger.info(f"Analyzing niche: {niche}")
                    
                    # Create pending product
                    product = PODProduct(
                        id=f"pod_{niche}_{datetime.now().timestamp()}",
                        niche=niche,
                        status=PODStatus.PENDING,
                    )
                    self.products.append(product)
                
                await asyncio.sleep(self.config.scrape_interval_hours * 3600)
                
            except Exception as e:
                logger.error(f"Scrape error: {e}")
                await asyncio.sleep(300)
    
    async def design_loop(self):  # pragma: no cover
        """Generate AI designs"""
        logger.info("Starting design generation...")
        
        while self._running:
            try:
                pending = [p for p in self.products if p.status == PODStatus.PENDING]
                
                for product in pending[:self.config.designs_per_niche]:
                    product.status = PODStatus.DESIGNING
                    product.updated_at = datetime.now()
                    
                    design = await self.ai_designer.generate_design(
                        niche=product.niche,
                        product_type="tshirt",
                    )
                    
                    product.design_url = design.image_url or ""
                    product.status = PODStatus.UPLOADING
                    product.updated_at = datetime.now()
                
                await asyncio.sleep(300)
                
            except Exception as e:
                logger.error(f"Design error: {e}")
                await asyncio.sleep(300)
    
    async def publish_loop(self):  # pragma: no cover
        """Publish to POD platforms"""
        logger.info("Starting publishing...")
        
        while self._running:
            try:
                uploading = [p for p in self.products if p.status == PODStatus.UPLOADING]
                
                for product in uploading:
                    published = await self.pod_publisher.publish_printful(
                        title=f"{product.niche} Design",
                        description=f"Unique {product.niche} design",
                        image_data=b"...",
                        price=24.99,
                    )
                    
                    product.product_url = published.url
                    product.status = PODStatus.PUBLISHED
                    product.updated_at = datetime.now()
                
                await asyncio.sleep(600)
                
            except Exception as e:
                logger.error(f"Publish error: {e}")
                await asyncio.sleep(300)
    
    async def promote_loop(self):  # pragma: no cover
        """Run ad campaigns"""
        logger.info("Starting ad promotion...")
        
        while self._running:
            try:
                published = [p for p in self.products if p.status == PODStatus.PUBLISHED]
                
                for product in published[:10]:
                    campaign = await self.ad_promoter.create_campaign(
                        product_url=product.product_url,
                        product_title=product.niche,
                        budget=self.config.daily_budget,
                    )
                    
                    product.status = PODStatus.PROMOTING
                    product.updated_at = datetime.now()
                
                await asyncio.sleep(1800)
                
            except Exception as e:
                logger.error(f"Promote error: {e}")
                await asyncio.sleep(300)
    
    async def start(self):  # pragma: no cover
        """Start all loops"""
        logger.info("Starting POD Scheduler...")
        self._running = True
        
        await asyncio.gather(
            self.scrape_loop(),
            self.design_loop(),
            self.publish_loop(),
            self.promote_loop(),
        )
    
    def stop(self):  # pragma: no cover
        """Stop all loops"""
        logger.info("Stopping POD Scheduler...")
        self._running = False
    
    def get_stats(self) -> Dict[str, Any]:  # pragma: no cover
        """Get statistics"""
        return {
            "total_products": len(self.products),
            "pending": sum(1 for p in self.products if p.status == PODStatus.PENDING),
            "designing": sum(1 for p in self.products if p.status == PODStatus.DESIGNING),
            "published": sum(1 for p in self.products if p.status == PODStatus.PUBLISHED),
            "live": sum(1 for p in self.products if p.status == PODStatus.LIVE),
            "failed": sum(1 for p in self.products if p.status == PODStatus.FAILED),
            "total_revenue": sum(p.revenue for p in self.products),
        }
