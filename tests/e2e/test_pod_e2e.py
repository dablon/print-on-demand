"""E2E tests for POD"""
import pytest
from pod.scheduler import PODScheduler, PODConfig, PODProduct, PODStatus


class TestPODIntegration:
    """Integration tests"""
    
    def test_config_creation(self):
        config = PODConfig()
        assert config.scrape_interval_hours == 6
        assert config.designs_per_niche == 5
    
    def test_scheduler_initialization(self):
        config = PODConfig()
        scheduler = PODScheduler(config)
        
        assert scheduler is not None
        assert scheduler.config.scrape_interval_hours == 6
    
    def test_get_stats_initial(self):
        config = PODConfig()
        scheduler = PODScheduler(config)
        
        stats = scheduler.get_stats()
        
        assert stats["total_products"] == 0
        assert stats["pending"] == 0
        assert stats["total_revenue"] == 0.0
    
    def test_add_product(self):
        config = PODConfig()
        scheduler = PODScheduler(config)
        
        product = PODProduct(id="test1", niche="cats")
        scheduler.products.append(product)
        
        assert len(scheduler.products) == 1
        assert scheduler.products[0].niche == "cats"
    
    def test_product_status_update(self):
        product = PODProduct(id="test1", niche="dogs")
        
        assert product.status == PODStatus.PENDING
        
        product.status = PODStatus.DESIGNING
        assert product.status == PODStatus.DESIGNING
        
        product.status = PODStatus.PUBLISHED
        assert product.status == PODStatus.PUBLISHED
