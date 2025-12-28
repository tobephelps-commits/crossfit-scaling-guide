"""
AI Integration for CrossFit Workout Planner
Integrates with AI services to enhance workout generation and optimization
"""

import openai
import json
import requests
from typing import Dict, List, Optional
import sqlite3
from workout_generator import WorkoutGenerator

class AIWorkoutOptimizer:
    """AI-powered workout optimization and generation"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        if self.api_key:
            openai.api_key = self.api_key
        self.generator = WorkoutGenerator()
    
    def analyze_workout_quality(self, workout: Dict) -> Dict:
        """Analyze workout quality using AI"""
        if not self.api_key:
            return self._fallback_analysis(workout)
        
        prompt = f"""
        Analyze this CrossFit workout for quality, balance, and effectiveness:
        
        Workout Name: {workout.get('name', '')}
        Type: {workout.get('type', '')}
        Difficulty: {workout.get('difficulty_level', 3)}/5
        
        Exercises:
        """
        
        for i, exercise_data in enumerate(workout.get('exercises', []), 1):
            exercise = exercise_data.get('exercise', {})
            prompt += f"\n{i}. {exercise.get('name', '')}"
            if exercise_data.get('reps'):
                prompt += f" - {exercise_data['reps']} reps"
            if exercise_data.get('weight'):
                prompt += f" - {exercise_data['weight']}"
        
        prompt += """
        
        Please analyze:
        1. Workout balance across modalities (metabolic, gymnastics, weightlifting)
        2. Exercise selection appropriateness for difficulty level
        3. Movement flow and sequencing
        4. Intensity appropriateness
        5. Potential improvements or modifications
        
        Provide a score from 1-10 and specific recommendations.
        """
        
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an expert CrossFit coach and programmer."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.7
            )
            
            return self._parse_ai_analysis(response.choices[0].message.content)
            
        except Exception as e:
            print(f"AI analysis failed: {e}")
            return self._fallback_analysis(workout)
    
    def optimize_workout(self, workout: Dict, goals: List[str]) -> Dict:
        """Optimize workout based on specific goals using AI"""
        if not self.api_key:
            return workout
        
        prompt = f"""
        Optimize this CrossFit workout for the following goals: {', '.join(goals)}
        
        Current Workout:
        Name: {workout.get('name', '')}
        Type: {workout.get('type', '')}
        
        Exercises:
        """
        
        for i, exercise_data in enumerate(workout.get('exercises', []), 1):
            exercise = exercise_data.get('exercise', {})
            prompt += f"\n{i}. {exercise.get('name', '')}"
            if exercise_data.get('reps'):
                prompt += f" ({exercise_data['reps']})"
        
        prompt += """
        
        Please suggest improvements:
        1. Alternative exercises that better align with goals
        2. Adjustments to reps, weights, or structure
        3. Additional scaling options
        4. Warm-up or cool-down recommendations
        
        Provide specific, actionable suggestions.
        """
        
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an expert CrossFit coach specializing in program optimization."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=600,
                temperature=0.7
            )
            
            return self._apply_optimization(workout, response.choices[0].message.content)
            
        except Exception as e:
            print(f"AI optimization failed: {e}")
            return workout
    
    def generate_progression_plan(self, theme: str, duration_weeks: int = 12, 
                                athlete_profile: Dict = None) -> Dict:
        """Generate progression plan using AI"""
        if not self.api_key:
            return self.generator.generate_12_week_plan(theme, 3)
        
        prompt = f"""
        Create a {duration_weeks}-week CrossFit progression plan with the following specifications:
        
        Theme: {theme}
        Athlete Profile: {athlete_profile or 'Intermediate level, general fitness goals'}
        
        Please provide:
        1. Weekly progression structure
        2. Key focuses for each phase (every 3-4 weeks)
        3. Deload weeks if applicable
        4. Testing/reassessment points
        5. Specific exercise progressions
        6. Volume and intensity progression guidelines
        
        Follow CrossFit programming principles with M-G-W modalities.
        """
        
        try:
            response = openai.ChatCompletion.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an elite CrossFit programmer and coach."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1000,
                temperature=0.7
            )
            
            return self._parse_progression_plan(response.choices[0].message.content, theme)
            
        except Exception as e:
            print(f"AI progression planning failed: {e}")
            return self.generator.generate_12_week_plan(theme, 3)
    
    def suggest_exercise_variations(self, exercise_name: str, 
                                 equipment_available: List[str] = None) -> List[Dict]:
        """Suggest exercise variations based on available equipment"""
        if not self.api_key:
            return []
        
        prompt = f"""
        Suggest variations and alternatives for the CrossFit exercise: {exercise_name}
        
        Available equipment: {equipment_available or 'Full gym equipment available'}
        
        Please provide:
        1. Easier variations (scaled down)
        2. Harder variations (scaled up)
        3. Equipment alternatives
        4. Movement pattern substitutions
        
        For each variation, include:
        - Name
        - Difficulty level (1-5)
        - Equipment needed
        - Coaching cues
        """
        
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a CrossFit coach expert in exercise scaling and modifications."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.7
            )
            
            return self._parse_exercise_variations(response.choices[0].message.content)
            
        except Exception as e:
            print(f"AI variation suggestions failed: {e}")
            return []
    
    def _parse_ai_analysis(self, analysis_text: str) -> Dict:
        """Parse AI analysis response"""
        lines = analysis_text.split('\n')
        
        analysis = {
            'score': 7,  # Default score
            'strengths': [],
            'improvements': [],
            'recommendations': [],
            'full_analysis': analysis_text
        }
        
        # Simple parsing - in production, would use more sophisticated NLP
        for line in lines:
            if 'score' in line.lower():
                try:
                    score = int(''.join(filter(str.isdigit, line)))
                    analysis['score'] = min(10, max(1, score))
                except:
                    pass
            elif 'strength' in line.lower() or 'good' in line.lower():
                analysis['strengths'].append(line.strip())
            elif 'improve' in line.lower() or 'suggest' in line.lower():
                analysis['improvements'].append(line.strip())
        
        return analysis
    
    def _apply_optimization(self, workout: Dict, optimization_text: str) -> Dict:
        """Apply AI optimization suggestions to workout"""
        optimized_workout = workout.copy()
        optimized_workout['ai_optimizations'] = optimization_text
        optimized_workout['optimized'] = True
        
        return optimized_workout
    
    def _parse_progression_plan(self, plan_text: str, theme: str) -> Dict:
        """Parse AI-generated progression plan"""
        plan = {
            'name': f'AI-Optimized {theme} Plan',
            'theme': theme,
            'duration_weeks': 12,
            'ai_generated': True,
            'plan_text': plan_text
        }
        
        return plan
    
    def _parse_exercise_variations(self, variations_text: str) -> List[Dict]:
        """Parse exercise variations from AI response"""
        variations = []
        
        # Simple parsing - would be more sophisticated in production
        lines = variations_text.split('\n')
        current_variation = {}
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            if line.startswith(('1.', '2.', '3.', '4.')):
                if current_variation:
                    variations.append(current_variation)
                current_variation = {'description': line}
            elif ':' in line:
                key, value = line.split(':', 1)
                current_variation[key.strip().lower()] = value.strip()
        
        if current_variation:
            variations.append(current_variation)
        
        return variations
    
    def _fallback_analysis(self, workout: Dict) -> Dict:
        """Fallback analysis when AI is not available"""
        exercise_count = len(workout.get('exercises', []))
        difficulty = workout.get('difficulty_level', 3)
        
        # Simple scoring based on basic CrossFit principles
        score = min(10, max(5, 10 - abs(difficulty - 3)))
        
        if exercise_count >= 3:
            score += 1
        elif exercise_count == 1:
            score -= 1
        
        return {
            'score': min(10, score),
            'strengths': ['Follows CrossFit programming principles'],
            'improvements': ['Consider exercise variety'],
            'recommendations': ['Ensure proper scaling options'],
            'full_analysis': 'Basic analysis performed without AI assistance.'
        }

class WorkoutDatabaseEnhancer:
    """Enhance workout database with AI-generated content"""
    
    def __init__(self, db_path: str = "crossfit_workouts.db"):
        self.db_path = db_path
        self.ai_optimizer = AIWorkoutOptimizer()
    
    def add_ai_generated_workouts(self, count: int = 50):
        """Add AI-generated workouts to database"""
        themes = ['General Fitness', 'Olympic Lifting', 'Cardio Endurance', 
                 'Bodyweight Skills', 'Competition Prep', 'Strength Focus']
        
        for i in range(count):
            theme = random.choice(themes)
            difficulty = random.randint(2, 4)
            
            # Generate base workout
            workout_type = random.choice(['single', 'couplet', 'triplet'])
            
            if workout_type == 'single':
                modality = random.choice(['M', 'G', 'W'])
                workout = self.ai_optimizer.generator.generate_single_element_workout(
                    modality, difficulty
                )
            elif workout_type == 'couplet':
                modalities = random.choice(['MG', 'GW', 'MW'])
                workout = self.ai_optimizer.generator.generate_couplet_workout(
                    modalities, difficulty
                )
            else:
                workout = self.ai_optimizer.generator.generate_triplet_workout(difficulty)
            
            # Enhance with AI
            goals = [theme.lower().replace(' ', '_')]
            enhanced_workout = self.ai_optimizer.optimize_workout(workout, goals)
            
            # Save to database
            workout_id = self.ai_optimizer.generator.save_workout_to_db(enhanced_workout)
            print(f"Added AI-enhanced workout {i+1}/{count} (ID: {workout_id})")
    
    def generate_themes_workout_library(self):
        """Generate comprehensive workout library for all themes"""
        themes = {
            'Olympic Lifting': ['snatch', 'clean and jerk', 'squat strength', 'explosive power'],
            'Cardio Endurance': ['stamina', 'endurance', 'cardiovascular capacity', 'recovery'],
            'Bodyweight Skills': ['gymnastics', 'body control', 'skill development', 'flexibility'],
            'Competition Prep': ['all-around fitness', 'unknown and unknowable', 'mental toughness'],
            'Strength Focus': ['maximal strength', 'power development', 'structural integrity']
        }
        
        for theme, goals in themes.items():
            print(f"Generating workouts for {theme} theme...")
            
            for difficulty in [2, 3, 4, 5]:  # Different difficulty levels
                for _ in range(10):  # 10 workouts per difficulty level
                    # Generate workout
                    workout_type = random.choice(['single', 'couplet', 'triplet'])
                    
                    if workout_type == 'single':
                        modality = random.choice(['M', 'G', 'W'])
                        workout = self.ai_optimizer.generator.generate_single_element_workout(
                            modality, difficulty
                        )
                    elif workout_type == 'couplet':
                        modalities = random.choice(['MG', 'GW', 'MW'])
                        workout = self.ai_optimizer.generator.generate_couplet_workout(
                            modalities, difficulty
                        )
                    else:
                        workout = self.ai_optimizer.generator.generate_triplet_workout(difficulty)
                    
                    # Optimize for theme
                    enhanced_workout = self.ai_optimizer.optimize_workout(workout, goals)
                    enhanced_workout['theme_focus'] = theme
                    
                    # Save to database
                    workout_id = self.ai_optimizer.generator.save_workout_to_db(enhanced_workout)
    
    def import_crossfit_dot_com_workouts(self):
        """Scrape and import workouts from CrossFit.com archive"""
        # This would involve web scraping CrossFit.com
        # For now, create sample historic workouts
        historic_workouts = [
            {
                'name': 'Fran',
                'type': 'couplet',
                'exercises': [
                    {'name': 'Thruster', 'reps': '21-15-9', 'weight': '95#'},
                    {'name': 'Pull-up', 'reps': '21-15-9'}
                ]
            },
            {
                'name': 'Grace', 
                'type': 'single_element',
                'exercises': [
                    {'name': 'Clean and Jerk', 'reps': '30', 'weight': '135#'}
                ]
            },
            {
                'name': 'Murph',
                'type': 'triplet',
                'exercises': [
                    {'name': 'Run', 'distance': '1 mile'},
                    {'name': 'Pull-up', 'reps': '100'},
                    {'name': 'Push-up', 'reps': '200'},
                    {'name': 'Air Squat', 'reps': '300'},
                    {'name': 'Run', 'distance': '1 mile'}
                ]
            }
        ]
        
        for workout_data in historic_workouts:
            print(f"Adding historic workout: {workout_data['name']}")
            # Save to database with appropriate metadata
            pass

if __name__ == "__main__":
    # Test AI integration
    optimizer = AIWorkoutOptimizer()
    
    # Generate a sample workout
    generator = WorkoutGenerator()
    sample_workout = generator.generate_single_element_workout('M', 3)
    
    print("=== Sample Workout ===")
    print(json.dumps(sample_workout, indent=2))
    
    # Analyze with AI
    analysis = optimizer.analyze_workout_quality(sample_workout)
    print("\n=== AI Analysis ===")
    print(json.dumps(analysis, indent=2))
    
    # Optimize workout
    optimized = optimizer.optimize_workout(sample_workout, ['cardio', 'endurance'])
    print("\n=== Optimized Workout ===")
    print(json.dumps(optimized, indent=2))