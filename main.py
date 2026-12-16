import mysql.connector
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel ,Field
import data
import val
app = FastAPI()



def get_connection():
    return mysql.connector.connect(
        host = "localhost",
        user = "root",
        port = 3306,
        password = "project",
        database = "escape_room_db"
    )

def create_tables():
    connection = get_connection()
    try:
        cursor =connection.cursor()
        for i in data.TABLES:
            cursor.execute(i)
            connection.commit()
    except Exception as e:
        print(e)
    finally:
        cursor.close()
        connection.close()
        print("tables added")

create_tables()


def get_data(query,value=None):
    connection = get_connection()
    try:
        cursor =connection.cursor(dictionary=True)
        if value is not None:
            cursor.execute(query,value)
        else:
            cursor.execute(query)
        return cursor.fetchall()
    except Exception as e:
        return e
    finally:
        cursor.close()
        connection.close()


def post_row(query,valeus):
    connection = get_connection()
    try:
        cursor =connection.cursor(dictionary=True)
        cursor.execute(query,valeus)
        connection.commit()
        return "work"
    except Exception as e:
        return e
    finally:
        cursor.close()
        connection.close()

@app.get("/rooms")
def get_all_rooms():
    query = "SELECT * FROM rooms;"
    data = get_data(query)
    for item in data:
        item["is_active"] = bool(item["is_active"])
    return data


@app.post("/rooms",status_code=201)
def add_room(room:data.Rooms):
    valeus = room.name, room.difficulty, room.duration_minutes, room.max_players, room.is_active
    query = "INSERT INTO rooms(name, difficulty, duration_minutes, max_players, is_active)VALUES(%s,%s,%s,%s,%s)"
    return post_row(query,valeus)


@app.get("/rooms/{room_id}")
def get_room(room_id:int):
    room_id = (room_id,)
    query = "SELECT * FROM rooms WHERE id=%s;"
    room = get_data(query,room_id)
    if room == []:
        raise HTTPException(status_code=404,detail="room did not found")
    else:
        return room

@app.put("/rooms/{room_id}",status_code=201)
def add_room(room:data.Rooms,room_id:int):
    valeus = (room.name, room.difficulty, room.duration_minutes, room.max_players, room.is_active, room_id)
    query = "UPDATE rooms SET name=%s, difficulty=%s, duration_minutes=%s, max_players=%s, is_active=%s WHERE id=%s;"
    return post_row(query,valeus)


@app.delete("/rooms/{room_id}")
def delete_room(room_id:int):
    room_id = (room_id,)
    query = "SELECT * FROM rooms WHERE id=%s;"
    room = get_data(query,room_id)
    if room == []:
        raise HTTPException(status_code=404,detail="room did not found")
    else:
        query = "DELETE FROM rooms WHERE id=%s;"
        return post_row(query,room_id)



@app.patch("/rooms/{room_id}/active",status_code=201)
def room_status(room_id:int):
    r_id = (room_id,)
    query = "SELECT * FROM rooms WHERE id=%s;"
    room = get_data(query,r_id)
    if room == []:
        raise HTTPException(status_code=404,detail="room did not found")
    else:
        if room[0]["is_active"] == True:
            status = False
        else:
            status = True
        query = "UPDATE rooms SET is_active=%s WHERE id=%s;"
        return post_row(query,(status,room_id))
    
@app.get("/teams")
def get_all_teams():
    query = "SELECT * FROM teams;"
    return get_data(query)

@app.post("/teams",status_code=201)
def add_teem(team:data.Teams):
    valeus = (team.name,team.players_count)
    query = "INSERT INTO teams(name,player_count)VALUES(%s,%s);"
    return post_row(query,valeus)

@app.get("/teams/{team_id}")
def get_team(team_id:int):
    team_id = (team_id,)
    query = "SELECT * FROM teams WHERE id=%s;"
    team = get_data(query,team_id)
    if team == []:
        raise HTTPException(status_code=404,detail="team did not found")
    else:
        return team

@app.put("/teams/{team_id}",status_code=201)
def add_team(team:data.Teams,team_id:int):
    valeus = (team.name,team.players_count, team_id)
    query = "UPDATE teams SET name=%s,player_count=%s WHERE id=%s;"
    return post_row(query,valeus)

@app.delete("/teams/{team_id}")
def delete_team(team_id:int):
    team_id = (team_id,)
    query = "SELECT * FROM teams WHERE id=%s;"
    team = get_data(query,team_id)
    if team == []:
        raise HTTPException(status_code=404,detail="team did not found")
    else:
        query = "DELETE FROM teams WHERE id=%s;"
        return post_row(query,team_id)


@app.get("/rooms/{room_id}/puzzles")
def get_puzzles_by_room(room_id:int):
    room_id = (room_id,)
    query = "SELECT * FROM puzzles WHERE room_id=%s;"
    puzzle= get_data(query,room_id)
    if puzzle == []:
        raise HTTPException(status_code=404,detail="room did not found")
    else:
        room = get_room(room_id)
        return {room[0]["name"]:puzzle}


@app.post("/rooms/{room_id}/puzzles",status_code=201)
def add_puzzle(puzzle:data.puzzles,room_id:int):
    r_id = (room_id,)
    query = "SELECT * FROM rooms WHERE id=%s;"
    room = get_data(query,r_id)
    if room == []:
        raise HTTPException(status_code=404,detail="room did not found")
    else:
        valeus =(room_id,puzzle.question,puzzle.answer,puzzle.puzzle_type,puzzle.hint)
        query = "INSERT INTO puzzles(room_id, question, answer, puzzle_type, hint)VALUES(%s,%s,%s,%s,%s)"
        return post_row(query,valeus)


@app.put("/puzzles/{puzzle_id}")
def change_puzzle(puzzle_id:int,puzzle:data.puzzles):
    p = (puzzle_id,)
    query = "SELECT * FROM puzzles WHERE id=%s;"
    puz = get_data(query,p)
    if puz == []:
        raise HTTPException(status_code=404,detail="puzzle did not found")
    else:
        valeus = (puzzle.question,puzzle.answer,puzzle.puzzle_type,puzzle.hint,puzzle_id)
        query = "UPDATE puzzles SET question=%s,answer=%s, puzzle_type=%s,hint=%s WHERE id=%s;"
        return post_row(query,valeus)


@app.delete("/puzzles/{puzzle_id}")
def delete_puzzle(puzzle_id:int):
    puzzle_id = (puzzle_id,)
    query = "SELECT * FROM puzzles WHERE id=%s;"
    puzzle = get_data(query,puzzle_id)
    if puzzle == []:
        raise HTTPException(status_code=404,detail="puzzle did not found")
    else:
        query = "DELETE FROM puzzles WHERE id=%s;"
        return post_row(query,puzzle_id)


@app.get("/bookings")
def get_all_bookings():
    query = "SELECT * FROM booking;"
    return get_data(query)


@app.get("/bookings/{booking_id}")
def get_booking(booking_id:int):
    booking_id = (booking_id,)
    query = "SELECT * FROM booking WHERE id=%s;"
    booking = get_data(query,booking_id)
    if booking == []:
        raise HTTPException(status_code=404,detail="booking did not found")
    else:
        return booking


@app.post("/bookings")
def add_book(book:data.Booking):
    valeus = (book.room_id,book.team_id,book.start_time,True)
    room = get_room(book.room_id)
    team = get_team(book.team_id)
    t_m = val.if_room_team_in(room,team)
    booking = get_all_bookings()
    if t_m==True:
        if_full = val.chek_time(booking,book.start_time,room)
        if if_full == True:
            query = "INSERT INTO booking(room_id, team_id, start_time,status)VALUES(%s,%s,%s,%s)"
            return post_row(query,valeus)
        else:
            raise HTTPException(status_code=404,detail="room not avalable")
    else:
        raise HTTPException(status_code=404,detail="wrong room or team")


@app.patch("/bookings/{booking_id}/cancel")
def cancle_booking(booking_id:int):
    b = (booking_id,)
    query = "SELECT * FROM booking WHERE id=%s;"
    book = get_data(query,b)
    if book == []:
        raise HTTPException(status_code=404,detail="booking did not found")
    else:
        valeus = (False,booking_id)
        query = "UPDATE booking SET status=%s WHERE id=%s;"
        return post_row(query,valeus)
