from rest_framework.pagination import PageNumberPagination

class PropertyPageNumberPagination(PageNumberPagination):
    page_size = 5

class CityPageNumberPagination(PageNumberPagination):
    page_size = 5