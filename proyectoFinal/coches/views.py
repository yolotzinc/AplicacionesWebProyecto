from django.shortcuts import render

def lista_coches(request):
    coches = [
        {"id": 1, "marca": "Toyota", "modelo": "Corolla", "año": 2020},
        {"id": 2, "marca": "Honda", "modelo": "Civic", "año": 2019},
        {"id": 3, "marca": "Ford", "modelo": "Mustang", "año": 2021},
    ]
    return render(request, "coches/lista.html", {"coches": coches})
