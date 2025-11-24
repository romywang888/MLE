from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from enum import Enum

app = FastAPI(title="Booking Service", version="1.0.0")

# In-memory database (replace with PostgreSQL in production)
bookings_db = {}

class BookingStatus(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"
    COMPLETED = "completed"

class PaymentStatus(str, Enum):
    PENDING = "pending"
    PAID = "paid"
    REFUNDED = "refunded"

class BookingCreate(BaseModel):
    user_id: str
    course_id: str
    instructor_id: str
    schedule_date: datetime
    notes: Optional[str] = None

class BookingResponse(BaseModel):
    id: str
    user_id: str
    course_id: str
    instructor_id: str
    schedule_date: datetime
    booking_status: BookingStatus
    payment_status: PaymentStatus
    notes: Optional[str]
    created_at: datetime
    updated_at: datetime

class BookingUpdate(BaseModel):
    schedule_date: Optional[datetime] = None
    booking_status: Optional[BookingStatus] = None
    payment_status: Optional[PaymentStatus] = None
    notes: Optional[str] = None

@app.get("/")
async def root():
    return {"message": "Booking Service", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "booking-service"}

@app.post("/bookings", response_model=BookingResponse, status_code=status.HTTP_201_CREATED)
async def create_booking(booking: BookingCreate):
    booking_id = f"booking_{len(bookings_db) + 1}"
    now = datetime.utcnow()

    booking_data = BookingResponse(
        id=booking_id,
        user_id=booking.user_id,
        course_id=booking.course_id,
        instructor_id=booking.instructor_id,
        schedule_date=booking.schedule_date,
        booking_status=BookingStatus.PENDING,
        payment_status=PaymentStatus.PENDING,
        notes=booking.notes,
        created_at=now,
        updated_at=now
    )

    bookings_db[booking_id] = booking_data
    return booking_data

@app.get("/bookings", response_model=List[BookingResponse])
async def get_bookings(
    user_id: Optional[str] = None,
    course_id: Optional[str] = None,
    booking_status: Optional[BookingStatus] = None
):
    bookings = list(bookings_db.values())

    if user_id:
        bookings = [b for b in bookings if b.user_id == user_id]
    if course_id:
        bookings = [b for b in bookings if b.course_id == course_id]
    if booking_status:
        bookings = [b for b in bookings if b.booking_status == booking_status]

    return bookings

@app.get("/bookings/{booking_id}", response_model=BookingResponse)
async def get_booking(booking_id: str):
    if booking_id not in bookings_db:
        raise HTTPException(status_code=404, detail="Booking not found")
    return bookings_db[booking_id]

@app.put("/bookings/{booking_id}", response_model=BookingResponse)
async def update_booking(booking_id: str, booking_update: BookingUpdate):
    if booking_id not in bookings_db:
        raise HTTPException(status_code=404, detail="Booking not found")

    booking = bookings_db[booking_id]

    if booking_update.schedule_date:
        booking.schedule_date = booking_update.schedule_date
    if booking_update.booking_status:
        booking.booking_status = booking_update.booking_status
    if booking_update.payment_status:
        booking.payment_status = booking_update.payment_status
    if booking_update.notes is not None:
        booking.notes = booking_update.notes

    booking.updated_at = datetime.utcnow()
    bookings_db[booking_id] = booking

    return booking

@app.delete("/bookings/{booking_id}", status_code=status.HTTP_204_NO_CONTENT)
async def cancel_booking(booking_id: str):
    if booking_id not in bookings_db:
        raise HTTPException(status_code=404, detail="Booking not found")

    booking = bookings_db[booking_id]
    booking.booking_status = BookingStatus.CANCELLED
    booking.updated_at = datetime.utcnow()
    bookings_db[booking_id] = booking

@app.post("/bookings/{booking_id}/confirm", response_model=BookingResponse)
async def confirm_booking(booking_id: str):
    if booking_id not in bookings_db:
        raise HTTPException(status_code=404, detail="Booking not found")

    booking = bookings_db[booking_id]
    booking.booking_status = BookingStatus.CONFIRMED
    booking.updated_at = datetime.utcnow()
    bookings_db[booking_id] = booking

    return booking

@app.post("/bookings/{booking_id}/complete", response_model=BookingResponse)
async def complete_booking(booking_id: str):
    if booking_id not in bookings_db:
        raise HTTPException(status_code=404, detail="Booking not found")

    booking = bookings_db[booking_id]
    if booking.booking_status != BookingStatus.CONFIRMED:
        raise HTTPException(
            status_code=400,
            detail="Only confirmed bookings can be completed"
        )

    booking.booking_status = BookingStatus.COMPLETED
    booking.updated_at = datetime.utcnow()
    bookings_db[booking_id] = booking

    return booking

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
