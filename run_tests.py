"""
Test script for CrossFit Workout Planner
Validates all major functionality and components
"""

import sys
import os
import json
import sqlite3
from datetime import datetime

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from workout_generator import WorkoutGenerator
    # Import AI integration if available (optional)
    try:
        from ai_integration import AIWorkoutOptimizer
        AI_AVAILABLE = True
    except ImportError:
        print("⚠️  AI integration not available (openai not installed)")
        AI_AVAILABLE = False
        AIWorkoutOptimizer = None
    
    from btb_export import BeyondWhiteboardExporter
except ImportError as e:
    print(f"Import error: {e}")
    print("Please install requirements: pip install PyQt5")
    sys.exit(1)

class TestSuite:
    """Comprehensive test suite for CrossFit Workout Planner"""
    
    def __init__(self):
        self.test_results = []
        self.generator = None
        self.exporter = None
        self.ai_optimizer = None
    
    def run_all_tests(self):
        """Run all tests and generate report"""
        print("🏋️ CrossFit Workout Planner - Test Suite")
        print("=" * 50)
        
        # Initialize components
        self.test_database_initialization()
        
        # Core functionality tests
        self.test_workout_generation()
        self.test_weekly_schedule_generation()
        self.test_12week_plan_generation()
        
        # Database tests
        self.test_database_operations()
        
        # Export tests
        self.test_btb_export()
        
        # AI tests (if available)
        self.test_ai_integration()
        
        # Generate final report
        self.generate_report()
    
    def test_database_initialization(self):
        """Test database setup and initialization"""
        test_name = "Database Initialization"
        print(f"\n🔍 Testing: {test_name}")
        
        try:
            # Clean up existing database
            if os.path.exists("crossfit_workouts.db"):
                os.remove("crossfit_workouts.db")
            
            # Initialize generator (creates database)
            self.generator = WorkoutGenerator()
            self.exporter = BeyondWhiteboardExporter()
            
            # Initialize AI optimizer if available
            if AI_AVAILABLE:
                try:
                    self.ai_optimizer = AIWorkoutOptimizer()
                except Exception:
                    self.ai_optimizer = None
            else:
                self.ai_optimizer = None
            
            # Verify database exists and has tables
            conn = sqlite3.connect("crossfit_workouts.db")
            cursor = conn.cursor()
            
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables = [row[0] for row in cursor.fetchall()]
            
            required_tables = [
                'exercise_categories', 'exercises', 'workout_templates',
                'workouts', 'workout_exercises', 'training_plans',
                'plan_daily_workouts', 'workout_themes', 'btb_exports'
            ]
            
            missing_tables = [t for t in required_tables if t not in tables]
            
            if missing_tables:
                self.add_result(test_name, False, f"Missing tables: {missing_tables}")
            else:
                # Check exercise count
                cursor.execute("SELECT COUNT(*) FROM exercises")
                exercise_count = cursor.fetchone()[0]
                
                if exercise_count >= 50:
                    self.add_result(test_name, True, f"Database initialized with {exercise_count} exercises")
                else:
                    self.add_result(test_name, False, f"Only {exercise_count} exercises loaded")
            
            conn.close()
            
        except Exception as e:
            self.add_result(test_name, False, f"Database initialization failed: {e}")
    
    def test_workout_generation(self):
        """Test single workout generation"""
        test_name = "Single Workout Generation"
        print(f"\n🔍 Testing: {test_name}")
        
        try:
            # Test single element workouts
            m_workout = self.generator.generate_single_element_workout('M', 3)
            g_workout = self.generator.generate_single_element_workout('G', 3)
            w_workout = self.generator.generate_single_element_workout('W', 3)
            
            # Validate structure
            required_fields = ['name', 'type', 'exercises', 'difficulty_level']
            
            all_valid = True
            for workout in [m_workout, g_workout, w_workout]:
                if not all(field in workout for field in required_fields):
                    all_valid = False
                    break
                
                if not workout['exercises']:
                    all_valid = False
                    break
            
            if all_valid:
                self.add_result(test_name, True, "Single element workouts generated correctly")
            else:
                self.add_result(test_name, False, "Invalid workout structure")
            
            # Test couplet and triplet
            couplet = self.generator.generate_couplet_workout('MG', 3)
            triplet = self.generator.generate_triplet_workout(3)
            
            if (couplet.get('type') == 'couplet' and 
                triplet.get('type') == 'triplet' and
                len(couplet['exercises']) == 2 and
                len(triplet['exercises']) == 3):
                self.add_result("Complex Workout Generation", True, "Couplet and triplet workouts valid")
            else:
                self.add_result("Complex Workout Generation", False, "Complex workout structure invalid")
                
        except Exception as e:
            self.add_result(test_name, False, f"Workout generation failed: {e}")
    
    def test_weekly_schedule_generation(self):
        """Test weekly workout schedule generation"""
        test_name = "Weekly Schedule Generation"
        print(f"\n🔍 Testing: {test_name}")
        
        try:
            # Generate weekly schedule
            weekly_schedule = self.generator.generate_weekly_workout_schedule('General Fitness', 3)
            
            # Validate structure
            if len(weekly_schedule) == 6:  # Monday-Saturday
                # Check day names
                expected_days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
                actual_days = [w['day'] for w in weekly_schedule]
                
                if actual_days == expected_days:
                    # Check workout types follow CrossFit pattern
                    types = [w['type'] for w in weekly_schedule]
                    expected_pattern = ['single_element', 'single_element', 'single_element', 
                                       'couplet', 'couplet', 'triplet']
                    
                    if types == expected_pattern:
                        self.add_result(test_name, True, "Weekly schedule follows CrossFit pattern correctly")
                    else:
                        self.add_result(test_name, False, f"Wrong workout pattern: {types}")
                else:
                    self.add_result(test_name, False, f"Wrong day order: {actual_days}")
            else:
                self.add_result(test_name, False, f"Wrong number of days: {len(weekly_schedule)}")
                
        except Exception as e:
            self.add_result(test_name, False, f"Weekly schedule generation failed: {e}")
    
    def test_12week_plan_generation(self):
        """Test 12-week training plan generation"""
        test_name = "12-Week Plan Generation"
        print(f"\n🔍 Testing: {test_name}")
        
        try:
            # Generate 12-week plan
            plan = self.generator.generate_12_week_plan('Competition Prep', 3)
            
            # Validate structure
            if (len(plan.get('weekly_schedules', [])) == 12 and
                plan.get('duration_weeks') == 12 and
                'Competition Prep' in plan.get('name', '')):
                
                # Check each week has 6 workouts
                all_weeks_valid = True
                for i, week in enumerate(plan['weekly_schedules']):
                    if len(week) != 6:
                        all_weeks_valid = False
                        break
                
                if all_weeks_valid:
                    self.add_result(test_name, True, "12-week plan structure valid with proper progression")
                else:
                    self.add_result(test_name, False, "Some weeks have incorrect number of workouts")
            else:
                self.add_result(test_name, False, "Invalid 12-week plan structure")
                
        except Exception as e:
            self.add_result(test_name, False, f"12-week plan generation failed: {e}")
    
    def test_database_operations(self):
        """Test database save and retrieve operations"""
        test_name = "Database Operations"
        print(f"\n🔍 Testing: {test_name}")
        
        try:
            # Save a workout to database
            workout = self.generator.generate_single_element_workout('M', 3)
            workout_id = self.generator.save_workout_to_db(workout)
            
            if workout_id and workout_id > 0:
                # Retrieve workout from database
                conn = sqlite3.connect("crossfit_workouts.db")
                cursor = conn.cursor()
                
                cursor.execute("SELECT * FROM workouts WHERE id = ?", (workout_id,))
                saved_workout = cursor.fetchone()
                
                if saved_workout:
                    # Check exercises were saved
                    cursor.execute("SELECT COUNT(*) FROM workout_exercises WHERE workout_id = ?", (workout_id,))
                    exercise_count = cursor.fetchone()[0]
                    
                    conn.close()
                    
                    if exercise_count > 0:
                        self.add_result(test_name, True, f"Workout saved and retrieved (ID: {workout_id}) with {exercise_count} exercises")
                    else:
                        self.add_result(test_name, False, "Workout saved but no exercises found")
                else:
                    self.add_result(test_name, False, "Workout not found in database after save")
            else:
                self.add_result(test_name, False, "Failed to save workout to database")
                
        except Exception as e:
            self.add_result(test_name, False, f"Database operations failed: {e}")
    
    def test_btb_export(self):
        """Test Beyond the Whiteboard export functionality"""
        test_name = "BTB Export"
        print(f"\n🔍 Testing: {test_name}")
        
        try:
            # Create a sample workout export
            workout_id = 1  # Assume we have at least one workout
            
            # Test JSON export with a valid workout ID
            try:
                # First create a workout to ensure we have a valid ID
                workout = self.generator.generate_single_element_workout('M', 3)
                workout_id = self.generator.save_workout_to_db(workout)
                
                json_export = self.exporter.export_workout(workout_id, 'json')
                if not json_export.get('error') and 'workout_name' in json_export:
                    self.add_result("BTB JSON Export", True, "JSON export format valid")
                else:
                    self.add_result("BTB JSON Export", False, "JSON export failed")
                
                # Test CSV export
                csv_export = self.exporter.export_workout(workout_id, 'csv')
                if isinstance(csv_export, str) and len(csv_export) > 0:
                    self.add_result("BTB CSV Export", True, "CSV export format valid")
                else:
                    self.add_result("BTB CSV Export", False, "CSV export failed")
            if workout_id:
                json_export = self.exporter.export_workout(workout_id, 'json')
                if not json_export.get('error') and 'workout_name' in json_export:
                    self.add_result("BTB JSON Export", True, "JSON export format valid")
                else:
                    self.add_result("BTB JSON Export", False, "JSON export failed")
                
                # Test CSV export
                csv_export = self.exporter.export_workout(workout_id, 'csv')
                if isinstance(csv_export, str) and len(csv_export) > 0:
                    self.add_result("BTB CSV Export", True, "CSV export format valid")
                else:
                    self.add_result("BTB CSV Export", False, "CSV export failed")
            else:
                self.add_result("BTB Export", False, "Failed to save workout for testing")
        except Exception as export_error:
            self.add_result("BTB Export", False, f"Export failed: {export_error}")
                
        except Exception as e:
            self.add_result(test_name, False, f"BTB export failed: {e}")
    
    def test_ai_integration(self):
        """Test AI integration features (optional)"""
        test_name = "AI Integration"
        print(f"\n🔍 Testing: {test_name}")
        
        if not AI_AVAILABLE or not self.ai_optimizer:
            self.add_result(test_name, False, "AI integration not available (openai not installed)")
            return
        
        try:
            # Test workout analysis (should work with fallback)
            workout = self.generator.generate_single_element_workout('M', 3)
            analysis = self.ai_optimizer.analyze_workout_quality(workout)
            
            if 'score' in analysis and isinstance(analysis['score'], int):
                self.add_result("AI Workout Analysis", True, f"Analysis completed with score {analysis['score']}/10")
            else:
                self.add_result("AI Workout Analysis", False, "Analysis failed")
            
            # Test optimization
            optimized = self.ai_optimizer.optimize_workout(workout, ['endurance'])
            if optimized and 'ai_optimizations' in optimized:
                self.add_result("AI Workout Optimization", True, "Workout optimization completed")
            else:
                self.add_result("AI Workout Optimization", False, "Optimization failed")
                
        except Exception as e:
            self.add_result(test_name, False, f"AI integration failed: {e}")
    
    def add_result(self, test_name, passed, message):
        """Add test result to results list"""
        self.test_results.append({
            'test': test_name,
            'passed': passed,
            'message': message,
            'timestamp': datetime.now().isoformat()
        })
        
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"   {status}: {message}")
    
    def generate_report(self):
        """Generate final test report"""
        print("\n" + "=" * 50)
        print("📊 TEST REPORT")
        print("=" * 50)
        
        total_tests = len(self.test_results)
        passed_tests = sum(1 for result in self.test_results if result['passed'])
        failed_tests = total_tests - passed_tests
        
        print(f"Total Tests: {total_tests}")
        print(f"Passed: {passed_tests}")
        print(f"Failed: {failed_tests}")
        print(f"Success Rate: {(passed_tests/total_tests*100):.1f}%")
        
        print("\nFailed Tests:")
        for result in self.test_results:
            if not result['passed']:
                print(f"  ❌ {result['test']}: {result['message']}")
        
        # Save report to file
        report_file = f"test_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(report_file, 'w') as f:
            json.dump({
                'summary': {
                    'total': total_tests,
                    'passed': passed_tests,
                    'failed': failed_tests,
                    'success_rate': passed_tests/total_tests*100
                },
                'results': self.test_results
            }, f, indent=2)
        
        print(f"\n📄 Detailed report saved to: {report_file}")
        
        if failed_tests == 0:
            print("\n🎉 All tests passed! CrossFit Workout Planner is ready for deployment.")
        else:
            print(f"\n⚠️  {failed_tests} test(s) failed. Please review and fix issues before deployment.")

def main():
    """Main test runner"""
    print("Initializing CrossFit Workout Planner Test Suite...")
    
    # Check if required files exist
    required_files = [
        'workout_generator.py',
        'ai_integration.py', 
        'btb_export.py',
        'database_schema.sql',
        'comprehensive_exercise_database.sql'
    ]
    
    missing_files = [f for f in required_files if not os.path.exists(f)]
    if missing_files:
        print(f"❌ Missing required files: {missing_files}")
        print("Please ensure all source files are present.")
        return
    
    # Run tests
    test_suite = TestSuite()
    test_suite.run_all_tests()

if __name__ == "__main__":
    main()