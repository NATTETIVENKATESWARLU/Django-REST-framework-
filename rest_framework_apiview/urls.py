"""
URL configuration for rest_framework_apiview project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from app.views import *
#------------------------------------------------------------------------------------------------------------------------------------------------

from rest_framework.authtoken import views
#------------------------------------------------------------------------------------------------------------------------------------------------

#jwt token authentication






#------------------------------------------------------------------------------------------------------------------------------------------------

from rest_framework.routers import DefaultRouter
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)

#------------------------------------------------------------------------------------------------------------------------------------------------
#jwt token authentication
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)

#------------------------------------------------------------------------------------------------------------------------------------------------
router=DefaultRouter()
# router.register("apiviewset",cbv_viewset,basename="apiviewset")
router.register("modelviewset/",cbv_mixin_model,basename="apiviewset1")


urlpatterns = [

    path("admin/", admin.site.urls),

    path("",include(router.urls)),



    #cbv apiview
    path("apiview/",Cbv_apiview.as_view()),

#----------------------------------------------------------------------------------------------------------------
    #cbv viewset
    path("apiviewset/",cbv_viewset.as_view({"get":"list","post":"create"})),
    path("apiviewset/<int:pk>/",cbv_viewset.as_view({"get":"retrieve","put":"update","delete":"destroy"})),

#----------------------------------------------------------------------------------------------------------------
    #permissions class
    path("apimix1/",cbv_mixin_data1.as_view()),
    path("apimix2/<int:id>/",cbv_mixin_data2.as_view()),
    path("apimix2/",cbv_mixin_data2.as_view()),
    path("apimix3/",cbv_mixin_data3.as_view()),

    path("apisearch/",cbv_mixin_filter.as_view()),
#----------------------------------------------------------------------------------------------------------------
#cbv nested viewset
path(
    "apinested/",
    cbv_viewset.as_view(actions={"get": "list", "post": "create"}),
    name="cbv_track-list",
),
path(
    "apinested/<int:pk>/",
    cbv_viewset.as_view(actions={"get": "retrieve", "put": "update", "delete": "destroy"}),
    name="cbv_track-list",
),

path(
    "apinested/track/",
    cbv_track.as_view(actions={"get": "list", "post": "create"}),
    name="cbv_track-detail",
),
path(
    "apinested/track/<int:pk>/",
    cbv_track.as_view(actions={"get": "retrieve", "put": "update", "delete": "destroy"}),
    name="cbv_track-detail",
),


#----------------------------------------------------------------------------------------------------------------
    #tokens for apis
    path("get-api-token/",views.obtain_auth_token,name="get-api-token/"),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

#----------------------------------------------------------------------------------------------------------------
    # OpenAPI schema
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    
    # Swagger UI
    path('api/schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),

    # Redoc UI
    path('api/schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),

#----------------------------------------------------------------------------------------------------------------
]
