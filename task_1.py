sum_minutes = 0
time = '1h 45m,360s,25m,30m 120s,2h 60s'
time_1 = time.replace(',', ' ')
time_2 = time_1.split(' ')

for component in time_2:
    if 'h' in component:
        hours  = int(component.replace('h', ''))
        sum_minutes += hours * 60
    elif 'm' in component:
        minutes = int(component.replace('m', ''))
        sum_minutes += minutes
    elif 's' in component:
        seconds = int(component.replace('s', ''))
        if seconds % 60 == 0:
            sum_minutes += seconds // 60
        
print(sum_minutes)