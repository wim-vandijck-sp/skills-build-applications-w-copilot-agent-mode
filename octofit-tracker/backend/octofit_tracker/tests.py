from django.test import TestCase
from .models import User, Team, Activity, Leaderboard, Workout

class UserModelTest(TestCase):
    def test_create_user(self):
        user = User.objects.create(name="Test Hero", email="hero@test.com", team="marvel")
        self.assertEqual(user.name, "Test Hero")
        self.assertEqual(user.team, "marvel")

class TeamModelTest(TestCase):
    def test_create_team(self):
        team = Team.objects.create(name="marvel", members=["hero@test.com"])
        self.assertEqual(team.name, "marvel")

class ActivityModelTest(TestCase):
    def test_create_activity(self):
        activity = Activity.objects.create(user="hero@test.com", activity="Running", duration=30)
        self.assertEqual(activity.activity, "Running")

class LeaderboardModelTest(TestCase):
    def test_create_leaderboard(self):
        leaderboard = Leaderboard.objects.create(team="marvel", points=100)
        self.assertEqual(leaderboard.team, "marvel")

class WorkoutModelTest(TestCase):
    def test_create_workout(self):
        workout = Workout.objects.create(user="hero@test.com", workout="Pushups", reps=20)
        self.assertEqual(workout.reps, 20)
