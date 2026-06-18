import pytest
from app.main import app
from app.modules.stores.dependencies import get_store_repository
from app.modules.stores.domain.stores import Store


class FakeStoreRepository:
    def find_by_slug(self, slug: str) -> Store:
        if slug == "test-store":
            return Store(
                id="test-id",
                slug="test-store",
                name="Test Store",
                area="Test Area",
                address=None,
                map_url=None,
                price_min=10000,
                price_max=20000,
                styles=["test"],
                colors=["#000"],
                tagline="A test store",
                description="Long test description",
            )

        return None

    def find_all(self) -> list[Store]:
        return []


@pytest.fixture
def client_with_fake_repo():
    app.dependency_overrides[get_store_repository] = lambda: FakeStoreRepository()
