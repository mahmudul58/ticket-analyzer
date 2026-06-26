from django.urls import path
from .views import InvestigatorViewSet, InvestigatorAPIRoot

urlpatterns = [
    path('', InvestigatorAPIRoot.as_view(), name='api-root'),
    path('health', InvestigatorViewSet.as_view({'get': 'health'}), name='health'),
    path('analyze-ticket', InvestigatorViewSet.as_view({'post': 'analyze_ticket'}), name='analyze-ticket'),
]
