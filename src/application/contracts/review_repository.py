from abc import ABC, abstractmethod
from src.domain.review import Review
class ReviewRepository(ABC):

    @abstractmethod
    async def get_reviews(
        self,
        asin: str
    ) -> list[Review]:
        pass