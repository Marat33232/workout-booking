from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException

app = FastAPI()

WORKOUTS = [
    {
        "id": 1,
        "title": "Йога",
        "coach": "Анна",
        "time": "09:00",
        "spots": 3,
        "booked": [],
    },
    {
        "id": 2,
        "title": "Пилатес",
        "coach": "Мария",
        "time": "11:00",
        "spots": 0,
        "booked": [],
    },
    {
        "id": 3,
        "title": "Сайкл",
        "coach": "Игорь",
        "time": "13:00",
        "spots": 5,
        "booked": [],
    },
    {
        "id": 4,
        "title": "Стретчинг",
        "coach": "Анна",
        "time": "18:00",
        "spots": 1,
        "booked": [],
    },
    {
        "id": 5,
        "title": "Бокс",
        "coach": "Игорь",
        "time": "20:00",
        "spots": 2,
        "booked": [],
    },
]


class Booking(BaseModel):
    client: str


@app.get("/workouts")
def root(coach: str = None):

    if coach is None:
        return WORKOUTS

    result = []
    for worcout in WORKOUTS:
        if worcout["coach"] == coach:
            result.append(worcout)
    return result


@app.post("/workouts/{workout_id}/book")
def book_workout(workout_id: int, booking: Booking):
    for workout in WORKOUTS:
        if workout["id"] == workout_id:
            if workout["spots"] == 0:
                raise HTTPException(400, "Мест нет")

            workout["spots"] -= 1
            workout["booked"].append(booking.client)
            return workout

    raise HTTPException(404, "Тренировка не найдена")
