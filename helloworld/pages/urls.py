from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    HomePageView, AboutPageView, ContactPageView, ProductIndexView, ProductShowView,
    ProductCreateView, ProductListView, ProductViewSet, CommentViewSet
)

# API Router for REST endpoints
router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='api-product')
router.register(r'comments', CommentViewSet, basename='api-comment')

urlpatterns =[
    # Web views (MVT pattern)
    path('', HomePageView.as_view(), name='home'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('contact/', ContactPageView.as_view(), name='contact'),
    path('products/', ProductIndexView.as_view(), name='index'),
    path('products/create/', ProductCreateView.as_view(), name='product-create'),
    path('products/<str:id>', ProductShowView.as_view(), name='show'),
    
    # API endpoints
    path('api/', include(router.urls)),
]