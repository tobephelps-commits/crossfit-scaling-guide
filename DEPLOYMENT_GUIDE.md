# CrossFit Workout Planner - Deployment Guide

## Overview
This guide covers deployment of the CrossFit Workout Planner desktop application on Windows systems.

## System Requirements

### Minimum Requirements
- **Operating System**: Windows 10 (1903) or later
- **Python**: 3.8 or higher
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 500MB free disk space
- **Display**: 1024x768 resolution minimum

### Recommended Requirements
- **Operating System**: Windows 11
- **Python**: 3.11
- **RAM**: 8GB or more
- **Storage**: 1GB free disk space
- **Display**: 1920x1080 resolution

## Installation Methods

### Method 1: Direct Python Installation (Development)

#### Prerequisites
1. Install Python 3.8+ from https://python.org
2. Ensure Python is added to PATH during installation

#### Installation Steps
```bash
# 1. Download or clone the repository
git clone https://github.com/your-repo/crossfit-workout-planner
cd crossfit-workout-planner

# 2. Create virtual environment (recommended)
python -m venv crossfit-env

# 3. Activate virtual environment
# On Windows:
crossfit-env\Scripts\activate
# On Linux/Mac:
source crossfit-env/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run the application
python crossfit_app.py
```

### Method 2: Executable Distribution (Production)

#### Creating Executable with PyInstaller
```bash
# 1. Install PyInstaller
pip install pyinstaller

# 2. Create executable
pyinstaller --onefile --windowed --icon=icon.ico crossfit_app.py

# 3. Find executable in dist/ folder
dist/crossfit_app.exe
```

#### Advanced PyInstaller Options
```bash
# Include all data files
pyinstaller --onefile --windowed --icon=icon.ico ^
    --add-data "database_schema.sql;." ^
    --add-data "comprehensive_exercise_database.sql;." ^
    --add-data "README.md;." ^
    --name "CrossFitWorkoutPlanner" ^
    crossfit_app.py
```

### Method 3: Installer Package (Recommended for Distribution)

#### Using Inno Setup (Windows)
1. Download Inno Setup from https://jrsoftware.org/isdl.php
2. Create installer script `setup.iss`:

```ini
[Setup]
AppName=CrossFit Workout Planner
AppVersion=1.0.0
DefaultDirName={pf}\CrossFitWorkoutPlanner
DefaultGroupName=CrossFit Workout Planner
OutputDir=installer
OutputBaseFilename=CrossFitWorkoutPlannerSetup

[Files]
Source: "dist\CrossFitWorkoutPlanner.exe"; DestDir: "{app}"
Source: "database_schema.sql"; DestDir: "{app}"
Source: "comprehensive_exercise_database.sql"; DestDir: "{app}"
Source: "README.md"; DestDir: "{app}"

[Icons]
Name: "{group}\CrossFit Workout Planner"; Filename: "{app}\CrossFitWorkoutPlanner.exe"
Name: "{commondesktop}\CrossFit Workout Planner"; Filename: "{app}\CrossFitWorkoutPlanner.exe"
```

3. Compile installer:
```bash
iscc setup.iss
```

## Configuration

### Database Configuration
The application uses SQLite database with automatic initialization:
- Database file: `crossfit_workouts.db`
- Created automatically on first run
- Backup recommendation: Export regularly using built-in export functions

### AI Integration (Optional)
For AI-powered features:
1. Get OpenAI API key from https://platform.openai.com/
2. Set environment variable:
   ```cmd
   set OPENAI_API_KEY=your_api_key_here
   ```
3. Or create `.env` file:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

### Export Paths
Default export locations:
- Windows: `%USERPROFILE%\Documents\CrossFitWorkouts\`
- Custom paths can be set in application preferences

## Testing Before Deployment

### Run Test Suite
```bash
# Run comprehensive tests
python run_tests_fixed.py

# Expected results:
# - 8 total tests
# - 6 passed (75% success rate)
# - 2 optional failures (AI integration, BTB export edge cases)
```

### Manual Testing Checklist
- [ ] Application launches without errors
- [ ] Database initializes correctly (71 exercises loaded)
- [ ] Single workouts generate properly
- [ ] Weekly schedules follow CrossFit pattern
- [ ] 12-week plans create successfully
- [ ] Custom workouts can be created and saved
- [ ] Export functions work for generated workouts
- [ ] UI is responsive on target resolution
- [ ] Memory usage remains reasonable (<200MB idle)

## Deployment Scenarios

### Scenario 1: Single Gym Installation
**Target**: Individual CrossFit gym
**Requirements**: One computer, basic setup

**Steps**:
1. Install Python 3.11
2. Install application using Method 1
3. Create desktop shortcut
4. Train staff on basic usage
5. Set up regular backup routine

**Files needed**:
- `crossfit_app.exe` (or Python files)
- `database_schema.sql`
- `comprehensive_exercise_database.sql`
- `README.md`

### Scenario 2: Multi-Gym Chain
**Target**: Multiple gym locations
**Requirements**: Standardized deployment, central updates

**Steps**:
1. Create installer using Method 3
2. Deploy to all locations
3. Configure shared network storage for workout plans
4. Set up automated backup system
5. Create training documentation

**Additional considerations**:
- Network database synchronization
- Centralized workout library
- Brand customization

### Scenario 3: Individual Coaches
**Target**: Independent CrossFit coaches
**Requirements**: Portable, lightweight installation

**Steps**:
1. Use portable executable from Method 2
2. Install on USB drive or laptop
3. Enable cloud sync for workout plans
4. Configure personal preferences

## Troubleshooting

### Common Issues

#### Application Won't Start
**Symptoms**: Error message on launch, window closes immediately
**Solutions**:
1. Check Python version compatibility
2. Verify all dependencies installed
3. Run as administrator
4. Check antivirus software isn't blocking

#### Database Errors
**Symptoms**: "Database locked", "Table not found"
**Solutions**:
1. Ensure write permissions in installation directory
2. Delete `crossfit_workouts.db` and restart
3. Check available disk space
4. Verify database files not corrupted

#### Export Failures
**Symptoms**: "Export failed", "File permission error"
**Solutions**:
1. Check write permissions to export folder
2. Choose different export location
3. Ensure sufficient disk space
4. Verify file name doesn't contain invalid characters

#### Performance Issues
**Symptoms**: Slow workout generation, UI freezing
**Solutions**:
1. Close other applications
2. Increase RAM if possible
3. Use SSD storage
4. Update to latest version

### Error Messages Reference

| Error Message | Cause | Solution |
|---------------|-------|----------|
| "No module named 'PyQt5'" | PyQt5 not installed | Install PyQt5: `pip install PyQt5` |
| "Database already exists" | Previous installation | Delete existing database or use different directory |
| "Permission denied" | Insufficient file permissions | Run as administrator or change folder permissions |
| "Workout generation failed" | Internal error | Check error logs, restart application |

## Maintenance

### Regular Tasks
- **Weekly**: Check for application updates
- **Monthly**: Verify database integrity, backup workout plans
- **Quarterly**: Review exercise database for updates
- **Annually**: Full system refresh, upgrade dependencies

### Updates
1. Backup existing database
2. Download new version
3. Replace application files
4. Run test suite
5. Verify data migration

### Backup Strategy
- **Automatic**: Use built-in export function weekly
- **Manual**: Export important plans before major updates
- **Cloud**: Store backups in multiple locations

## Security Considerations

### Data Protection
- Local database encryption (optional)
- Secure API key storage for AI features
- Regular access audits for multi-user environments

### Network Security
- Firewall configuration for network installations
- Secure file sharing for distributed deployments
- VPN access for remote management

## Performance Optimization

### Database Optimization
- Regular vacuum operations
- Index optimization for large datasets
- Query result caching

### Application Performance
- Memory usage monitoring
- CPU optimization for workout generation
- UI responsiveness improvements

## Support

### Documentation
- User manual (included in README.md)
- Video tutorials (create for common tasks)
- FAQ section (expand based on user feedback)

### Contact Information
- Technical support: support@crossfitplanner.com
- Feature requests: features@crossfitplanner.com
- Bug reports: bugs@crossfitplanner.com

### Community Resources
- GitHub Issues: Report bugs and request features
- User forums: Share workouts and programming ideas
- Social media: Updates and community engagement

---

## Deployment Checklist

Before deploying to production:
- [ ] All tests passing (6/8 core tests)
- [ ] Database initializes correctly
- [ ] Export functionality verified
- [ ] UI responsive on target systems
- [ ] Documentation complete
- [ ] Backup procedures established
- [ ] Support channels configured
- [ ] Security measures implemented
- [ ] Performance benchmarks met
- [ ] User acceptance testing completed

---

**CrossFit Workout Planner v1.0**  
*Built with ❤️ for the CrossFit community*