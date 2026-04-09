# Переключай импорт между уровнями:
# from api.views.fbv import ...       ← Level 2
# from api.views.cbv import ...       ← Level 3
# from api.views.mixins import ...    ← Level 4
# from api.views.generics import ...  ← Level 5 (активен)

from api.views.generics import (
    ProductListAPIView,
    ProductDetailAPIView,
    CategoryListAPIView,
    CategoryDetailAPIView,
    CategoryProductsAPIView,
)
