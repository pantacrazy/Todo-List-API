from rest_framework.pagination import LimitOffsetPagination
from rest_framework.response import Response
class LargeResultsSetPagination(LimitOffsetPagination):
    default_limit = 10
    max_limit = 100
    def get_paginated_response(self, data):
        return Response({
            'data':data,
            'page':self.get_page_number(self.request),
            'limit':self.limit,
            'total':self.count
        })
    def get_page_number(self, request):
        offset=self.get_offset(request)
        limit=self.limit
        if offset==0:
            return 1
        else:
            return (offset//limit) +1
    def get_limit(self, request):
        if self.limit_query_param:
            try:
                return min(int(request.query_params[self.limit_query_param],self.max_limit))
            except (ValueError,KeyError):
                pass
        return self.default_limit 