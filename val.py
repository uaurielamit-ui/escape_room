import datetime

def if_room_team_in(room,team):
    if room != [] and team != []:
        if room[0] ["is_active"] == True:
            return True
        else:
            return False
    else:
        return False

def chek_time(booking,new_start,room):
    for b in booking:
        if b["room_id"] == room["room_id"]:
            old_start = b["start_time"]
            old_end =old_start + datetime.timedelta(minutes=room["duration_minutes"])
            new_end = new_start + datetime.timedelta(minutes=room["duration_minutes"])
            if old_end >= new_end and new_start <= old_end or new_start <= old_end and new_end >= old_end:
                return False
    return True
    




