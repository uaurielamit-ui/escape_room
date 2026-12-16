from pydantic import BaseModel, Field
from typing import Literal
from datetime import datetime

TABLES = ["""
    CREATE TABLE IF NOT EXISTS rooms( 
    id INT AUTO_INCREMENT PRIMARY KEY, 
    name VARCHAR(50) NOT NULL,
    difficulty VARCHAR(50) NOT NULL,
    duration_minutes INT NOT NULL, 
    max_players INT NOT NULL, 
    is_active BOOLEAN DEFAULT TRUE)
;""",
"""
    CREATE TABLE IF NOT EXISTS teams( 
    id INT AUTO_INCREMENT PRIMARY KEY, 
    name VARCHAR(50) NOT NULL,
    player_count INT NOT NULL)
;""",
"""
    CREATE TABLE IF NOT EXISTS puzzles (
    id INT AUTO_INCREMENT PRIMARY KEY, 
    room_id INT NOT NULL, 
    question VARCHAR(200) NOT NULL,
    answer VARCHAR(200) NOT NULL,
    puzzle_type VARCHAR(200) NOT NULL,
    hint VARCHAR(200) NOT NULL)
;""",
"""
    CREATE TABLE IF NOT EXISTS booking(
    id INT AUTO_INCREMENT PRIMARY KEY, 
    room_id INT NOT NULL, 
    team_id INT NOT NULL, 
    start_time TIMESTAMP NOT NULL,
    status BOOLEAN DEFAULT TRUE)
;""",
"""
    CREATE TABLE IF NOT EXISTS games(
    id INT AUTO_INCREMENT PRIMARY KEY, 
    booking_id INT NOT NULL, 
    status BOOL NOT NULL, 
    time_used TIMESTAMP DEFAULT CURRENT_TIMESTAMP, 
    hints_used INT NOT NULL, 
    mistakes INT NOT NULL,
    solved_count INT NOT NULL, 
    score INT NOT NULL)
;""",
"""
    CREATE TABLE IF NOT EXISTS game_puzz( 
    id INT AUTO_INCREMENT PRIMARY KEY, 
    game_id INT NOT NULL, 
    puzzle_id INT NOT NULL, 
    is_solved BOOL NOT NULL, 
    hint_used INT NOT NULL)
;"""

]

class Rooms (BaseModel):
    name: str =Field(min_length=1) 
    difficulty: str =Literal["EASY","MEDIUM","HARD"]
    duration_minutes:int = Field(ge=1)
    max_players: int = Field(gt=2) 
    is_active: bool

class Teams(BaseModel):
    name : str =Field(min_length=1)
    players_count :int = Field(ge=1)

class puzzles(BaseModel):
    question:str =Field(min_length=1)
    answer: str =Field(min_length=1)
    puzzle_type:str =Literal["TEXT","NUMBER"]
    hint: str =Field(min_length=1)

class Booking(BaseModel):
    room_id:int = Field(ge=1)
    team_id :int =Field(gt=1) 
    start_time: datetime