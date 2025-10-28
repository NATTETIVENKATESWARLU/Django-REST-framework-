from django.shortcuts import render
from app.serializer import *
from app.models import *


#------------------------------------------------------------------------------------------------------------------------------------
from rest_framework.response import Response
from rest_framework.views import APIView

#------------------------------------------------------------------------------------------------------------------------------------
from rest_framework.viewsets import ViewSet

#------------------------------------------------------------------------------------------------------------------------------------
from rest_framework.decorators import api_view

from rest_framework.generics import ListAPIView,CreateAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
#------------------------------------------------------------------------------------------------------------------------------------
# Create your views here api token 
from rest_framework.permissions import IsAuthenticated,AllowAny,IsAdminUser,IsAuthenticatedOrReadOnly,DjangoModelPermissions,DjangoModelPermissionsOrAnonReadOnly


#------------------------------------------------------------------------------------------------------------------------------------
from app.permissions import *
from rest_framework.viewsets import ModelViewSet

#------------------------------------------------------------------------------------------------------------------------------------
# from rest_framework_jwt.views import j


#------------------------------------------------------------------------------------------------------------------------------------------------



class Cbv_apiview(APIView):
    

#------------------------------------------------------------------------------------------------------------------------------------

    # permission_classes=[DjangoModelPermissionsOrAnonReadOnly]

    # authentication_classes=[TokenAuthentication]
    # Should not be None
#------------------------------------------------------------------------------------------------------------------------------------

    def get(self, request, format=None, *args, **kwargs):
        emp_id = request.GET.get("id")  # Fetch the employee ID from query parameters
        if emp_id:
            try:
                emp = Employee.objects.filter(eno__icontains=emp_id)  # Replace eno with the correct field
                if emp.exists():
                    serialize = employee_serializer(emp, many=True)
                    return Response(serialize.data)
                else:
                    return Response({"msg": "Data ID is not available"}, status=404)
            except Exception as e:
                return Response({"msg": str(e)}, status=400)
        else:
            qs = Employee.objects.all()
            serialize = employee_serializer(qs, many=True)
            return Response(serialize.data)

    def post(self,request,*args,**kwargs):
        serializ=employee_serializer(data=request.data)
        if serializ.is_valid():
            serializ.save()
            return Response({"msg":"data storede "})
        return Response(serializ.errors,status=400)
    
    
    def put(self,request,*args,**kwargs):
        
        id=request.GET.get("id") 
        if id is not None:
            emp=Employee.objects.get(eno=id)
            serializ=employee_serializer(emp,request.data)
            if serializ.is_valid():
                serializ.save()
                return Response({"masge":"put chengeged successfuly"})
            return Response(serializ.errors)
        
        return Response({"masge":"id is not there"})
    




    def patch(self,request,*args,**kwargs):
        id=request.GET.get("id") 
        if id is not None:
            emp=Employee.objects.get(eno=id)
            serializ=employee_serializer(emp,request.data,partial=True)
            if serializ.is_valid():
                serializ.save()
                return Response({"masge":"patch chengeged successfuly"})
            return Response(serializ.errors)
        
        return Response({"masge":"id is not there"})
    


    
    def delete(self,request,*args,**kwargs):
        id=request.GET.get("id")
        if id is not None:
            emp=Employee.objects.get(eno=id)
            emp.delete()
            return Response({"msg":"delete successfuly"})
        return Response({"msg":"delelte method is called"})
    


#------------------------------------------------------------------------------------------------------------------------------------------------


class cbv_viewset(ViewSet):
    def list(self,request):
        emp=Employee.objects.all()
        serialize=employee_serializer(emp,many=True)
        return Response(serialize.data)
        
    def create(self,reuest):
        data=reuest.data
        serialize=employee_serializer(data=data)
        if serialize.is_valid():
            serialize.save()
            return Response({"msg":"record created successfully"})
        
    def retrieve(self,request,pk=None):
        if pk is not None: 
            emp=Employee.objects.get(id=pk)
            serialize=employee_serializer(emp)
            return Response(serialize.data)
        
        return Response({"mgs":"data is missing"})
    
    def update(self,request,pk=None):
        if pk is not None:
            emp=Employee.objects.get(id=pk)
            serialize=employee_serializer(emp,data=request.data)
            if serialize.is_valid():
                serialize.save()
                return Response({"mgs":"recored update successfuly"})
            return Response({"mgs":"all fiealds requed for update"})
        return Response({"mgs":"vekatsh update method called api user"})
    
    def partial_update(self,request,pk=None):
        if pk is not None:
            emp=Employee.objects.get(id=pk)
            serialize=employee_serializer(emp,data=request.data,partial=True)
            if serialize.is_valid():
                serialize.save()
                return Response({"mgs":"recored update successfuly"})
            return Response({"mgs":"all fiealds requed for update"})
        return Response({"mgs":"vekatsh update method called api user"})

    
    def destroy(self,request,pk=None):
        emp=Employee.objects.get(id=pk)
        emp.delete()
        return Response({"mgs":"deleted successfuly"})
    


#------------------------------------------------------------------------------------------------------------------------------------------------

@api_view(["GET","POST","PUT","DELETE"])
def api_data(request):
    id=request.GET.get("id")
    if request.method=="GET":
        if id is not None:
            try:
                emp=Employee.objects.get(eno=id)
            except Exception:
                return Response({"msg":"id data is not available"})
            serialize=employee_serializer(emp)
            return Response(serialize.data)
        emp=Employee.objects.all()
        serialize=employee_serializer(emp,many=True)
        return Response(serialize.data)
    
    elif request.method=="POST":
        data=request.data
        serialize=employee_serializer(data=data)
        if serialize.is_valid():
            serialize.save()
            return Response({"msg":"data stored successfuly"})
        return Response(serialize.errors)
    
    elif request.method=="PUT":
        id=request.GET.get("id")
        if id is not None:
            emp=Employee.objects.get(eno=id)
            serialize=employee_serializer(emp,data=request.data,partial=True)
            if serialize.is_valid():
                serialize.save()
                return Response({"msg":"data stored successfuly"})
            return Response(serialize.errors)
        return Response({"msg":"data is not found"})
    
    elif request.method=="DELETE":
        id=request.GET.get("id")
        if id is not None:
            emp=Employee.objects.get(eno=id)
            emp.delete()
            return Response({"msg":"data deleted successfuly"})
        return Response({"msg":"data is not found"})
    return Response({"msg":"data is not found"})
    


#------------------------------------------------------------------------------------------------------------------------------------------------







from rest_framework.mixins import CreateModelMixin,ListModelMixin,UpdateModelMixin,DestroyModelMixin,RetrieveModelMixin

from rest_framework.authentication import TokenAuthentication, SessionAuthentication, BasicAuthentication


class cbv_mixin_data1(ListAPIView,CreateAPIView):
    #queryset=Employee.objects.all()
    serializer_class=employee_serializer
    authentication_classes=[BasicAuthentication]
    def get_queryset(self):
        qs=Employee.objects.all()
        id=self.request.GET.get("id")
        if id is not None:
            qs=qs.filter(eno=id)
        return qs


from .paginations import custom_pages,LimitOffsetPagination,custom_cursor

class cbv_mixin_data2(ListAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView):
    permission_classes=[is_GetPatch]
    queryset=Employee.objects.all()
    serializer_class=employee_serializer
    pagination_class=custom_cursor
    lookup_field="id"
    






class cbv_mixin_data3(CreateModelMixin,DestroyModelMixin,ListAPIView):
    queryset=Employee.objects.all()
    serializer_class=employee_serializer
    permission_classes=[is_Admin]
    def post(self,request,*arg,**kwargs):
        return self.create(request,*arg,**kwargs)
    def delete(self,request,*arg,**kwargs):
        return self.delete(request,*arg,**kwargs)



#------------------------------------------------------------------------------------------------------------------------------------------------


from rest_framework.viewsets import ModelViewSet


class cbv_mixin_model(ModelViewSet):
    permission_classes=[AllowAny]
    authentication_classes=[TokenAuthentication]

    queryset=Employee.objects.all()
    serializer_class=employee_serializer

#------------------------------------------------------------------------------------------------------------------------------------------------
#drf serching and filtering

class cbv_mixin_filter(ListAPIView):
    queryset=Employee.objects.all()
    serializer_class=employee_serializer
    # filterset_fields=["eno","esal","id"]
    # search_fields=["enam","esal"]
    # ordering_fields=["eno","esal"]
    # ordering=["eno"]
    pagination_class=custom_pages

    def get_queryset(self):
        qs=Employee.objects.all()
        name=self.request.GET.get("name")
        if name is not None:
            qs=qs.filter(ename__icontains=name)
        return qs



#------------------------------------------------------------------------------------------------------------------------------------------------

class cbv_viewset(ModelViewSet):
    serializer_class=album_serializer
    queryset=Album.objects.all()
    


class cbv_track(ModelViewSet):
    serializer_class=track_serializer
    queryset=Track.objects.all()
    # permission_classes=[IsAuthenticatedOrReadOnly]
    # authentication_classes=[TokenAuthentication]


