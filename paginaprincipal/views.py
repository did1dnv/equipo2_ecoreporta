from django.shortcuts import render,redirect
def inicio(request):
    return render(request, "inicio.html")

def formulario(request):
    if request.method == "POST":
        titulo = request.POST.get("titulo")
        categoria = request.POST.get("categoria")
        fotografia = request.FILES.get("fotografia")
        ubicacion_gps = request.POST.get("ubicacion_gps")
        descripcion = request.POST.get("descripcion")
        fecha_reporte = request.POST.get("fecha_reporte")
        
        print("Tus datos registrados son:" )
        print("Categoria del problema: " ,categoria)
        print("Ubicacion GPS: ", ubicacion_gps)
        print("Descripcion del problema: ", descripcion)
        print("Fecha de deteccion:", fecha_reporte)
        
        return redirect("formulario")


    return render(request, "formulario.html")


