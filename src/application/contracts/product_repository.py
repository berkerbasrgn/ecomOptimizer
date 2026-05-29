from abc import ABC, abstractmethod

from src.domain.product import Product

class ProductRepository(ABC):

    @abstractmethod
    async def get_product(
        self,
        asin: str
    ) -> Product:
        pass    
    