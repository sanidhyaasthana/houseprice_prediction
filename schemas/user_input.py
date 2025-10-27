from pydantic import BaseModel, Field, computed_field, field_validator 
from typing import Annotated, Literal




tier_1 = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune"]
tier_2 = [
    "Jaipur", "Lucknow", "Indore", "Patna", "Surat", "Nagpur", "Coimbatore", "Bhopal", 
    "Vadodara", "Visakhapatnam", "Chandigarh", "Rajkot", "Ludhiana", "Agra", "Nashik"
]

# ✅ Pydantic model
class HouseInput(BaseModel):

    city: Annotated[str, Field(..., description="City where the property is located", example="Lucknow")]
    income_group: Annotated[Literal['low', 'mid', 'high'], Field(..., description="Buyer's income group")]

    bedrooms: Annotated[int, Field(..., gt=0,le=100, description="Number of bedrooms", example=3)]
    bathrooms: Annotated[int, Field(..., gt=0,le=100 ,description="Number of bathrooms", example=2)]
    living_area: Annotated[float, Field(..., gt=0,le=10000, description="Built-up area in sq ft", example=1200)]
    lot_area: Annotated[float, Field(..., gt=0,le=50000, description="Total plot area in sq ft", example=1800)]
    built_year: Annotated[int, Field(..., ge=1900, le=2025, description="Year of construction", example=2015)]

    schools_nearby: Annotated[int, Field(..., ge=0, description="Number of schools within 2 km", example=5)]
    distance_airport: Annotated[float, Field(..., gt=0, description="Distance to nearest airport in km", example=8.5)]
    postal_code: Annotated[str, Field(..., min_length=5, max_length=10, description="PIN code", example="226001")]

    # ✅ Computed Fields
    @computed_field
    @property
    def house_age(self) -> int:
        return 2025 - self.built_year

    @computed_field
    @property
    def living_area_renov(self) -> float:
        return self.living_area * 0.98  # assumed renovated estimate

    @computed_field
    @property
    def lot_area_renov(self) -> float:
        return self.lot_area * 0.95

    @computed_field
    @property
    def city_tier(self) -> int:
        if self.city in tier_1:
            return 1
        elif self.city in tier_2:
            return 2
        return 3
    
    @field_validator("city")
    @classmethod
    def normalize_city(cls, value: str)-> str:
        return value.strip().title()