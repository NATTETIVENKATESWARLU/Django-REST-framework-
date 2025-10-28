from rest_framework.pagination import LimitOffsetPagination, PageNumberPagination,CursorPagination


class custom_pages(PageNumberPagination):
    page_size = 5
    page_query_param="page"
    page_size_query_param = "page_size"
    max_page_size = 10


class custom_limit_offset(LimitOffsetPagination):
    default_limit = 5
    limit_query_param = "limit"
    offset_query_param = "offset"
    max_limit = 10


class custom_cursor(CursorPagination):
    ordering = "esal" 
    page_size = 5
    page_size_query_param = "page_size"
    max_page_size = 10
    