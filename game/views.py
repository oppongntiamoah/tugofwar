from django.shortcuts import render, redirect
from django.http import JsonResponse
import random, string

def home(request):
    return render(request, 'game/home.html')

def create_room(request):
    if request.method == 'POST':
        code = ''.join(random.choices(string.ascii_uppercase, k=4))
        name     = request.POST.get('name', 'Host')
        avatar   = request.POST.get('avatar', '🧙')
        curriculum = request.POST.get('curriculum', 'MYP5')
        win_pts  = request.POST.get('win_points', '5')
        timer    = request.POST.get('timer', '20')
        return redirect(f'/room/{code}/?name={name}&avatar={avatar}&team=blue'
                        f'&curriculum={curriculum}&win_points={win_pts}&timer={timer}&host=1')
    return redirect('/')

def join_room(request):
    if request.method == 'POST':
        code   = request.POST.get('room_code', '').upper()
        name   = request.POST.get('name', 'Player')
        avatar = request.POST.get('avatar', '🦸')
        team   = request.POST.get('team', 'red')
        return redirect(f'/room/{code}/?name={name}&avatar={avatar}&team={team}&host=0')
    return redirect('/')

def room(request, room_code):
    ctx = {
        'room_code': room_code,
        'player_name': request.GET.get('name', 'Player'),
        'player_avatar': request.GET.get('avatar', '🧙'),
        'player_team': request.GET.get('team', 'blue'),
        'is_host': request.GET.get('host', '0') == '1',
        'curriculum': request.GET.get('curriculum', 'MYP5'),
        'win_points': request.GET.get('win_points', '5'),
        'timer': request.GET.get('timer', '20'),
    }
    return render(request, 'game/room.html', ctx)
