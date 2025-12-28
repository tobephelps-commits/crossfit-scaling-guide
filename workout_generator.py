"""
CrossFit Workout Generator
Based on Greg Glassman's theoretical template for CrossFit programming
Implements the M-G-W modalities and workout structures described in the CrossFit Journal article
"""

import sqlite3
import random
import json
from datetime import datetime, timedelta
from typing import List, Dict, Tuple, Optional

class WorkoutGenerator:
    def __init__(self, db_path: str = "crossfit_workouts.db"):
        self.db_path = db_path
        self.initialize_database()
        
    def initialize_database(self):
        """Initialize the database with schema and exercise data"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Read and execute schema
        with open('database_schema.sql', 'r') as f:
            schema = f.read()
        cursor.executescript(schema)
        
        # Read and insert exercise data
        with open('comprehensive_exercise_database.sql', 'r') as f:
            exercise_data = f.read()
        cursor.executescript(exercise_data)
        
        conn.commit()
        conn.close()
    
    def get_exercises_by_category(self, category_abbreviation: str) -> List[Dict]:
        """Get exercises by category (M, G, or W)"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT e.* FROM exercises e
            JOIN exercise_categories ec ON e.category_id = ec.id
            WHERE ec.abbreviation = ?
            ORDER BY e.name
        """, (category_abbreviation,))
        
        columns = [description[0] for description in cursor.description]
        exercises = [dict(zip(columns, row)) for row in cursor.fetchall()]
        
        conn.close()
        return exercises
    
    def get_workout_template(self, template_type: str) -> Dict:
        """Get workout template by type"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM workout_templates 
            WHERE template_type = ?
        """, (template_type,))
        
        columns = [description[0] for description in cursor.description]
        result = cursor.fetchone()
        
        conn.close()
        
        if result:
            return dict(zip(columns, result))
        return {}
    
    def generate_single_element_workout(self, day_type: str, difficulty: int = 3) -> Dict:
        """Generate single element workout based on CrossFit template"""
        templates = {
            'M': 'Single Element - Metabolic',
            'G': 'Single Element - Gymnastics', 
            'W': 'Single Element - Weightlifting'
        }
        
        template = self.get_workout_template(templates[day_type])
        exercises = self.get_exercises_by_category(day_type)
        
        # Filter by difficulty and select appropriate exercise
        suitable_exercises = [e for e in exercises if e['difficulty_level'] <= difficulty + 1]
        if not suitable_exercises:
            suitable_exercises = exercises
            
        exercise = random.choice(suitable_exercises)
        
        # Generate workout specifics based on day type
        if day_type == 'M':  # Metabolic - long, slow distance
            workout_details = self._generate_metabolic_single(exercise)
        elif day_type == 'G':  # Gymnastics - skill practice
            workout_details = self._generate_gymnastics_single(exercise)
        else:  # Weightlifting - heavy single lift
            workout_details = self._generate_weightlifting_single(exercise)
        
        workout = {
            'name': f"Single Element: {exercise['name']}",
            'type': 'single_element',
            'description': template.get('description', ''),
            'priority_type': template.get('priority_type', ''),
            'exercises': [workout_details],
            'template_id': template.get('id'),
            'difficulty_level': difficulty,
            'estimated_duration': workout_details.get('duration', 30)
        }
        
        return workout
    
    def generate_couplet_workout(self, modalities: str, difficulty: int = 3) -> Dict:
        """Generate couplet workout (task priority - for time, 3-5 rounds)"""
        template = self.get_workout_template('Couplet - Task Priority')
        
        # Get exercises for both modalities
        exercise1_type, exercise2_type = modalities[0], modalities[1]
        exercises1 = self.get_exercises_by_category(exercise1_type)
        exercises2 = self.get_exercises_by_category(exercise2_type)
        
        # Select exercises
        ex1 = random.choice([e for e in exercises1 if e['difficulty_level'] <= difficulty + 1])
        ex2 = random.choice([e for e in exercises2 if e['difficulty_level'] <= difficulty + 1])
        
        # Generate workout details
        workout_ex1 = self._generate_couplet_element(ex1, 'element1')
        workout_ex2 = self._generate_couplet_element(ex2, 'element2')
        
        rounds = random.choice([3, 4, 5])
        
        workout = {
            'name': f"Couplet: {ex1['name']} + {ex2['name']}",
            'type': 'couplet',
            'description': template.get('description', ''),
            'priority_type': template.get('priority_type', ''),
            'exercises': [workout_ex1, workout_ex2],
            'rounds': rounds,
            'template_id': template.get('id'),
            'difficulty_level': difficulty,
            'estimated_duration': 15 + (rounds * 3)
        }
        
        return workout
    
    def generate_triplet_workout(self, difficulty: int = 3) -> Dict:
        """Generate triplet workout (time priority - 20 minutes AMRAP)"""
        template = self.get_workout_template('Triplet - Time Priority')
        
        # Get one exercise from each modality
        m_exercises = self.get_exercises_by_category('M')
        g_exercises = self.get_exercises_by_category('G')
        w_exercises = self.get_exercises_by_category('W')
        
        # Select exercises
        m_ex = random.choice([e for e in m_exercises if e['difficulty_level'] <= difficulty])
        g_ex = random.choice([e for e in g_exercises if e['difficulty_level'] <= difficulty + 1])
        w_ex = random.choice([e for e in w_exercises if e['difficulty_level'] <= difficulty + 1])
        
        # Generate workout details (lighter intensity for AMRAP)
        workout_m = self._generate_triplet_element(m_ex)
        workout_g = self._generate_triplet_element(g_ex)
        workout_w = self._generate_triplet_element(w_ex)
        
        workout = {
            'name': f"Triplet: {m_ex['name']} + {g_ex['name']} + {w_ex['name']}",
            'type': 'triplet',
            'description': template.get('description', ''),
            'priority_type': template.get('priority_type', ''),
            'exercises': [workout_m, workout_g, workout_w],
            'time_cap': 20,
            'template_id': template.get('id'),
            'difficulty_level': difficulty,
            'estimated_duration': 20
        }
        
        return workout
    
    def _generate_metabolic_single(self, exercise: Dict) -> Dict:
        """Generate metabolic conditioning single element workout"""
        if exercise['name'] == 'Run':
            distances = ['5K', '10K', '1 mile', '800m x 4']
            distance = random.choice(distances)
            return {
                'exercise': exercise,
                'workout_type': 'distance',
                'specification': distance,
                'duration': 30 if 'K' in distance else 45,
                'notes': 'Long, slow distance effort. Focus on steady pace.'
            }
        elif exercise['name'] == 'Row':
            distances = ['2000m', '5000m', '1000m x 3']
            distance = random.choice(distances)
            return {
                'exercise': exercise,
                'workout_type': 'distance',
                'specification': distance,
                'duration': 30 if 'm' in distance else 45,
                'notes': 'Maintain consistent stroke rate and power.'
            }
        else:
            return {
                'exercise': exercise,
                'workout_type': 'time',
                'specification': '30 minutes',
                'duration': 30,
                'notes': 'Steady pace, focus on technique and consistency.'
            }
    
    def _generate_gymnastics_single(self, exercise: Dict) -> Dict:
        """Generate gymnastics single element workout"""
        return {
            'exercise': exercise,
            'workout_type': 'skill_practice',
            'specification': '45 minutes practice',
            'duration': 45,
            'notes': f'Focus on technique for {exercise["name"]}. Long rest periods between attempts.',
            'rest_interval': '2-3 minutes between sets'
        }
    
    def _generate_weightlifting_single(self, exercise: Dict) -> Dict:
        """Generate weightlifting single element workout"""
        schemes = ['5-5-5-5-5', '3-3-3-3-3', '5-3-3-2-2-2-1-1-1', '1-1-1-1-1']
        scheme = random.choice(schemes)
        
        return {
            'exercise': exercise,
            'workout_type': 'strength',
            'specification': scheme,
            'duration': 40,
            'notes': f'Heavy {exercise["name"]}. Focus on perfect form. Long rest between heavy sets.',
            'rest_interval': '3-5 minutes between heavy sets'
        }
    
    def _generate_couplet_element(self, exercise: Dict, position: str) -> Dict:
        """Generate workout element for couplet"""
        base_reps = self._get_base_reps(exercise, intensity='moderate')
        reps = random.choice(base_reps)
        
        if exercise['category_id'] in [1, 2]:  # Metabolic or Gymnastics
            return {
                'exercise': exercise,
                'reps': reps,
                'notes': f'Moderate to high intensity {exercise["name"]}'
            }
        else:  # Weightlifting
            # Use percentage of body weight or moderate weight
            weights = ['75% BW', '95#', '115#', '135#', '155#']
            weight = random.choice(weights)
            return {
                'exercise': exercise,
                'reps': reps,
                'weight': weight,
                'notes': f'Moderate weight {exercise["name"]}, focus on form'
            }
    
    def _generate_triplet_element(self, exercise: Dict) -> Dict:
        """Generate workout element for triplet (lighter intensity)"""
        base_reps = self._get_base_reps(exercise, intensity='light')
        reps = random.choice(base_reps)
        
        if exercise['category_id'] in [1, 2]:  # Metabolic or Gymnastics
            return {
                'exercise': exercise,
                'reps': reps,
                'notes': f'Light to moderate {exercise["name"]} for high volume'
            }
        else:  # Weightlifting
            weights = ['45#', '65#', '75#', '95#', '95% BW', '50% BW']
            weight = random.choice(weights)
            return {
                'exercise': exercise,
                'reps': reps,
                'weight': weight,
                'notes': f'Light weight {exercise["name"]}, focus on movement quality'
            }
    
    def _get_base_reps(self, exercise: Dict, intensity: str = 'moderate') -> List[str]:
        """Get appropriate rep ranges based on exercise and intensity"""
        if exercise['category_id'] == 1:  # Metabolic
            if intensity == 'light':
                return ['10 cal', '12 cal', '15 cal', '200m', '250m', '300m']
            else:
                return ['15 cal', '20 cal', '400m', '500m', '600m']
        elif exercise['category_id'] == 2:  # Gymnastics
            if intensity == 'light':
                return ['5', '7', '10', '12', '15']
            else:
                return ['7', '10', '12', '15', '20']
        else:  # Weightlifting
            if intensity == 'light':
                return ['5', '7', '10', '12', '15']
            else:
                return ['3', '5', '7', '10', '12']
    
    def generate_weekly_workout_schedule(self, theme: str = 'General Fitness', difficulty: int = 3) -> List[Dict]:
        """Generate weekly workout schedule based on CrossFit 3-day template pattern"""
        
        # Get theme-specific modality weights
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT exercise_category_weights FROM workout_themes WHERE name = ?", (theme,))
        result = cursor.fetchone()
        conn.close()
        
        if result:
            weights = json.loads(result[0])
        else:
            weights = {"M": 0.33, "G": 0.33, "W": 0.34}
        
        # Generate 6 days of workouts (Monday-Saturday)
        weekly_schedule = []
        
        # Week 1 pattern: M-G-W-M-G-W
        day_patterns = [
            ('M', 'single_element'),    # Monday: Single metabolic
            ('G', 'single_element'),    # Tuesday: Single gymnastics  
            ('W', 'single_element'),    # Wednesday: Single weightlifting
            ('MG', 'couplet'),          # Thursday: Metabolic + Gymnastics couplet
            ('GW', 'couplet'),          # Friday: Gymnastics + Weightlifting couplet
            ('MGW', 'triplet')          # Saturday: All three modalities triplet
        ]
        
        for day_num, (modalities, workout_type) in enumerate(day_patterns):
            day_name = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'][day_num]
            
            if workout_type == 'single_element':
                workout = self.generate_single_element_workout(modalities, difficulty)
            elif workout_type == 'couplet':
                workout = self.generate_couplet_workout(modalities, difficulty)
            else:  # triplet
                workout = self.generate_triplet_workout(difficulty)
            
            workout['day'] = day_name
            workout['day_number'] = day_num + 1
            weekly_schedule.append(workout)
        
        return weekly_schedule
    
    def generate_12_week_plan(self, theme: str = 'General Fitness', start_difficulty: int = 3) -> Dict:
        """Generate complete 12-week training plan"""
        
        plan = {
            'name': f'12 Week {theme} Plan',
            'theme': theme,
            'duration_weeks': 12,
            'weekly_schedules': []
        }
        
        # Progressive overload through 12 weeks
        for week in range(1, 13):
            # Gradually increase difficulty
            week_difficulty = start_difficulty + (week - 1) // 3
            
            # Generate weekly schedule
            weekly_schedule = self.generate_weekly_workout_schedule(theme, min(week_difficulty, 5))
            
            # Add progression notes
            for workout in weekly_schedule:
                workout['week'] = week
                workout['progression_notes'] = f'Week {week}: Focus on building intensity and volume'
            
            plan['weekly_schedules'].append(weekly_schedule)
        
        return plan
    
    def save_workout_to_db(self, workout: Dict) -> int:
        """Save generated workout to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Insert workout
        cursor.execute("""
            INSERT INTO workouts (name, description, workout_type, template_id, 
                                theme_focus, difficulty_level, estimated_duration)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            workout['name'],
            workout.get('description', ''),
            workout['type'],
            workout.get('template_id'),
            workout.get('theme_focus', 'general'),
            workout['difficulty_level'],
            workout.get('estimated_duration', 30)
        ))
        
        workout_id = cursor.lastrowid
        
        # Insert exercises
        for i, exercise_data in enumerate(workout['exercises']):
            cursor.execute("""
                INSERT INTO workout_exercises 
                (workout_id, exercise_id, order_position, sets, reps, weight, 
                 distance, time_cap, rest_interval, notes)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                workout_id,
                exercise_data['exercise']['id'],
                i + 1,
                exercise_data.get('sets', 1),
                exercise_data.get('reps', ''),
                exercise_data.get('weight', ''),
                exercise_data.get('distance', ''),
                workout.get('time_cap'),
                exercise_data.get('rest_interval', ''),
                exercise_data.get('notes', '')
            ))
        
        conn.commit()
        conn.close()
        return workout_id
    
    def export_for_beyond_whiteboard(self, workout_id: int) -> Dict:
        """Export workout in Beyond the Whiteboard format"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get workout details
        cursor.execute("""
            SELECT w.*, t.name as template_name, t.priority_type
            FROM workouts w
            LEFT JOIN workout_templates t ON w.template_id = t.id
            WHERE w.id = ?
        """, (workout_id,))
        
        workout_data = cursor.fetchone()
        if not workout_data:
            conn.close()
            return {}
        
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
        
        # Format for BTB export
        btb_format = {
            'title': workout_data[1],  # name
            'description': workout_data[2],
            'type': workout_data[3],
            'notes': f"Priority: {workout_data[10]}",  # priority_type
            'exercises': []
        }
        
        for ex in exercises:
            exercise_str = ex[16]  # exercise_name
            
            if ex[5]:  # reps
                exercise_str += f" {ex[5]}"
            if ex[6]:  # weight  
                exercise_str += f" @ {ex[6]}"
            if ex[7]:  # distance
                exercise_str += f" {ex[7]}"
            
            btb_format['exercises'].append({
                'movement': exercise_str,
                'notes': ex[11]  # notes
            })
        
        # Add rounds or time cap if applicable
        if workout_data[3] == 'couplet':
            btb_format['format'] = f"5 rounds for time"
        elif workout_data[3] == 'triplet':
            btb_format['format'] = "20 min AMRAP"
        
        return btb_format

if __name__ == "__main__":
    # Test the workout generator
    generator = WorkoutGenerator()
    
    # Generate sample workouts
    print("=== Single Element Workouts ===")
    m_workout = generator.generate_single_element_workout('M')
    print(f"Metabolic: {m_workout['name']}")
    
    g_workout = generator.generate_single_element_workout('G')
    print(f"Gymnastics: {g_workout['name']}")
    
    w_workout = generator.generate_single_element_workout('W')
    print(f"Weightlifting: {w_workout['name']}")
    
    print("\n=== Couplet Workout ===")
    couplet = generator.generate_couplet_workout('MG')
    print(f"Couplet: {couplet['name']}")
    
    print("\n=== Triplet Workout ===")
    triplet = generator.generate_triplet_workout()
    print(f"Triplet: {triplet['name']}")
    
    print("\n=== Weekly Schedule ===")
    weekly = generator.generate_weekly_workout_schedule()
    for day_workout in weekly:
        print(f"{day_workout['day']}: {day_workout['name']}")
    
    print("\n=== 12-Week Plan Generated ===")
    plan = generator.generate_12_week_plan('Competition Prep')
    print(f"Plan: {plan['name']}")
    print(f"Total weeks: {plan['duration_weeks']}")