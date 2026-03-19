"""Unit tests for POD"""
import pytest
from datetime import datetime
from pod.scrapers.trends import TrendScraper, TrendItem
from pod.ai.designer import AIDesigner, GeneratedDesign
from pod.publishers.pod import PODPublisher, PublishedProduct
from pod.ads.promoter import AdPromoter, AdCampaign


class TestTrendItem:
    """Tests for TrendItem"""
    
    def test_creation(self):
        item = TrendItem(
            id="test1",
            platform="etsy",
            title="Test Product",
            category="T-Shirt",
            price=24.99,
            sales_count=100,
            rating=4.5,
            keywords=["funny", "cat"],
            image_url="https://test.com/img.jpg",
            url="https://test.com",
            discovered_at=datetime.now(),
        )
        
        assert item.id == "test1"
        assert item.platform == "etsy"
        assert item.price == 24.99
        assert len(item.keywords) == 2
    
    def test_to_dict(self):
        item = TrendItem(
            id="test1",
            platform="etsy",
            title="Test",
            category="T-Shirt",
            price=20.0,
            sales_count=50,
            rating=4.0,
            keywords=[],
            image_url="",
            url="",
            discovered_at=datetime(2026, 3, 15),
        )
        
        data = item.to_dict()
        assert data["id"] == "test1"
        assert data["price"] == 20.0


class TestTrendScraper:
    """Tests for TrendScraper"""
    
    @pytest.mark.asyncio
    async def test_scrape_etsy(self):
        scraper = TrendScraper()
        results = await scraper.scrape_etsy(keywords=["cat"], limit=10)
        
        assert isinstance(results, list)
        assert len(results) <= 10
    
    @pytest.mark.asyncio
    async def test_get_trending_niches(self):
        scraper = TrendScraper()
        niches = await scraper.get_trending_niches()
        
        assert isinstance(niches, list)
        assert len(niches) > 0


class TestGeneratedDesign:
    """Tests for GeneratedDesign"""
    
    def test_creation(self):
        design = GeneratedDesign(
            id="d1",
            prompt="A cat design",
            image_url="https://test.com/img.png",
            image_data=b"...",
            product_type="tshirt",
            niche="cats",
            created_at=datetime.now(),
            cost=0.04,
        )
        
        assert design.id == "d1"
        assert design.cost == 0.04


class TestAIDesigner:
    """Tests for AIDesigner"""
    
    @pytest.mark.asyncio
    async def test_generate_design(self):
        designer = AIDesigner(api_key="test")
        design = await designer.generate_design(niche="cats", product_type="tshirt")
        
        assert design is not None
        assert design.niche == "cats"
        assert design.product_type == "tshirt"
    
    @pytest.mark.asyncio
    async def test_generate_variations(self):
        designer = AIDesigner(api_key="test")
        variations = await designer.generate_variations("base1", count=3)
        
        assert len(variations) == 3


class TestPublishedProduct:
    """Tests for PublishedProduct"""
    
    def test_creation(self):
        product = PublishedProduct(
            id="p1",
            platform="printful",
            external_id="EXT123",
            url="https://test.com/product",
            title="Test Product",
            price=24.99,
            status="published",
            created_at=datetime.now(),
            sales=10,
            revenue=249.90,
        )
        
        assert product.platform == "printful"
        assert product.sales == 10
        assert product.revenue == 249.90


class TestAdCampaign:
    """Tests for AdCampaign"""
    
    def test_creation(self):
        campaign = AdCampaign(
            id="c1",
            platform="facebook",
            product_url="https://test.com",
            budget=10.0,
            impressions=1000,
            clicks=50,
            conversions=5,
            spend=25.0,
        )
        
        assert campaign.platform == "facebook"
        assert campaign.ctr == 0.05
    
    def test_ctr_calculation(self):
        campaign = AdCampaign(
            id="c1",
            platform="facebook",
            product_url="https://test.com",
            budget=10.0,
            impressions=1000,
            clicks=0,
        )
        
        assert campaign.ctr == 0


class TestPODPublisher:
    """Tests for PODPublisher"""
    
    @pytest.mark.asyncio
    async def test_publish_printful(self):
        publisher = PODPublisher(printful_key="test")
        product = await publisher.publish_printful(
            title="Test",
            description="Test desc",
            image_data=b"test",
            price=24.99,
        )
        
        assert product.platform == "printful"
        assert product.status == "published"
    
    @pytest.mark.asyncio
    async def test_get_sales(self):
        publisher = PODPublisher()
        stats = await publisher.get_sales("printful")
        
        assert "total_sales" in stats
        assert "total_revenue" in stats


class TestAdPromoter:
    """Tests for AdPromoter"""
    
    @pytest.mark.asyncio
    async def test_create_campaign(self):
        promoter = AdPromoter(facebook_token="test")
        campaign = await promoter.create_campaign(
            product_url="https://test.com",
            product_title="Test",
            budget=10.0,
        )
        
        assert campaign.platform == "facebook"
        assert campaign.budget == 10.0
    
    @pytest.mark.asyncio
    async def test_get_campaign_stats(self):
        promoter = AdPromoter()
        stats = await promoter.get_campaign_stats("c1")
        
        assert "impressions" in stats
        assert "clicks" in stats
