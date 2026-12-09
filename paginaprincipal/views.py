from django.shortcuts import render,redirect

REPORTES_DEMO = [
    {
        "id": 1,
        "titulo": "Bache profundo en calle principal",
        "categoria": "Baches y vialidad",
        "ubicacion_gps": "21.4795, -101.2150",
        "fecha_reporte": "2026-12-08",
        "descripcion": "Bache grande frente a la escuela que dificulta el paso de autos.",
        "estado": "Pendiente",
    },
    {
        "id": 2,
        "titulo": "Fuga de agua en banqueta",
        "categoria": "Fugas de agua",
        "ubicacion_gps": "21.4765, -101.2190",
        "fecha_reporte": "2026-12-07",
        "descripcion": "Sale agua limpia desde ayer por la tarde en la esquina.",
        "estado": "En proceso",
    },
    {
        "id": 3,
        "titulo": "Lámpara apagada en parque",
        "categoria": "Alumbrado público",
        "ubicacion_gps": "21.4783, -101.2167",
        "fecha_reporte": "2026-12-05",
        "descripcion": "Luminaria fundida en el andador central.",
        "estado": "Resuelto",
    },
]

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

def mapa(request):
    return render(request, "mapa.html")

def reportes(request):
    if request.method == "POST":
        reporte_id = int(request.POST.get("reporte_id", 0))
        nuevo_estado = request.POST.get("estado")
        for r in REPORTES_DEMO:
            if r["id"] == reporte_id:
                r["estado"] = nuevo_estado
                break
        return redirect("reportes")

    return render(request, "reportes.html", {"reportes": REPORTES_DEMO})


