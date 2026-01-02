from datetime import datetime
from typing import List, Optional
from sqlalchemy import BigInteger, ForeignKey, String, Text, Time, Integer, ARRAY, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    telegram_id: Mapped[int] = mapped_column(BigInteger, unique=True, index=True)
    username: Mapped[Optional[str]] = mapped_column(String(32))
    first_name: Mapped[Optional[str]] = mapped_column(String(64))

    timezone: Mapped[str] = mapped_column(String, default="UTC")
    created_at: Mapped[datetime] = mapped_column(default=func.now())

    schedule: Mapped["Schedule"] = relationship(back_populates="user")
    logs: Mapped[List["TrainingLog"]] = relationship(back_populates="user")


class Program(Base):
    __tablename__ = "programs"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    description: Mapped[Optional[str]] = mapped_column(Text)
    total_days: Mapped[int] = mapped_column(Integer)
    is_published: Mapped[bool] = mapped_column(default=False)

    workouts: Mapped[List["Workout"]] = relationship(back_populates="program")


class Workout(Base):
    __tablename__ = "workouts"

    id: Mapped[int] = mapped_column(primary_key=True)
    program_id: Mapped[int] = mapped_column(ForeignKey("programs.id"))
    day_number: Mapped[int] = mapped_column(Integer)

    title: Mapped[str] = mapped_column(String(100))
    description: Mapped[Optional[str]] = mapped_column(Text)
    level: Mapped[str] = mapped_column(String(20))

    program: Mapped["Program"] = relationship(back_populates="workouts")
    steps: Mapped[List["WorkoutStep"]] = relationship(back_populates="workout", order_by="WorkoutStep.step_order")


class Exercise(Base):
    __tablename__ = "exercises"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    description: Mapped[Optional[str]] = mapped_column(Text)
    video_file_id: Mapped[str] = mapped_column(String(255))
    category: Mapped[str] = mapped_column(String(50))


class WorkoutStep(Base):
    __tablename__ = "workout_steps"

    id: Mapped[int] = mapped_column(primary_key=True)
    workout_id: Mapped[int] = mapped_column(ForeignKey("workouts.id"))
    exercise_id: Mapped[Optional[int]] = mapped_column(ForeignKey("exercises.id"), nullable=True)

    step_order: Mapped[int] = mapped_column(Integer)
    phase: Mapped[str] = mapped_column(String(20))
    step_type: Mapped[str] = mapped_column(String(10))
    duration_seconds: Mapped[int] = mapped_column(Integer)

    workout: Mapped["Workout"] = relationship(back_populates="steps")
    exercise: Mapped["Exercise"] = relationship()


class Schedule(Base):
    __tablename__ = "schedules"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    program_id: Mapped[int] = mapped_column(ForeignKey("programs.id"))

    current_day_number: Mapped[int] = mapped_column(default=1)

    days_of_week: Mapped[List[int]] = mapped_column(ARRAY(Integer))
    time_of_day: Mapped[Time] = mapped_column(Time)
    is_active: Mapped[bool] = mapped_column(default=True)

    user: Mapped["User"] = relationship(back_populates="schedule")
    program: Mapped["Program"] = relationship()


class TrainingLog(Base):
    __tablename__ = "training_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    workout_id: Mapped[int] = mapped_column(ForeignKey("workouts.id"))

    date: Mapped[datetime] = mapped_column(default=func.now())
    total_duration: Mapped[int] = mapped_column(Integer)
    mood_rating: Mapped[int] = mapped_column(Integer)
    notes: Mapped[Optional[str]] = mapped_column(Text)

    user: Mapped["User"] = relationship(back_populates="logs")
