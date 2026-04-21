from django.core.management.base import BaseCommand
from django.conf import settings
from djongo import models
from pymongo import MongoClient

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        # Connect to MongoDB
        client = MongoClient('localhost', 27017)
        db = client['octofit_db']

        # Drop collections if they exist
        db.users.drop()
        db.teams.drop()
        db.activities.drop()
        db.leaderboard.drop()
        db.workouts.drop()

        # Create unique index on email for users
        db.users.create_index([('email', 1)], unique=True)

        # Sample data
        users = [
            {"name": "Clark Kent", "email": "superman@dc.com", "team": "DC"},
            {"name": "Bruce Wayne", "email": "batman@dc.com", "team": "DC"},
            {"name": "Diana Prince", "email": "wonderwoman@dc.com", "team": "DC"},
            {"name": "Tony Stark", "email": "ironman@marvel.com", "team": "Marvel"},
            {"name": "Steve Rogers", "email": "captainamerica@marvel.com", "team": "Marvel"},
            {"name": "Natasha Romanoff", "email": "blackwidow@marvel.com", "team": "Marvel"},
        ]
        teams = [
            {"name": "DC", "members": ["superman@dc.com", "batman@dc.com", "wonderwoman@dc.com"]},
            {"name": "Marvel", "members": ["ironman@marvel.com", "captainamerica@marvel.com", "blackwidow@marvel.com"]},
        ]
        activities = [
            {"user_email": "superman@dc.com", "activity": "Flight", "duration": 60},
            {"user_email": "batman@dc.com", "activity": "Martial Arts", "duration": 45},
            {"user_email": "ironman@marvel.com", "activity": "Suit Training", "duration": 50},
        ]
        leaderboard = [
            {"team": "DC", "points": 300},
            {"team": "Marvel", "points": 350},
        ]
        workouts = [
            {"name": "Strength Training", "suggested_for": ["superman@dc.com", "ironman@marvel.com"]},
            {"name": "Agility Drills", "suggested_for": ["batman@dc.com", "blackwidow@marvel.com"]},
        ]

        # Insert data
        db.users.insert_many(users)
        db.teams.insert_many(teams)
        db.activities.insert_many(activities)
        db.leaderboard.insert_many(leaderboard)
        db.workouts.insert_many(workouts)

        self.stdout.write(self.style.SUCCESS('octofit_db database populated with test data.'))
