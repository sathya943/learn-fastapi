from typing import Annotated

from pydantic import BaseModel, Field
from uuid import UUID



class Product(BaseModel):
    id: UUID
    sku: Annotated[str, 
                   Field(min_length=6,
                        max_length=30,
                        title="SKU", 
                        description="Stock Keeping Unit",
                        examples=["734-hjd-378-3d", 'asdasd-asdad'],
                        )
                   ]
    name: str
     