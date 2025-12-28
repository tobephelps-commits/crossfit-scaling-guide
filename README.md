# CrossFit Workout Planner - Desktop Application

A comprehensive Windows desktop application for generating and managing CrossFit workouts based on Greg Glassman's theoretical template for CrossFit programming. This application creates customized 12-week training plans with various themes and exports workouts to Beyond the Whiteboard format.

## Features

### Core Functionality
- **Workout Generation**: Creates workouts based on CrossFit's M-G-W (Metabolic-Gymnastics-Weightlifting) modalities
- **12-Week Plans**: Generates complete training programs with progressive overload
- **Multiple Themes**: Olympic Lifting, Cardio Endurance, Bodyweight Skills, Competition Prep, Strength Focus, General Fitness
- **Custom Workout Creation**: Build and save your own workouts
- **AI Integration**: Optional AI-powered workout optimization and suggestions
- **Beyond the Whiteboard Export**: Direct export to BTB format for gym management
- **Extensive Exercise Database**: 60+ exercises across all modalities with scaling options

### Programming Principles
Based on Greg Glassman's CrossFit programming template:
- **3-Day Cycle Pattern**: M-G-W-M-G-W rotation with rest days
- **Single Element Days**: Focus on one modality (Metabolic/Gymnastics/Weightlifting)
- **Couplet Days**: Two modalities for time (Task Priority)
- **Triplet Days**: Three modalities AMRAP (Time Priority)
- **Progressive Overload**: Difficulty increases throughout 12-week plans

### User Interface
- **Modern PyQt5 Interface**: Clean, professional desktop application
- **Tabbed Navigation**: Easy switching between Workout Generator, Custom Workouts, and Plan Manager
- **Real-time Generation**: Workouts generated instantly with no UI freezing
- **Workout Preview**: Detailed workout display with coaching notes
- **Export Options**: Multiple formats (JSON, CSV, BTB, Wodify)

## Installation

### Prerequisites
- Python 3.8 or higher
- Windows 10/11 (recommended)
- 4GB RAM minimum
- 500MB disk space

### Setup Instructions

1. **Clone or Download** the application files:
   ```bash
   git clone https://github.com/your-repo/crossfit-workout-planner
   cd crossfit-workout-planner
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize Database** (automatic on first run):
   ```bash
   python workout_generator.py
   ```

4. **Run Application**:
   ```bash
   python crossfit_app.py
   ```

### Optional: AI Integration
To enable AI-powered features:
1. Get an OpenAI API key from https://platform.openai.com/
2. Set environment variable:
   ```bash
   set OPENAI_API_KEY=your_api_key_here
   ```
   Or modify the `ai_integration.py` file to include your key directly.

## Usage

### Generating Workouts

1. **Select Workout Type**:
   - Single Element (Metabolic/Gymnastics/Weightlifting)
   - Couplet (Mixed Modalities)
   - Triplet (All Modalities)

2. **Choose Theme**:
   - General Fitness
   - Olympic Lifting
   - Cardio Endurance
   - Bodyweight Skills
   - Competition Prep
   - Strength Focus

3. **Set Difficulty** (1-5 scale):
   - 1-2: Beginner friendly
   - 3: Intermediate
   - 4-5: Advanced/Competition level

4. **Generate**:
   - Single Workout: Creates one workout
   - Generate Week: Creates 6-day weekly schedule
   - Generate 12-Week Plan: Creates complete training program

### Custom Workouts

1. Click "Custom Workout" tab
2. Enter workout name and description
3. Add exercises from the comprehensive database
4. Set reps, weights, sets for each exercise
5. Save for future use

### Export to Beyond the Whiteboard

1. Generate or select a workout
2. Click "Export for BTB" button
3. Choose export format (JSON/CSV)
4. Import the generated file into Beyond the Whiteboard

### Managing Training Plans

1. Use the "Plan Manager" tab
2. View saved 12-week plans
3. Edit individual workouts within plans
4. Export entire plans for gym use

## Database Structure

### Tables
- **exercise_categories**: M, G, W modalities
- **exercises**: 60+ exercises with details and scaling
- **workout_templates**: Based on CrossFit template
- **workouts**: Generated and custom workouts
- **training_plans**: 12-week programs
- **plan_daily_workouts**: Daily workout assignments

### Exercise Categories
- **Metabolic (M)**: Run, Row, Bike, Jump Rope, Ski Erg, Burpee, etc.
- **Gymnastics (G)**: Pull-ups, Push-ups, Handstand Push-ups, Muscle-ups, etc.
- **Weightlifting (W)**: Snatch, Clean and Jerk, Squats, Presses, etc.

## AI Integration Features (Optional)

### Workout Analysis
- Quality scoring (1-10 scale)
- Strengths and improvement areas
- Balance assessment across modalities

### Workout Optimization
- Goal-based modifications
- Exercise substitutions
- Scaling suggestions

### Progression Planning
- AI-enhanced 12-week plans
- Personalized progression curves
- Deload and testing periods

## File Structure

```
crossfit-workout-planner/
├── crossfit_app.py              # Main desktop application
├── workout_generator.py         # Core workout generation engine
├── ai_integration.py            # AI-powered features
├── btb_export.py               # Beyond the Whiteboard export
├── database_schema.sql         # Database structure
├── comprehensive_exercise_database.sql  # Exercise data
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── crossfit_workouts.db        # SQLite database (created automatically)
```

## Workout Examples

### Single Element - Metabolic
- **Workout**: 10K Run
- **Focus**: Long, slow distance cardio
- **Duration**: 45 minutes
- **Notes**: Maintain steady pace, focus on breathing

### Couplet - Task Priority  
- **Workout**: 5 rounds of 10 Burpees + 15 Box Jumps
- **Focus**: Power and conditioning
- **Duration**: 15-25 minutes
- **Notes**: Break strategically, maintain intensity

### Triplet - Time Priority
- **Workout**: 20 min AMRAP of 400m Run + 10 Pull-ups + 15 Air Squats
- **Focus**: Work capacity across modalities
- **Duration**: 20 minutes
- **Notes**: Pacing is key, smooth transitions

## Customization

### Adding Custom Exercises
1. Use the Custom Workout tab
2. Click "Add New Exercise"
3. Enter exercise details including:
   - Name and category
   - Equipment needed
   - Difficulty level
   - Common rep schemes
   - Scaling options

### Modifying Themes
Edit the `workout_themes` table in the database to adjust:
- Exercise category weights
- Focus areas
- Progression curves

### Export Formats
Modify `btb_export.py` to support additional formats:
- SugarWOD
- TrainHeroic
- Custom gym systems

## Troubleshooting

### Common Issues

**Database Error**: "table already exists"
- Delete `crossfit_workouts.db` and restart application

**UI Freezing**: Workouts take time to generate
- The app uses threading, but complex plans may take 10-30 seconds

**AI Features Not Working**: API key issues
- Verify OpenAI API key is set correctly
- Check internet connection

**Export Fails**: File permission issues
- Ensure write permissions in application folder
- Choose different export location

### Performance Tips
- Close other applications during 12-week plan generation
- Use SSD storage for better database performance
- Ensure adequate RAM (8GB+ recommended for heavy use)

## Development

### Adding New Features
1. Core logic: Modify `workout_generator.py`
2. UI changes: Update `crossfit_app.py`
3. Database changes: Update SQL files
4. Export formats: Modify `btb_export.py`

### Testing
```bash
# Test workout generation
python workout_generator.py

# Test AI integration
python ai_integration.py

# Test export functionality
python btb_export.py
```

### Contributing
1. Fork the repository
2. Create feature branch
3. Test thoroughly
4. Submit pull request

## Support

### Documentation
- CrossFit Journal Article: "A Theoretical Template for CrossFit's Programming"
- Exercise reference: CrossFit Training Guide
- Programming principles: CrossFit Level 1 Training Guide

### Community
- GitHub Issues: Report bugs and request features
- CrossFit Forums: Programming discussions
- Beyond the Whiteboard: Import/export support

## License

This project is for educational and personal use. CrossFit is a registered trademark of CrossFit, Inc.

## Version History

### v1.0.0 (Current)
- Initial release with core functionality
- PyQt5 desktop interface
- Database-driven workout generation
- AI integration (optional)
- Beyond the Whiteboard export
- 12-week plan generation

### Planned Features
- Web interface version
- Mobile companion app
- More export formats
- Advanced analytics
- Community workout sharing

---

**Built with ❤️ for the CrossFit community**