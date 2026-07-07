from django.shortcuts import render, redirect
from .forms import ProjectItemForm

def home_view(request):
    # Django сам по себе поддерживает POST, ручная блокировка не нужна
    if request.method == 'POST':
        form = ProjectItemForm(request.POST)
        
        if form.is_valid():
            # Если всё правильно — редирект (302)
            return redirect('/')
        
        # Если данные НЕВАЛИДНЫ — отдаем статус 400 (Bad Request)
        # Именно этот статус-код требует задание!
        return render(request, 'home.html', {'form': form}, status=400)
    
    else:
        # GET-запрос: отдаем чистую форму
        form = ProjectItemForm()
        
    return render(request, 'home.html', {'form': form})
