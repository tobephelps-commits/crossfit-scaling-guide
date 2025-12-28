-- CrossFit Workout Planner Database Schema
-- Based on Greg Glassman's theoretical template for CrossFit programming

-- Exercise Categories (Modalities)
CREATE TABLE exercise_categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    description TEXT,
    abbreviation CHAR(1) -- M, G, W for Metabolic, Gymnastics, Weightlifting
);

-- Exercises Database
CREATE TABLE exercises (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category_id INTEGER,
    description TEXT,
    equipment_needed TEXT,
    difficulty_level INTEGER, -- 1-5 scale
    is_scalable BOOLEAN DEFAULT TRUE,
    scaling_options TEXT,
    common_rep_schemes TEXT,
    common_weights TEXT,
    video_url TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (category_id) REFERENCES exercise_categories(id)
);

-- Workout Templates (based on CrossFit template)
CREATE TABLE workout_templates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    template_type TEXT, -- 'single_element', 'couplet', 'triplet'
    priority_type TEXT, -- 'element_priority', 'task_priority', 'time_priority'
    description TEXT,
    rest_recommendations TEXT,
    intensity_focus TEXT
);

-- Generated Workouts
CREATE TABLE workouts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT,
    workout_type TEXT, -- 'strength', 'wod', 'combined'
    template_id INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_custom BOOLEAN DEFAULT FALSE,
    theme_focus TEXT, -- 'olympic_lifting', 'cardio', 'bodyweight', etc.
    difficulty_level INTEGER,
    estimated_duration INTEGER, -- in minutes
    FOREIGN KEY (template_id) REFERENCES workout_templates(id)
);

-- Workout Exercises (many-to-many relationship)
CREATE TABLE workout_exercises (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    workout_id INTEGER,
    exercise_id INTEGER,
    order_position INTEGER,
    sets INTEGER,
    reps TEXT, -- can be "5-3-3-2-2-2-1-1-1" or "15" or "AMRAP 20min"
    weight TEXT, -- can be "75% BW", "225", "bodyweight"
    distance TEXT, -- for running, rowing, etc.
    time_cap INTEGER, -- in minutes
    rest_interval TEXT, -- "90s", "2min", etc.
    notes TEXT,
    FOREIGN KEY (workout_id) REFERENCES workouts(id),
    FOREIGN KEY (exercise_id) REFERENCES exercises(id)
);

-- Training Plans (12-week programs)
CREATE TABLE training_plans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT,
    theme TEXT NOT NULL,
    duration_weeks INTEGER DEFAULT 12,
    start_date DATE,
    end_date DATE,
    difficulty_level INTEGER,
    target_audience TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Daily Workouts in Training Plans
CREATE TABLE plan_daily_workouts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    plan_id INTEGER,
    day_number INTEGER, -- 1-84 for 12 weeks
    day_of_week INTEGER, -- 1-7 (Monday=1, Sunday=7)
    is_rest_day BOOLEAN DEFAULT FALSE,
    strength_workout_id INTEGER,
    wod_workout_id INTEGER,
    notes TEXT,
    FOREIGN KEY (plan_id) REFERENCES training_plans(id),
    FOREIGN KEY (strength_workout_id) REFERENCES workouts(id),
    FOREIGN KEY (wod_workout_id) REFERENCES workouts(id)
);

-- User Custom Workouts
CREATE TABLE user_workouts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    name TEXT NOT NULL,
    description TEXT,
    workout_data JSON, -- store complete workout structure
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_public BOOLEAN DEFAULT FALSE
);

-- Workout Themes
CREATE TABLE workout_themes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    description TEXT,
    focus_areas TEXT, -- comma-separated list
    exercise_category_weights TEXT -- JSON: {"M": 0.3, "G": 0.3, "W": 0.4}
);

-- Beyond the Whiteboard Export Templates
CREATE TABLE btb_exports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    workout_id INTEGER,
    export_format TEXT,
    export_data JSON,
    exported_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (workout_id) REFERENCES workouts(id)
);

-- Insert initial data
INSERT INTO exercise_categories (name, description, abbreviation) VALUES
('Metabolic Conditioning', 'Monostructural cardio activities', 'M'),
('Gymnastics', 'Bodyweight exercises and calisthenics', 'G'),
('Weightlifting', 'Olympic lifts and powerlifting', 'W');

-- Insert workout templates based on CrossFit article
INSERT INTO workout_templates (name, template_type, priority_type, description, rest_recommendations) VALUES
('Single Element - Metabolic', 'single_element', 'element_priority', 'Long, slow distance effort', 'Recovery not limiting'),
('Single Element - Gymnastics', 'single_element', 'element_priority', 'High skill practice', 'Long and deliberate rest'),
('Single Element - Weightlifting', 'single_element', 'element_priority', 'Heavy single lift', 'Long and deliberate rest'),
('Couplet - Task Priority', 'couplet', 'task_priority', 'Two elements for time, 3-5 rounds', 'Work/rest interval management critical'),
('Triplet - Time Priority', 'triplet', 'time_priority', 'Three elements for 20 minutes, AMRAP', 'Work/rest interval marginal factor');

-- Insert workout themes
INSERT INTO workout_themes (name, description, focus_areas, exercise_category_weights) VALUES
('Olympic Lifting', 'Focus on Olympic lifts and accessory work', 'snatch, clean and jerk, squats, pulls', '{"M": 0.2, "G": 0.3, "W": 0.5}'),
('Cardio Endurance', 'Emphasis on metabolic conditioning', 'running, rowing, biking, endurance', '{"M": 0.6, "G": 0.2, "W": 0.2}'),
('Bodyweight Skills', 'Focus on gymnastics and bodyweight movements', 'pull-ups, push-ups, handstands, muscle-ups', '{"M": 0.2, "G": 0.7, "W": 0.1}'),
('Competition Prep', 'Balanced program for competition readiness', 'all modalities, high intensity', '{"M": 0.33, "G": 0.33, "W": 0.34}'),
('General Fitness', 'Well-rounded program for overall fitness', 'balanced across all modalities', '{"M": 0.33, "G": 0.33, "W": 0.34}'),
('Strength Focus', 'Emphasis on building maximal strength', 'heavy lifts, low reps, long rest', '{"M": 0.15, "G": 0.25, "W": 0.6}');