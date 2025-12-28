-- Comprehensive Exercise Database for CrossFit Workout Planner
-- Includes exercises from all three modalities as described in CrossFit article

-- Metabolic Conditioning Exercises (M)
INSERT INTO exercises (name, category_id, description, equipment_needed, difficulty_level, common_rep_schemes) VALUES
('Run', 1, 'Running various distances for cardiovascular conditioning', 'None or treadmill', 1, '400m, 800m, 1 mile, 5k, 10k'),
('Row', 1, 'Concept2 rower for full-body cardio', 'Rowing machine', 1, '500m, 1000m, 2000m, 5k'),
('Bike', 1, 'Stationary bike or Assault bike for cardio', 'Bike/Assault bike', 1, '1 mile, 5 miles, 20 min, 30 min'),
('Jump Rope', 1, 'Jump rope for coordination and cardio', 'Jump rope', 2, 'Double unders, single unders, AMRAP'),
('Swim', 1, 'Swimming for full-body conditioning', 'Pool access', 3, '100m, 200m, 500m, 1 mile'),
('Ski Erg', 1, 'Ski ergometer for upper body cardio', 'Ski erg', 2, '500m, 1000m, 2000m'),
('Burpee', 1, 'Full-body exercise combining push-up and jump', 'None', 3, '10-20 reps, AMRAP, for time'),
('Box Jump', 1, 'Explosive jumping onto box', 'Box', 3, '20-30 inches, 10-20 reps, for time');

-- Gymnastics Exercises (G) - Bodyweight
INSERT INTO exercises (name, category_id, description, equipment_needed, difficulty_level, common_rep_schemes, scaling_options) VALUES
('Air Squat', 2, 'Basic squat movement without weight', 'None', 1, '10-50 reps, AMRAP, for time', 'Wall ball, goblet squat'),
('Pull-up', 2, 'Overhand pull-ups for upper body strength', 'Pull-up bar', 3, '5-20 reps, AMRAP, for time', 'Jumping pull-ups, ring rows, banded pull-ups'),
('Push-up', 2, 'Classic push-up for upper body', 'None', 1, '5-50 reps, AMRAP, for time', 'Knee push-ups, incline push-ups'),
('Dip', 2, 'Dips on parallel bars or rings', 'Parallel bars or rings', 3, '5-20 reps, AMRAP, for time', 'Bench dips, assisted dips, ring dips'),
('Handstand Push-up', 2, 'Vertical push-ups in handstand', 'Wall or parallettes', 5, '3-15 reps, AMRAP, for time', 'Pike push-ups, box HSPU, wall walks'),
('Rope Climb', 2, 'Climbing rope using legs and arms', 'Climbing rope', 4, '1-5 climbs, for time', 'Lying rope pulls, legless climb'),
('Muscle-up', 2, 'Combination of pull-up and dip on rings', 'Gymnastic rings', 5, '1-10 reps, AMRAP, for time', 'Jumping muscle-up, assisted muscle-up'),
('Press to Handstand', 2, 'Pressing from standing to handstand', 'Floor or parallettes', 5, '1-5 reps, practice', 'Pike press, headstand press'),
('Back Extension', 2, 'Hyperextensions for lower back', 'GHD machine or floor', 2, '10-30 reps, AMRAP', 'Supermans, good mornings'),
('Sit-up', 2, 'Abdominal strengthening exercise', 'Mat or abmat', 1, '10-50 reps, AMRAP, for time', 'Crunches, hollow rocks'),
('Lunge', 2, 'Single-leg strengthening movement', 'None', 2, '10-30 per leg, for time', 'Reverse lunges, walking lunges'),
('Handstand', 2, 'Balancing inverted on hands', 'Wall or floor', 4, '30s-5min hold, practice', 'Wall handstands, headstand'),
('L-sit', 2, 'Holding legs straight while supported', 'Parallettes or floor', 4, '10s-60s hold, practice', 'Tuck sit, V-sit'),
('Pistol Squat', 2, 'Single-leg squat to full depth', 'None', 5, '1-10 per leg, for time', 'Assisted pistol, box pistol'),
('Toes to Bar', 2, 'Hanging leg raise touching bar with toes', 'Pull-up bar', 4, '5-20 reps, AMRAP, for time', 'Knees to chest, hanging knee raises'),
('Ring Row', 2, 'Bodyweight row using gymnastic rings', 'Gymnastic rings', 2, '5-20 reps, AMRAP, for time', 'Incline rows, TRX rows'),
('Wall Ball Shot', 2, 'Squat and throw medicine ball to target', 'Medicine ball, wall target', 2, '10-30 reps, for time', 'Lighter ball, lower target'),
('Kettlebell Swing', 2, 'Hip hinge movement with kettlebell', 'Kettlebell', 2, '10-50 reps, AMRAP, for time', 'Lighter KB, single arm swing'),
('Burpee Box Jump', 2, 'Burpee followed by box jump', 'Box', 4, '5-15 reps, for time', 'Burpee step-up, lower box'),
('Double Under', 2, 'Jump rope passing under twice per jump', 'Jump rope', 3, '10-100 reps, for time', 'Single unders, triple attempts'),
('Walking Lunge', 2, 'Lunging forward continuously', 'None', 2, '20-100 steps, for time', 'Stationary lunges, weighted lunges');

-- Weightlifting Exercises (W)
INSERT INTO exercises (name, category_id, description, equipment_needed, difficulty_level, common_rep_schemes, common_weights) VALUES
('Deadlift', 3, 'Lift barbell from floor to hips', 'Barbell, plates', 3, '1-5-5-3-1-1, 5x5, 3x3', '135-600+ lbs'),
('Clean', 3, 'Olympic clean from floor to shoulders', 'Barbell, plates', 4, '1-3-3-2-1-1, 5x3, 3x2', '95-400+ lbs'),
('Press', 3, 'Overhead press from shoulders', 'Barbell, plates', 3, '5x5, 3x3, 5-3-1', '45-300+ lbs'),
('Snatch', 3, 'Olympic snatch from floor to overhead', 'Barbell, plates', 5, '1-2-2-1-1, 5x2, 3x1', '65-350+ lbs'),
('Clean and Jerk', 3, 'Full Olympic lift combination', 'Barbell, plates', 5, '1-2-1-1, 5x1, 3x1', '95-400+ lbs'),
('Back Squat', 3, 'Barbell squat on upper back', 'Barbell, plates, rack', 3, '5x5, 3x3, 5-3-1', '45-600+ lbs'),
('Front Squat', 3, 'Barbell squat on front of shoulders', 'Barbell, plates, rack', 4, '5x5, 3x3, 5-3-1', '65-400+ lbs'),
('Overhead Squat', 3, 'Squat with barbell overhead', 'Barbell, plates', 5, '5x3, 3x2, 1-1-1', '45-300+ lbs'),
('Bench Press', 3, 'Press barbell while lying on bench', 'Barbell, plates, bench', 2, '5x5, 3x3, 5-3-1', '45-500+ lbs'),
('Thruster', 3, 'Front squat to overhead press combo', 'Barbell, plates', 3, '10-21 reps, for time', '65-185+ lbs'),
('Push Press', 3, 'Dip and drive overhead press', 'Barbell, plates', 3, '5x5, 3x3, 5-3-1', '65-300+ lbs'),
('Push Jerk', 3, 'Dip, drive, and dip under bar', 'Barbell, plates', 4, '5x3, 3x2, 1-1-1', '95-350+ lbs'),
('Sumo Deadlift High Pull', 3, 'Sumo deadlift to chest height', 'Barbell, plates', 3, '10-21 reps, for time', '65-225+ lbs'),
('Power Clean', 3, 'Clean without full squat', 'Barbell, plates', 4, '5x3, 3x2, 5-3-1', '95-300+ lbs'),
('Power Snatch', 3, 'Snatch without full squat', 'Barbell, plates', 5, '5x3, 3x2, 5-3-1', '65-250+ lbs'),
('Split Jerk', 3, 'Jerk with split stance', 'Barbell, plates', 4, '5x3, 3x2, 1-1-1', '95-350+ lbs'),
('RDL', 3, 'Romanian deadlift for hamstrings', 'Barbell, plates', 2, '5x8, 3x10, 4x6', '95-300+ lbs'),
('Good Morning', 3, 'Hip hinge with bar on back', 'Barbell, plates', 3, '5x8, 3x10, 4x6', '45-225+ lbs'),
('Kettlebell Snatch', 3, 'One-arm kettlebell snatch', 'Kettlebell', 4, '10-20 per arm, for time', '16-32kg'),
('Kettlebell Clean', 3, 'One-arm kettlebell clean', 'Kettlebell', 3, '5x5 per arm, 3x3 per arm', '16-48kg'),
('Medicine Ball Clean', 3, 'Medicine ball squat clean', 'Medicine ball', 2, '10-20 reps, for time', '10-30 lbs');

-- Additional specialized exercises
INSERT INTO exercises (name, category_id, description, equipment_needed, difficulty_level, common_rep_schemes, scaling_options) VALUES
('Wall Walk', 2, 'Walking feet up wall to handstand', 'Wall', 3, '3-10 reps, for time', 'Inchworm, bear crawl'),
('Bear Crawl', 2, 'Crawling on hands and feet', 'None', 2, '50-100ft, for time', 'Shorter distance'),
('Farmer Walk', 3, 'Walking while carrying heavy weights', 'Dumbbells, kettlebells', 2, '50-200ft, for time', 'Lighter weights'),
('Turkish Get-up', 3, 'Complex movement from lying to standing', 'Kettlebell', 5, '1-5 per side, practice', 'No weight, lighter KB'),
('Hollow Rock', 2, 'Core stability exercise', 'None', 2, '10-30 reps, AMRAP', 'Tuck rock, dead bug'),
('Arch Up', 2, 'Back extension and glute activation', 'None', 2, '10-30 reps, AMRAP', 'Superman, prone back extension'),
('Wall Climb', 2, 'Climbing up wall in handstand position', 'Wall', 4, '1-5 reps, practice', 'Wall walks, box climbs'),
('Box Step-up', 2, 'Step onto box with one leg', 'Box', 2, '10-20 per leg, for time', 'Lower box, bodyweight'),
('Ring Dip', 2, 'Dips on gymnastic rings', 'Gymnastic rings', 4, '5-15 reps, AMRAP, for time', 'Bench dips, assisted ring dips'),
('Chest to Bar Pull-up', 2, 'Pull-ups touching chest to bar', 'Pull-up bar', 4, '5-15 reps, AMRAP, for time', 'Regular pull-ups, jumping pull-ups'),
('Bar Muscle-up', 2, 'Muscle-up on pull-up bar', 'Pull-up bar', 5, '1-10 reps, AMRAP, for time', 'Ring muscle-up, assisted'),
('Rowing Calories', 1, 'Rowing measured in calories', 'Rowing machine', 1, '10-50 calories, for time', 'Rowing for meters'),
('Assault Bike Calories', 1, 'Assault bike measured in calories', 'Assault bike', 1, '10-50 calories, for time', 'Regular bike, lower resistance'),
('Ski Erg Calories', 1, 'Ski erg measured in calories', 'Ski erg', 1, '10-30 calories, for time', 'Ski erg for meters'),
('Double Kettlebell Swing', 3, 'Swinging two kettlebells simultaneously', 'Two kettlebells', 3, '10-30 reps, AMRAP', 'Single KB, lighter weight'),
('Kettlebell Goblet Squat', 3, 'Squat holding one kettlebell', 'Kettlebell', 2, '10-20 reps, AMRAP', 'Bodyweight squat, lighter KB'),
('Dumbbell Snatch', 3, 'One-arm dumbbell snatch', 'Dumbbell', 4, '5-15 per arm, for time', 'Lighter dumbbell'),
('Dumbbell Thruster', 3, 'Dumbbell squat to press', 'Two dumbbells', 3, '10-20 reps, for time', 'Lighter dumbbells, one DB'),
('Barbell Row', 3, 'Bent over row with barbell', 'Barbell, plates', 2, '5x5, 3x8, 4x6', 'Lighter weight, dumbbell row'),
('Weighted Pull-up', 3, 'Pull-ups with additional weight', 'Pull-up bar, weight belt', 4, '5x3, 3x5, 1-1-1', 'Bodyweight pull-ups'),
('Weighted Push-up', 3, 'Push-ups with additional weight', 'Weight plate, vest', 3, '5x5, 3x8, for time', 'Bodyweight push-ups');

-- Set current category IDs for the exercises above
-- Note: These IDs assume the categories were inserted in order in the previous schema
-- Metabolic Conditioning (ID: 1), Gymnastics (ID: 2), Weightlifting (ID: 3)