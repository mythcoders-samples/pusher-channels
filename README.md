# 🏏 Real-Time Cricket Scoreboard

A real-time cricket scoreboard application that updates live scores via Pusher WebSocket integration. Enter scores through a CLI interface and watch them appear instantly on a beautiful web-based scoreboard.

## Features

- ⚡ **Real-time Updates**: Live score updates using Pusher WebSocket technology
- 🎨 **Beautiful UI**: Modern, cricket scoreboard-inspired design with animations
- 📊 **Comprehensive Stats**: Track runs, wickets, overs, batsmen stats, and run rate
- 🔄 **Interactive CLI**: Easy-to-use command-line interface for score input
- 📱 **Responsive Design**: Works on desktop and mobile devices
- 🎯 **Live Events Feed**: Real-time event log with timestamps

## Prerequisites

- Python 3.13 or higher
- A web browser (Chrome, Firefox, Safari, etc.)
- Pusher account (credentials are already configured in the code)

## Project Structure

```
.
├── frontend.html          # Web-based scoreboard UI
├── score_updater.py      # CLI script for score input
├── app.py                # Pusher client configuration
├── main.py               # Main entry point
├── pyproject.toml        # Python project configuration
└── README.md             # This file
```

## Setup

1. **Install Dependencies**

   Using `uv` (recommended):
   ```bash
   uv sync
   ```

   Or using `pip`:
   ```bash
   pip install pusher
   ```

2. **Open the Scoreboard**

   Open `frontend.html` in your web browser. You can do this by:
   - Double-clicking the file, or
   - Right-clicking and selecting "Open with" your preferred browser, or
   - Using a local server:
     ```bash
     python -m http.server 8000
     ```
     Then navigate to `http://localhost:8000/frontend.html`

3. **Start the Score Updater**

   Run the Python script:
   ```bash
   python score_updater.py
   ```

   Or if using `uv`:
   ```bash
   uv run score_updater.py
   ```

## Usage

### CLI Commands

Once the `score_updater.py` script is running, you can use the following commands:

| Command | Description | Example |
|---------|-------------|---------|
| `0-6` | Add runs (0-6) | `4` (adds 4 runs) |
| `w`, `wicket`, `out` | Add a wicket | `w` |
| `switch` | Switch batting teams | `switch` |
| `team1=<name>` | Set Team 1 name | `team1=India` |
| `team2=<name>` | Set Team 2 name | `team2=Australia` |
| `score` | Display current score | `score` |
| `help` | Show help message | `help` |
| `quit`, `exit` | Exit the program | `quit` |

### Example Session

```
[0/0 | 0.0 overs] > team1=India
✓ Team 1 set to: India

[0/0 | 0.0 overs] > team2=Australia
✓ Team 2 set to: Australia

[0/0 | 0.0 overs] > 4
✓ Published update: 4 runs scored!

[4/0 | 0.1 overs] > 6
✓ Published update: 6 runs scored!

[10/0 | 0.2 overs] > w
✓ Published update: WICKET! 🎯

[10/1 | 0.3 overs] > switch
✓ Switched to Australia batting
```

## How It Works

1. **Frontend (`frontend.html`)**
   - Connects to Pusher using the provided credentials
   - Subscribes to the `cricket-scoreboard` channel
   - Listens for `score-update` events
   - Updates the UI in real-time when events are received

2. **Backend (`score_updater.py`)**
   - Maintains scoreboard state (runs, wickets, overs, batsmen)
   - Accepts user input through CLI
   - Publishes updates to Pusher when scores change
   - Handles cricket-specific logic (overs, strike rotation, etc.)

## Technologies Used

- **Frontend**: HTML5, CSS3, JavaScript
- **Backend**: Python 3.13+
- **Real-time Communication**: Pusher WebSocket API
- **Package Management**: `uv` / `pip`

## Cricket Rules Implemented

- ✅ Runs tracking (0-6)
- ✅ Wickets tracking
- ✅ Overs calculation (6 balls per over)
- ✅ Batsmen rotation on odd runs
- ✅ Strike rotation at end of over
- ✅ Run rate calculation
- ✅ Team switching

## Customization

### Changing Team Names

You can set team names using the CLI commands:
```
team1=Your Team Name
team2=Opponent Team Name
```

### Modifying Pusher Credentials

If you need to use different Pusher credentials, update them in:
- `frontend.html` (line 10): Pusher key and cluster
- `score_updater.py` (lines 11-16): Pusher app_id, key, secret, and cluster

## Troubleshooting

### Scoreboard not updating?

1. Make sure `score_updater.py` is running
2. Check browser console for Pusher connection errors
3. Verify Pusher credentials are correct
4. Ensure both frontend and backend are using the same channel name (`cricket-scoreboard`)

### Connection issues?

- Check your internet connection
- Verify Pusher service is accessible
- Check browser console for WebSocket errors

## License

This project is open source and available for educational purposes.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

---

**Enjoy tracking cricket scores in real-time! 🏏⚡**

