"""
Beyond the Whiteboard Export Module
Handles exporting workouts to Beyond the Whiteboard format
"""

import json
import csv
from datetime import datetime
from typing import Dict, List, Optional
import sqlite3

class BeyondWhiteboardExporter:
    """Export workouts in Beyond the Whiteboard compatible formats"""
    
    def __init__(self, db_path: str = "crossfit_workouts.db"):
        self.db_path = db_path
    
    def export_workout(self, workout_id: int, format_type: str = 'json') -> Dict:
        """Export single workout in BTB format"""
        
        # Get workout from database
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT w.*, t.name as template_name, t.priority_type
            FROM workouts w
            LEFT JOIN workout_templates t ON w.template_id = t.id
            WHERE w.id = ?
        """, (workout_id,))
        
        workout = cursor.fetchone()
        if not workout:
            conn.close()
            return {'error': 'Workout not found'}
        
        # Get exercises
        cursor.execute("""
            SELECT we.*, e.name as exercise_name, e.description as exercise_description
            FROM workout_exercises we
            JOIN exercises e ON we.exercise_id = e.id
            WHERE we.workout_id = ?
            ORDER BY we.order_position
        """, (workout_id,))
        
        exercises = cursor.fetchall()
        conn.close()
        
        # Format based on workout type
        if format_type == 'json':
            return self._format_btb_json(workout, exercises)
        elif format_type == 'csv':
            return self._format_btb_csv(workout, exercises)
        elif format_type == 'wodify':
            return self._format_wodify(workout, exercises)
        else:
            return self._format_btb_json(workout, exercises)
    
    def _format_btb_json(self, workout: tuple, exercises: List[tuple]) -> Dict:
        """Format workout for Beyond the Whiteboard JSON import"""
        
        workout_name = workout[1]
        workout_desc = workout[2]
        workout_type = workout[3]
        
        btb_format = {
            'workout_name': workout_name,
            'description': workout_desc or '',
            'workout_type': self._map_workout_type(workout_type),
            'exercises': [],
            'scoring_type': self._determine_scoring_type(workout_type, exercises),
            'time_cap': None,
            'rounds': None
        }
        
        # Process exercises
        for ex in exercises:
            if len(ex) >= 17:  # Ensure tuple has enough elements
                exercise_data = self._format_exercise(ex)
                btb_format['exercises'].append(exercise_data)
        
        # Add workout-specific formatting
        if workout_type == 'triplet':
            btb_format['time_cap'] = 20
            btb_format['scoring_type'] = 'AMRAP'
        elif workout_type == 'couplet':
            btb_format['rounds'] = 5
            btb_format['scoring_type'] = 'For Time'
        
        return btb_format
    
    def _format_btb_csv(self, workout: tuple, exercises: List[tuple]) -> str:
        """Format workout for Beyond the Whiteboard CSV import"""
        
        csv_lines = []
        
        # Header
        csv_lines.append('Exercise,Reps,Weight,Distance,Rounds,Time Cap,Notes')
        
        workout_name = workout[1]
        csv_lines.append(f'Workout,{workout_name},,,,,')
        
        # Process each exercise
        for i, ex in enumerate(exercises, 1):
            if len(ex) >= 17:  # Ensure tuple has enough elements
                exercise_name = ex[16]
                reps = ex[5] if len(ex) > 5 else ''
                weight = ex[6] if len(ex) > 6 else ''
                distance = ex[7] if len(ex) > 7 else ''
                notes = ex[11] if len(ex) > 11 else ''
                
                csv_line = f'{exercise_name},{reps},{weight},{distance},,,{notes}'
                csv_lines.append(csv_line)
        
        return '\n'.join(csv_lines)
    
    def _format_wodify(self, workout: tuple, exercises: List[tuple]) -> Dict:
        """Format workout for Wodify import"""
        
        workout_name = workout[1]
        workout_type = workout[3]
        
        wodify_format = {
            'name': workout_name,
            'type': 'WOD',
            'description': workout[2] or '',
            'movements': [],
            'scoring': self._determine_scoring_type(workout_type, exercises)
        }
        
        for ex in exercises:
            # Handle different tuple sizes safely
            if len(ex) < 17:
                movement = {
                    'name': 'Unknown Exercise',
                    'reps': '',
                    'weight': '',
                    'distance': '',
                    'notes': ''
                }
            else:
                movement = {
                    'name': ex[16],
                    'reps': ex[5] if len(ex) > 5 else '',
                    'weight': ex[6] if len(ex) > 6 else '',
                    'distance': ex[7] if len(ex) > 7 else '',
                    'notes': ex[11] if len(ex) > 11 else ''
                }
            wodify_format['movements'].append(movement)
        
        return wodify_format
    
    def _format_exercise(self, exercise: tuple) -> Dict:
        """Format individual exercise data"""
        
        # Handle different tuple sizes safely
        if len(exercise) < 17:
            return {
                'name': 'Unknown Exercise',
                'reps': '',
                'weight': '',
                'distance': '',
                'notes': '',
                'movement_type': 'Other'
            }
        
        exercise_name = exercise[16]
        reps = exercise[5] if len(exercise) > 5 else ''
        weight = exercise[6] if len(exercise) > 6 else ''
        distance = exercise[7] if len(exercise) > 7 else ''
        notes = exercise[11] if len(exercise) > 11 else ''
        
        exercise_data = {
            'name': exercise_name,
            'reps': reps,
            'weight': weight,
            'distance': distance,
            'notes': notes
        }
        
        # Add movement type for categorization
        exercise_data['movement_type'] = self._categorize_movement(exercise_name)
        
        return exercise_data
    
    def _map_workout_type(self, workout_type: str) -> str:
        """Map internal workout type to BTB format"""
        
        type_mapping = {
            'single_element': 'Strength/Skill',
            'couplet': 'Couplet',
            'triplet': 'Triplet',
            'strength': 'Strength',
            'wod': 'WOD'
        }
        
        return type_mapping.get(workout_type, 'WOD')
    
    def _determine_scoring_type(self, workout_type: str, exercises: List[tuple]) -> str:
        """Determine how the workout should be scored"""
        
        if workout_type == 'triplet':
            return 'AMRAP'
        elif workout_type == 'couplet':
            return 'For Time'
        elif workout_type == 'single_element':
            # Check if it's a lift (for weight) or other
            if any('lift' in ex[16].lower() or 'press' in ex[16].lower() or 'squat' in ex[16].lower() 
                   for ex in exercises):
                return 'Weight'
            else:
                return 'Time'
        else:
            return 'For Time'
    
    def _categorize_movement(self, exercise_name: str) -> str:
        """Categorize exercise movement type"""
        
        name_lower = exercise_name.lower()
        
        # Weightlifting movements
        weightlifting = ['snatch', 'clean', 'jerk', 'press', 'squat', 'deadlift']
        if any(movement in name_lower for movement in weightlifting):
            return 'Weightlifting'
        
        # Gymnastics movements  
        gymnastics = ['pull-up', 'push-up', 'dip', 'handstand', 'muscle-up', 'rope climb', 'burpee']
        if any(movement in name_lower for movement in gymnastics):
            return 'Gymnastics'
        
        # Monostructural (cardio)
        cardio = ['run', 'row', 'bike', 'ski', 'jump rope']
        if any(movement in name_lower for movement in cardio):
            return 'Monostructural'
        
        return 'Other'
    
    def export_training_plan(self, plan_id: int, format_type: str = 'json') -> Dict:
        """Export entire training plan"""
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get plan info
        cursor.execute("SELECT * FROM training_plans WHERE id = ?", (plan_id,))
        plan = cursor.fetchone()
        
        if not plan:
            conn.close()
            return {'error': 'Plan not found'}
        
        # Get all workouts in the plan
        cursor.execute("""
            SELECT pdw.*, w.name as workout_name, w.description
            FROM plan_daily_workouts pdw
            JOIN workouts w ON pdw.strength_workout_id = w.id OR pdw.wod_workout_id = w.id
            WHERE pdw.plan_id = ?
            ORDER BY pdw.day_number
        """, (plan_id,))
        
        plan_workouts = cursor.fetchall()
        conn.close()
        
        plan_export = {
            'plan_name': plan[1],
            'description': plan[2],
            'theme': plan[3],
            'duration_weeks': plan[4],
            'start_date': plan[5],
            'end_date': plan[6],
            'workouts': []
        }
        
        # Group workouts by week
        weekly_schedule = {}
        for workout in plan_workouts:
            week = (workout[2] - 1) // 7 + 1
            day_name = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'][workout[3] - 1]
            
            if week not in weekly_schedule:
                weekly_schedule[week] = {}
            
            weekly_schedule[week][day_name] = {
                'day_number': workout[2],
                'strength_workout': workout[6],
                'wod_workout': workout[7],
                'notes': workout[8]
            }
        
        plan_export['weekly_schedule'] = weekly_schedule
        
        if format_type == 'json':
            return plan_export
        else:
            return plan_export
    
    def generate_btb_import_file(self, workouts: List[int], filename: str = None) -> str:
        """Generate a complete BTB import file with multiple workouts"""
        
        if not filename:
            filename = f"btb_import_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        import_data = {
            'version': '1.0',
            'created_date': datetime.now().isoformat(),
            'source': 'CrossFit Workout Planner',
            'workouts': []
        }
        
        for workout_id in workouts:
            workout_export = self.export_workout(workout_id, 'json')
            if 'error' not in workout_export:
                import_data['workouts'].append(workout_export)
        
        # Save to file
        with open(filename, 'w') as f:
            json.dump(import_data, f, indent=2)
        
        return filename
    
    def export_to_csv_batch(self, workout_ids: List[int], filename: str = None) -> str:
        """Export multiple workouts to CSV format"""
        
        if not filename:
            filename = f"workouts_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        with open(filename, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            
            # Write header
            writer.writerow(['Workout Name', 'Exercise', 'Reps', 'Weight', 'Distance', 'Rounds', 'Time Cap', 'Notes', 'Scoring Type'])
            
            for workout_id in workout_ids:
                # Get workout data
                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()
                
                cursor.execute("SELECT * FROM workouts WHERE id = ?", (workout_id,))
                workout = cursor.fetchone()
                
                cursor.execute("""
                    SELECT we.*, e.name as exercise_name
                    FROM workout_exercises we
                    JOIN exercises e ON we.exercise_id = e.id
                    WHERE we.workout_id = ?
                    ORDER BY we.order_position
                """, (workout_id,))
                
                exercises = cursor.fetchall()
                conn.close()
                
                if workout:
                    workout_name = workout[1]
                    workout_type = workout[3]
                    scoring_type = self._determine_scoring_type(workout_type, exercises)
                    
                    # Write workout header
                    writer.writerow([workout_name, '', '', '', '', '', '', '', scoring_type])
                    
                    # Write exercises
                    for ex in exercises:
                        writer.writerow([
                            '',  # Empty workout name for exercises
                            ex[16],  # exercise name
                            ex[5] or '',  # reps
                            ex[6] or '',  # weight
                            ex[7] or '',  # distance
                            '',  # rounds (added in workout type row)
                            '',  # time cap (added in workout type row)
                            ex[11] or ''  # notes
                        ])
        
        return filename
    
    def create_printable_workout(self, workout_id: int) -> Dict:
        """Create printable workout format with coach notes"""
        
        workout_data = self.export_workout(workout_id, 'json')
        
        if 'error' in workout_data:
            return workout_data
        
        printable = {
            'workout': workout_data,
            'coach_notes': self._generate_coach_notes(workout_data),
            'warmup': self._generate_warmup(workout_data),
            'cooldown': self._generate_cooldown(workout_data),
            'scaling_options': self._generate_scaling_options(workout_data)
        }
        
        return printable
    
    def _generate_coach_notes(self, workout_data: Dict) -> List[str]:
        """Generate coaching notes for the workout"""
        
        notes = []
        workout_type = workout_data.get('workout_type', '')
        
        if 'Triplet' in workout_type:
            notes.append("This is a 20-minute AMRAP. Pacing is key - start at about 70% effort.")
            notes.append("Focus on smooth transitions between movements.")
        elif 'Couplet' in workout_type:
            notes.append("Complete 5 rounds as fast as possible.")
            notes.append("Break sets strategically to maintain intensity.")
        elif 'Strength' in workout_type:
            notes.append("Focus on perfect form over heavy weight.")
            notes.append("Take adequate rest between heavy sets (3-5 minutes).")
        
        # Movement-specific notes
        for exercise in workout_data.get('exercises', []):
            exercise_name = exercise.get('name', '').lower()
            if 'snatch' in exercise_name:
                notes.append("For snatches: explosive hip extension, fast pull under the bar.")
            elif 'pull-up' in exercise_name:
                notes.append("For pull-ups: full range of motion, controlled descent.")
        
        return notes
    
    def _generate_warmup(self, workout_data: Dict) -> List[str]:
        """Generate appropriate warmup for the workout"""
        
        warmup = [
            "Row 500m easy pace",
            "Dynamic stretching (arm circles, leg swings, hip circles)",
            "Activation work (bird dogs, dead bugs, glute bridges)"
        ]
        
        # Add movement-specific warmup
        for exercise in workout_data.get('exercises', []):
            exercise_name = exercise.get('name', '').lower()
            if any(movement in exercise_name for movement in ['squat', 'clean', 'snatch']):
                warmup.insert(-1, "Air squats and hip opener stretches")
                break
            elif any(movement in exercise_name for movement in ['pull-up', 'muscle-up']):
                warmup.insert(-1, "Scapular pull-ups and shoulder dislocates")
                break
        
        return warmup
    
    def _generate_cooldown(self, workout_data: Dict) -> List[str]:
        """Generate appropriate cooldown"""
        
        return [
            "Light row or bike (3-5 minutes)",
            "Static stretching for major muscle groups worked",
            "Foam rolling if needed"
        ]
    
    def _generate_scaling_options(self, workout_data: Dict) -> Dict:
        """Generate scaling options for the workout"""
        
        scaling = {
            'beginner': {},
            'intermediate': {},
            'advanced': {}
        }
        
        for exercise in workout_data.get('exercises', []):
            exercise_name = exercise.get('name', '')
            
            if 'pull-up' in exercise_name:
                scaling['beginner'][exercise_name] = "Jumping pull-ups or ring rows"
                scaling['intermediate'][exercise_name] = "Band-assisted pull-ups"
                scaling['advanced'][exercise_name] = "Chest-to-bar pull-ups"
            elif 'handstand' in exercise_name:
                scaling['beginner'][exercise_name] = "Pike push-ups or wall walks"
                scaling['intermediate'][exercise_name] = "Box handstand push-ups"
                scaling['advanced'][exercise_name] = "Strict handstand push-ups"
            elif 'clean' in exercise_name or 'snatch' in exercise_name:
                scaling['beginner'][exercise_name] = "Light weight, focus on form"
                scaling['intermediate'][exercise_name] = "Moderate weight (65-75%)"
                scaling['advanced'][exercise_name] = "Heavy weight (85-95%)"
        
        return scaling

if __name__ == "__main__":
    # Test the exporter
    exporter = BeyondWhiteboardExporter()
    
    # You would need a valid workout_id to test
    # workout_id = 1
    # exported = exporter.export_workout(workout_id, 'json')
    # print(json.dumps(exported, indent=2))
    
    print("Beyond the Whiteboard Exporter initialized")