<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

# SQL Adventure Game - Copilot Instructions

This is a educational Python project that creates an interactive SQL learning game for school children.

## Project Context
- **Target Audience**: School children learning SQL basics
- **Game Theme**: Adventure with children and a witch in an enchanted forest
- **Educational Goal**: Teaching SQL through gamification with multiple solution approaches

## Technical Stack
- **Backend**: Python Flask web application
- **Database**: SQLite for game data and user progress
- **Frontend**: HTML, CSS, JavaScript for user interface
- **SQL Processing**: SQLite3 with Python for query execution and validation

## Code Style Guidelines
- Use German comments and variable names where appropriate (for German school context)
- Keep code simple and well-documented for educational purposes
- Implement robust error handling for SQL query validation
- Create modular, testable functions
- Follow PEP 8 Python style guidelines

## Game Design Principles
- Multiple correct solutions should be accepted and rewarded
- Progressive difficulty with helpful hints
- Engaging storytelling to maintain interest
- Clear feedback on SQL query results
- Safe SQL execution environment (read-only queries where possible)

## Security Considerations
- Sanitize all SQL inputs to prevent injection
- Use parameterized queries
- Limit SQL operations to safe commands
- Validate user input thoroughly
