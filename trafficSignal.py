#   author: sdeabhi



def trafficSignal(timer):
        if timer == 0:
            return 'Green'
        if timer == 30:
            return 'Orange'
        if 30 < timer and timer <= 90:
            return 'Red'
        return 'Invalid'

print(trafficSignal(60))