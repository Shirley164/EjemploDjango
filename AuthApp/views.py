from django.http.response import JsonResponse
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from .models import Company
import json

class companyView(View):
    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    # GET → obtener lista de compañías
    def get(self, request):
        companies = list(Company.objects.values())
        if len(companies) > 0:
            datos = {'message': "Success", 'companies': companies}
        else:
            datos = {'message': "Companies not found"}
        return JsonResponse(datos)

    # POST → crear una compañía
    def post(self, request):
        jd = json.loads(request.body)
        name = jd.get('name')
        website = jd.get('website')
        foundation = jd.get('foundation')

        if not all([name, website, foundation]):
            return JsonResponse({'message': 'Missing fields'}, status=400)

        Company.objects.create(name=name, website=website, foundation=foundation)
        return JsonResponse({'message': "Success"})

    # PUT → actualizar una compañía por id
    def put(self, request):
        jd = json.loads(request.body)
        company_id = jd.get('id')

        if not company_id:
            return JsonResponse({'message': 'ID is required'}, status=400)

        try:
            comp = Company.objects.get(id=company_id)
            comp.name = jd.get('name', comp.name)
            comp.website = jd.get('website', comp.website)
            comp.foundation = jd.get('foundation', comp.foundation)
            comp.save()
            return JsonResponse({'message': 'Company updated successfully'})
        except Company.DoesNotExist:
            return JsonResponse({'message': 'Company not found'}, status=404)

    # DELETE → eliminar una compañía por id
    def delete(self, request):
        jd = json.loads(request.body)
        company_id = jd.get('id')

        if not company_id:
            return JsonResponse({'message': 'ID is required'}, status=400)

        try:
            comp = Company.objects.get(id=company_id)
            comp.delete()
            return JsonResponse({'message': 'Company deleted successfully'})
        except Company.DoesNotExist:
            return JsonResponse({'message': 'Company not found'}, status=404)
