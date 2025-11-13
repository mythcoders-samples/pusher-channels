#!/usr/bin/env python3
"""
Cricket Scoreboard Updater
Continuously asks for score input and updates the scoreboard in real-time via Pusher
"""

import pusher
import sys
from datetime import datetime

# Initialize Pusher client
pusher_client = pusher.Pusher(
    app_id='xxx',
    key='xxx',
    secret='xxx',
    cluster='ap2',
    ssl=True
)

# Scoreboard state
class Scoreboard:
    def __init__(self):
        self.team1_name = "Team A"
        self.team2_name = "Team B"
        self.team1_score = 0
        self.team1_wickets = 0
        self.team2_score = 0
        self.team2_wickets = 0
        self.overs = 0.0
        self.balls = 0
        self.current_batsman1 = {"name": "Batsman 1", "runs": 0, "balls": 0}
        self.current_batsman2 = {"name": "Batsman 2", "runs": 0, "balls": 0}
        self.batting_team = 1  # 1 or 2
        self.on_strike = 1  # 1 or 2
        
    def add_runs(self, runs):
        """Add runs to the current batting team"""
        if self.batting_team == 1:
            self.team1_score += runs
        else:
            self.team2_score += runs
        
        # Update batsman stats
        if self.on_strike == 1:
            self.current_batsman1["runs"] += runs
            self.current_batsman1["balls"] += 1
        else:
            self.current_batsman2["runs"] += runs
            self.current_batsman2["balls"] += 1
        
        # Update balls and overs
        self.balls += 1
        if self.balls >= 6:
            self.overs += 1
            self.balls = 0
            # Switch strike at end of over
            self.on_strike = 2 if self.on_strike == 1 else 1
        
        # Switch strike for odd runs
        if runs % 2 == 1:
            self.on_strike = 2 if self.on_strike == 1 else 1
        
        return runs
    
    def add_wicket(self):
        """Add a wicket"""
        if self.batting_team == 1:
            self.team1_wickets += 1
        else:
            self.team2_wickets += 1
        
        # Update balls
        self.balls += 1
        if self.balls >= 6:
            self.overs += 1
            self.balls = 0
        
        # New batsman comes in (reset stats)
        if self.on_strike == 1:
            self.current_batsman1 = {"name": f"Batsman {self.team1_wickets + 2}", "runs": 0, "balls": 0}
        else:
            self.current_batsman2 = {"name": f"Batsman {self.team2_wickets + 2}", "runs": 0, "balls": 0}
        
        return "W"
    
    def get_current_score(self):
        """Get current score for batting team"""
        if self.batting_team == 1:
            return f"{self.team1_score}/{self.team1_wickets}"
        else:
            return f"{self.team2_score}/{self.team2_wickets}"
    
    def get_overs_display(self):
        """Get overs in display format"""
        total_balls = int(self.overs * 6) + self.balls
        overs = total_balls // 6
        balls = total_balls % 6
        return f"{overs}.{balls}"
    
    def publish_update(self, event_text=""):
        """Publish scoreboard update to Pusher"""
        total_overs = float(self.overs) + (self.balls / 6.0)
        data = {
            "team1": {
                "name": self.team1_name,
                "score": self.team1_score,
                "wickets": self.team1_wickets
            },
            "team2": {
                "name": self.team2_name,
                "score": self.team2_score,
                "wickets": self.team2_wickets
            },
            "overs": total_overs,
            "balls": self.balls,
            "batsman1": self.current_batsman1,
            "batsman2": self.current_batsman2
        }
        
        if event_text:
            data["event"] = f"[{datetime.now().strftime('%H:%M:%S')}] {event_text}"
        
        pusher_client.trigger('cricket-scoreboard', 'score-update', data)
        print(f"✓ Published update: {event_text or self.get_current_score()}")


def parse_input(user_input):
    """Parse user input and return action"""
    user_input = user_input.strip().lower()
    
    # Wicket
    if user_input in ['w', 'wicket', 'out']:
        return 'wicket'
    
    # Runs (0-6)
    try:
        runs = int(user_input)
        if 0 <= runs <= 6:
            return ('runs', runs)
    except ValueError:
        pass
    
    # Special commands
    if user_input == 'help':
        return 'help'
    if user_input == 'score':
        return 'score'
    if user_input == 'switch':
        return 'switch'
    if user_input.startswith('team1='):
        return ('set_team1', user_input.split('=')[1])
    if user_input.startswith('team2='):
        return ('set_team2', user_input.split('=')[1])
    if user_input == 'quit' or user_input == 'exit':
        return 'quit'
    
    return None


def print_help():
    """Print help message"""
    print("\n" + "="*60)
    print("CRICKET SCOREBOARD UPDATER - COMMANDS")
    print("="*60)
    print("Enter runs (0-6):     Just type the number (e.g., '4', '6', '1')")
    print("Wicket:               'w', 'wicket', or 'out'")
    print("View score:           'score'")
    print("Switch teams:         'switch'")
    print("Set team names:       'team1=India' or 'team2=Australia'")
    print("Help:                 'help'")
    print("Quit:                 'quit' or 'exit'")
    print("="*60 + "\n")


def main():
    scoreboard = Scoreboard()
    
    print("\n" + "="*60)
    print("🏏 CRICKET SCOREBOARD UPDATER")
    print("="*60)
    print("Type 'help' for commands or start entering scores!")
    print("="*60 + "\n")
    
    # Initial publish
    scoreboard.publish_update("Scoreboard initialized")
    
    while True:
        try:
            # Get user input
            user_input = input(f"[{scoreboard.get_current_score()} | {scoreboard.get_overs_display()} overs] > ").strip()
            
            if not user_input:
                continue
            
            action = parse_input(user_input)
            
            if action is None:
                print("❌ Invalid input. Type 'help' for commands.")
                continue
            
            if action == 'help':
                print_help()
                continue
            
            if action == 'score':
                print(f"\nCurrent Score: {scoreboard.get_current_score()}")
                print(f"Overs: {scoreboard.get_overs_display()}")
                print(f"Batsman 1: {scoreboard.current_batsman1['name']} - {scoreboard.current_batsman1['runs']}({scoreboard.current_batsman1['balls']})")
                print(f"Batsman 2: {scoreboard.current_batsman2['name']} - {scoreboard.current_batsman2['runs']}({scoreboard.current_batsman2['balls']})\n")
                continue
            
            if action == 'switch':
                scoreboard.batting_team = 2 if scoreboard.batting_team == 1 else 1
                scoreboard.on_strike = 1
                print(f"✓ Switched to {scoreboard.team2_name if scoreboard.batting_team == 2 else scoreboard.team1_name} batting")
                scoreboard.publish_update(f"Switched to {scoreboard.team2_name if scoreboard.batting_team == 2 else scoreboard.team1_name} batting")
                continue
            
            if isinstance(action, tuple) and action[0] == 'set_team1':
                scoreboard.team1_name = action[1]
                print(f"✓ Team 1 set to: {scoreboard.team1_name}")
                scoreboard.publish_update(f"Team 1 renamed to {scoreboard.team1_name}")
                continue
            
            if isinstance(action, tuple) and action[0] == 'set_team2':
                scoreboard.team2_name = action[1]
                print(f"✓ Team 2 set to: {scoreboard.team2_name}")
                scoreboard.publish_update(f"Team 2 renamed to {scoreboard.team2_name}")
                continue
            
            if action == 'quit':
                print("\n👋 Exiting scoreboard updater. Goodbye!")
                break
            
            # Handle runs
            if isinstance(action, tuple) and action[0] == 'runs':
                runs = action[1]
                scoreboard.add_runs(runs)
                event_text = f"{runs} run{'s' if runs != 1 else ''} scored!"
                scoreboard.publish_update(event_text)
            
            # Handle wicket
            elif action == 'wicket':
                scoreboard.add_wicket()
                event_text = "WICKET! 🎯"
                scoreboard.publish_update(event_text)
        
        except KeyboardInterrupt:
            print("\n\n👋 Exiting scoreboard updater. Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            continue


if __name__ == "__main__":
    main()
