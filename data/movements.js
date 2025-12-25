// Comprehensive CrossFit Movement Database with Scalings and Adaptations

export const limitationTypes = [
  { id: 'mobility', name: 'Mobility Issues', icon: 'body' },
  { id: 'injury', name: 'Injury/Recovery', icon: 'medical' },
  { id: 'strength', name: 'Strength Limitations', icon: 'fitness' },
  { id: 'equipment', name: 'Limited Equipment', icon: 'construct' },
  { id: 'pregnancy', name: 'Pregnancy', icon: 'heart' },
  { id: 'beginner', name: 'Beginner', icon: 'school' },
  { id: 'senior', name: 'Senior Athlete', icon: 'accessibility' },
];

export const movementCategories = [
  { id: 'gymnastics', name: 'Gymnastics', icon: 'body' },
  { id: 'weightlifting', name: 'Weightlifting', icon: 'barbell' },
  { id: 'cardio', name: 'Cardio', icon: 'heart' },
  { id: 'mixed', name: 'Mixed Modal', icon: 'fitness' },
];

export const movements = [
  // GYMNASTICS MOVEMENTS
  {
    id: 1,
    name: 'Pull-Up',
    category: 'gymnastics',
    description: 'Hanging from a bar, pull your chin over the bar',
    equipment: ['Pull-up bar'],
    musclesWorked: ['Lats', 'Biceps', 'Core'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Jumping Pull-Up',
            description: 'Use leg drive to assist in pulling yourself up',
            equipment: ['Pull-up bar'],
            difficulty: 'beginner',
          },
          {
            name: 'Banded Pull-Up',
            description: 'Use resistance band for assistance',
            equipment: ['Pull-up bar', 'Resistance band'],
            difficulty: 'beginner',
          },
          {
            name: 'Ring Row',
            description: 'Horizontal pulling movement using rings or TRX',
            equipment: ['Rings or TRX'],
            difficulty: 'beginner',
          },
          {
            name: 'Negative Pull-Up',
            description: 'Jump to top position and slowly lower down',
            equipment: ['Pull-up bar'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Ring Row (Shoulder Injury)',
            description: 'Adjust angle to reduce shoulder strain',
            equipment: ['Rings'],
            difficulty: 'beginner',
          },
          {
            name: 'Lat Pulldown',
            description: 'Machine-based alternative with controlled movement',
            equipment: ['Lat pulldown machine'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Door Frame Row',
            description: 'Use door frame or sturdy table edge',
            equipment: ['Door frame or table'],
            difficulty: 'beginner',
          },
          {
            name: 'Towel Row',
            description: 'Loop towel over door and perform rows',
            equipment: ['Towel', 'Door'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'pregnancy',
        options: [
          {
            name: 'Elevated Ring Row',
            description: 'Higher angle to avoid core strain',
            equipment: ['Rings'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'senior',
        options: [
          {
            name: 'Seated Row',
            description: 'Seated pulling movement with band or machine',
            equipment: ['Resistance band or machine'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
  {
    id: 2,
    name: 'Push-Up',
    category: 'gymnastics',
    description: 'Chest to ground, full arm extension at top',
    equipment: ['None'],
    musclesWorked: ['Chest', 'Triceps', 'Shoulders', 'Core'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Knee Push-Up',
            description: 'Perform push-up from knees instead of toes',
            equipment: ['None'],
            difficulty: 'beginner',
          },
          {
            name: 'Incline Push-Up',
            description: 'Hands elevated on box or bench',
            equipment: ['Box or bench'],
            difficulty: 'beginner',
          },
          {
            name: 'Wall Push-Up',
            description: 'Push-up against wall in standing position',
            equipment: ['Wall'],
            difficulty: 'beginner',
          },
          {
            name: 'Negative Push-Up',
            description: 'Slowly lower down, then reset to top',
            equipment: ['None'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Elevated Push-Up (Wrist)',
            description: 'Use parallettes or dumbbells to keep wrists neutral',
            equipment: ['Parallettes or dumbbells'],
            difficulty: 'intermediate',
          },
          {
            name: 'Incline Push-Up (Shoulder)',
            description: 'Reduce range of motion with elevation',
            equipment: ['Box'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'pregnancy',
        options: [
          {
            name: 'Elevated Push-Up',
            description: 'Hands on box to reduce core pressure',
            equipment: ['Box'],
            difficulty: 'beginner',
          },
          {
            name: 'Wall Push-Up',
            description: 'Standing push-up against wall',
            equipment: ['Wall'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'senior',
        options: [
          {
            name: 'Counter Push-Up',
            description: 'Use kitchen counter for support',
            equipment: ['Counter'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
  {
    id: 3,
    name: 'Air Squat',
    category: 'gymnastics',
    description: 'Squat to full depth, hips below knees',
    equipment: ['None'],
    musclesWorked: ['Quads', 'Glutes', 'Hamstrings', 'Core'],
    scalings: [
      {
        limitation: 'mobility',
        options: [
          {
            name: 'Box Squat',
            description: 'Squat to box for depth reference',
            equipment: ['Box'],
            difficulty: 'beginner',
          },
          {
            name: 'Partial Squat',
            description: 'Squat to comfortable depth',
            equipment: ['None'],
            difficulty: 'beginner',
          },
          {
            name: 'Goblet Squat',
            description: 'Hold weight at chest to improve depth',
            equipment: ['Dumbbell or kettlebell'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Sit to Stand',
            description: 'Stand up from chair repeatedly',
            equipment: ['Chair'],
            difficulty: 'beginner',
          },
          {
            name: 'Wall Squat',
            description: 'Back against wall for support',
            equipment: ['Wall'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'pregnancy',
        options: [
          {
            name: 'Box Squat',
            description: 'Squat to box for safety and depth control',
            equipment: ['Box'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'senior',
        options: [
          {
            name: 'Chair Squat',
            description: 'Use chair for assistance and safety',
            equipment: ['Chair'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
  {
    id: 4,
    name: 'Handstand Push-Up',
    category: 'gymnastics',
    description: 'Inverted push-up with head touching ground',
    equipment: ['Wall'],
    musclesWorked: ['Shoulders', 'Triceps', 'Core'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Pike Push-Up',
            description: 'Hips elevated, push-up at angle',
            equipment: ['None'],
            difficulty: 'intermediate',
          },
          {
            name: 'Box Pike Push-Up',
            description: 'Feet elevated on box for steeper angle',
            equipment: ['Box'],
            difficulty: 'intermediate',
          },
          {
            name: 'Dumbbell Press',
            description: 'Seated or standing shoulder press',
            equipment: ['Dumbbells'],
            difficulty: 'beginner',
          },
          {
            name: 'Wall Walk',
            description: 'Walk feet up wall to build strength',
            equipment: ['Wall'],
            difficulty: 'intermediate',
          },
          {
            name: 'Abmat HSPU',
            description: 'Use abmat to reduce range of motion',
            equipment: ['Wall', 'Abmat'],
            difficulty: 'advanced',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Seated Dumbbell Press',
            description: 'Controlled shoulder press seated',
            equipment: ['Dumbbells', 'Bench'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Pike Push-Up',
            description: 'No equipment needed',
            equipment: ['None'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'pregnancy',
        options: [
          {
            name: 'Dumbbell Press',
            description: 'Avoid inverted position',
            equipment: ['Dumbbells'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
  {
    id: 5,
    name: 'Toes-to-Bar',
    category: 'gymnastics',
    description: 'Hang from bar, touch toes to bar',
    equipment: ['Pull-up bar'],
    musclesWorked: ['Abs', 'Hip Flexors', 'Lats', 'Grip'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Knee Raises',
            description: 'Raise knees to chest while hanging',
            equipment: ['Pull-up bar'],
            difficulty: 'beginner',
          },
          {
            name: 'Lying Leg Raises',
            description: 'Lie on ground and raise legs',
            equipment: ['None'],
            difficulty: 'beginner',
          },
          {
            name: 'V-Ups',
            description: 'Lying on ground, touch hands to feet',
            equipment: ['None'],
            difficulty: 'intermediate',
          },
          {
            name: 'Knees-to-Elbow',
            description: 'Bring knees to elbows while hanging',
            equipment: ['Pull-up bar'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'mobility',
        options: [
          {
            name: 'Knee Raises',
            description: 'Focus on controlled knee raises',
            equipment: ['Pull-up bar'],
            difficulty: 'beginner',
          },
          {
            name: 'Sit-Ups',
            description: 'Ground-based core work',
            equipment: ['None'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Dead Bug',
            description: 'Lying core exercise with controlled movement',
            equipment: ['None'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'pregnancy',
        options: [
          {
            name: 'Standing Knee Raises',
            description: 'Standing position, raise knees alternating',
            equipment: ['None'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
  {
    id: 6,
    name: 'Muscle-Up',
    category: 'gymnastics',
    description: 'Pull-up transitioning to dip on rings or bar',
    equipment: ['Rings or pull-up bar'],
    musclesWorked: ['Lats', 'Chest', 'Triceps', 'Core'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Jumping Muscle-Up',
            description: 'Use leg drive to assist transition',
            equipment: ['Rings or bar'],
            difficulty: 'intermediate',
          },
          {
            name: 'Banded Muscle-Up',
            description: 'Use resistance band for assistance',
            equipment: ['Rings or bar', 'Band'],
            difficulty: 'intermediate',
          },
          {
            name: 'Pull-Up + Dip',
            description: 'Separate the movements',
            equipment: ['Pull-up bar', 'Dip station'],
            difficulty: 'intermediate',
          },
          {
            name: 'Chest-to-Bar Pull-Up',
            description: 'High pull-up to build strength',
            equipment: ['Pull-up bar'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Pull-Up + Push-Up',
            description: 'Separate movements with minimal equipment',
            equipment: ['Pull-up bar'],
            difficulty: 'intermediate',
          },
        ],
      },
    ],
  },
  {
    id: 7,
    name: 'Box Jump',
    category: 'gymnastics',
    description: 'Jump onto box, full hip extension at top',
    equipment: ['Box'],
    musclesWorked: ['Quads', 'Glutes', 'Calves', 'Core'],
    scalings: [
      {
        limitation: 'mobility',
        options: [
          {
            name: 'Step-Up',
            description: 'Step onto box instead of jumping',
            equipment: ['Box'],
            difficulty: 'beginner',
          },
          {
            name: 'Lower Box Jump',
            description: 'Use shorter box height',
            equipment: ['Lower box'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Step-Up',
            description: 'Low-impact alternative',
            equipment: ['Box'],
            difficulty: 'beginner',
          },
          {
            name: 'Air Squat',
            description: 'Ground-based leg work',
            equipment: ['None'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'pregnancy',
        options: [
          {
            name: 'Step-Up',
            description: 'Avoid impact and jumping',
            equipment: ['Box'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'senior',
        options: [
          {
            name: 'Step-Up',
            description: 'Safe, controlled movement',
            equipment: ['Box or stairs'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
  {
    id: 8,
    name: 'Burpee',
    category: 'gymnastics',
    description: 'Chest to ground, jump and clap overhead',
    equipment: ['None'],
    musclesWorked: ['Full body', 'Cardio'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Step-Back Burpee',
            description: 'Step back instead of jumping back',
            equipment: ['None'],
            difficulty: 'beginner',
          },
          {
            name: 'Elevated Burpee',
            description: 'Hands on box to reduce difficulty',
            equipment: ['Box'],
            difficulty: 'beginner',
          },
          {
            name: 'No Push-Up Burpee',
            description: 'Skip the push-up portion',
            equipment: ['None'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Squat Thrust',
            description: 'No chest to ground or jump',
            equipment: ['None'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'pregnancy',
        options: [
          {
            name: 'Elevated Step-Back Burpee',
            description: 'Hands on box, step back, no jump',
            equipment: ['Box'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'senior',
        options: [
          {
            name: 'Chair Burpee',
            description: 'Use chair for support',
            equipment: ['Chair'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
  {
    id: 9,
    name: 'Double-Under',
    category: 'gymnastics',
    description: 'Jump rope passes under feet twice per jump',
    equipment: ['Jump rope'],
    musclesWorked: ['Calves', 'Shoulders', 'Cardio'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Single-Under',
            description: 'One rope pass per jump',
            equipment: ['Jump rope'],
            difficulty: 'beginner',
          },
          {
            name: 'Practice Singles',
            description: 'Focus on rhythm and timing',
            equipment: ['Jump rope'],
            difficulty: 'beginner',
          },
          {
            name: 'Penguin Taps',
            description: 'Practice wrist speed without jumping',
            equipment: ['Jump rope'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Imaginary Jump Rope',
            description: 'Jumping motion without rope',
            equipment: ['None'],
            difficulty: 'beginner',
          },
          {
            name: 'Low-Impact Step',
            description: 'Step side to side',
            equipment: ['None'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Jumping Jacks',
            description: 'No equipment needed',
            equipment: ['None'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'pregnancy',
        options: [
          {
            name: 'Step-Ups',
            description: 'Low-impact alternative',
            equipment: ['Box'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },

  // WEIGHTLIFTING MOVEMENTS
  {
    id: 10,
    name: 'Deadlift',
    category: 'weightlifting',
    description: 'Lift barbell from ground to standing position',
    equipment: ['Barbell', 'Plates'],
    musclesWorked: ['Hamstrings', 'Glutes', 'Back', 'Core'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Light Deadlift',
            description: 'Reduce weight significantly',
            equipment: ['Barbell or dumbbells'],
            difficulty: 'beginner',
          },
          {
            name: 'Romanian Deadlift',
            description: 'Reduced range of motion',
            equipment: ['Barbell or dumbbells'],
            difficulty: 'beginner',
          },
          {
            name: 'Kettlebell Deadlift',
            description: 'Lighter implement',
            equipment: ['Kettlebell'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'mobility',
        options: [
          {
            name: 'Rack Pull',
            description: 'Elevated starting position',
            equipment: ['Barbell', 'Rack'],
            difficulty: 'intermediate',
          },
          {
            name: 'Sumo Deadlift',
            description: 'Wider stance for better positioning',
            equipment: ['Barbell'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Trap Bar Deadlift',
            description: 'More neutral spine position',
            equipment: ['Trap bar'],
            difficulty: 'intermediate',
          },
          {
            name: 'Good Morning',
            description: 'Hip hinge pattern with less load',
            equipment: ['Barbell or PVC'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Dumbbell Deadlift',
            description: 'Use dumbbells instead of barbell',
            equipment: ['Dumbbells'],
            difficulty: 'beginner',
          },
          {
            name: 'Single-Leg Deadlift',
            description: 'Bodyweight or light weight',
            equipment: ['None or dumbbell'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'pregnancy',
        options: [
          {
            name: 'Sumo Deadlift',
            description: 'Wider stance, lighter weight',
            equipment: ['Barbell or dumbbells'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
  {
    id: 11,
    name: 'Back Squat',
    category: 'weightlifting',
    description: 'Barbell on back, squat to full depth',
    equipment: ['Barbell', 'Rack', 'Plates'],
    musclesWorked: ['Quads', 'Glutes', 'Hamstrings', 'Core'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Goblet Squat',
            description: 'Hold weight at chest',
            equipment: ['Dumbbell or kettlebell'],
            difficulty: 'beginner',
          },
          {
            name: 'Air Squat',
            description: 'Bodyweight only',
            equipment: ['None'],
            difficulty: 'beginner',
          },
          {
            name: 'Light Back Squat',
            description: 'Significantly reduced weight',
            equipment: ['Barbell'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'mobility',
        options: [
          {
            name: 'Box Squat',
            description: 'Squat to box for depth control',
            equipment: ['Barbell', 'Box'],
            difficulty: 'intermediate',
          },
          {
            name: 'Front Squat',
            description: 'Easier to achieve depth',
            equipment: ['Barbell'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Goblet Squat',
            description: 'Less spinal loading',
            equipment: ['Dumbbell'],
            difficulty: 'beginner',
          },
          {
            name: 'Wall Squat',
            description: 'Isometric hold for safety',
            equipment: ['Wall'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Dumbbell Squat',
            description: 'Hold dumbbells at sides',
            equipment: ['Dumbbells'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'pregnancy',
        options: [
          {
            name: 'Box Squat',
            description: 'Controlled depth, lighter weight',
            equipment: ['Box', 'Light barbell'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
  {
    id: 12,
    name: 'Overhead Squat',
    category: 'weightlifting',
    description: 'Squat with barbell locked out overhead',
    equipment: ['Barbell', 'Plates'],
    musclesWorked: ['Full body', 'Shoulders', 'Core'],
    scalings: [
      {
        limitation: 'mobility',
        options: [
          {
            name: 'PVC Overhead Squat',
            description: 'Practice with PVC pipe',
            equipment: ['PVC pipe'],
            difficulty: 'beginner',
          },
          {
            name: 'Partial Overhead Squat',
            description: 'Squat to comfortable depth',
            equipment: ['Barbell or PVC'],
            difficulty: 'intermediate',
          },
          {
            name: 'Front Squat',
            description: 'Easier position to maintain',
            equipment: ['Barbell'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'strength',
        options: [
          {
            name: 'Dumbbell Overhead Squat',
            description: 'Single dumbbell overhead',
            equipment: ['Dumbbell'],
            difficulty: 'intermediate',
          },
          {
            name: 'Goblet Squat',
            description: 'Weight at chest instead of overhead',
            equipment: ['Dumbbell'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Front Squat',
            description: 'Less shoulder stress',
            equipment: ['Barbell'],
            difficulty: 'intermediate',
          },
        ],
      },
    ],
  },
  {
    id: 13,
    name: 'Clean',
    category: 'weightlifting',
    description: 'Pull barbell from ground to front rack position',
    equipment: ['Barbell', 'Plates'],
    musclesWorked: ['Full body', 'Power'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Hang Clean',
            description: 'Start from hang position',
            equipment: ['Barbell'],
            difficulty: 'intermediate',
          },
          {
            name: 'Dumbbell Clean',
            description: 'Use dumbbells for lighter load',
            equipment: ['Dumbbells'],
            difficulty: 'beginner',
          },
          {
            name: 'Kettlebell Clean',
            description: 'Single arm clean with kettlebell',
            equipment: ['Kettlebell'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'mobility',
        options: [
          {
            name: 'Hang Power Clean',
            description: 'Reduced depth and range',
            equipment: ['Barbell'],
            difficulty: 'intermediate',
          },
          {
            name: 'Muscle Clean',
            description: 'No squat, pull to shoulders',
            equipment: ['Barbell'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Upright Row',
            description: 'Similar pulling pattern, less impact',
            equipment: ['Barbell or dumbbells'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Dumbbell Clean',
            description: 'Minimal equipment needed',
            equipment: ['Dumbbells'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
  {
    id: 14,
    name: 'Snatch',
    category: 'weightlifting',
    description: 'Pull barbell from ground to overhead in one motion',
    equipment: ['Barbell', 'Plates'],
    musclesWorked: ['Full body', 'Power', 'Coordination'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Hang Snatch',
            description: 'Start from hang position',
            equipment: ['Barbell'],
            difficulty: 'intermediate',
          },
          {
            name: 'Dumbbell Snatch',
            description: 'Single arm with dumbbell',
            equipment: ['Dumbbell'],
            difficulty: 'intermediate',
          },
          {
            name: 'PVC Snatch',
            description: 'Practice technique with PVC',
            equipment: ['PVC pipe'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'mobility',
        options: [
          {
            name: 'Power Snatch',
            description: 'Catch in partial squat',
            equipment: ['Barbell'],
            difficulty: 'intermediate',
          },
          {
            name: 'Muscle Snatch',
            description: 'No squat, pull to overhead',
            equipment: ['Barbell'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Dumbbell Snatch',
            description: 'Less technical, lighter load',
            equipment: ['Dumbbell'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Dumbbell Snatch',
            description: 'Single dumbbell alternative',
            equipment: ['Dumbbell'],
            difficulty: 'intermediate',
          },
        ],
      },
    ],
  },
  {
    id: 15,
    name: 'Thruster',
    category: 'weightlifting',
    description: 'Front squat directly into push press',
    equipment: ['Barbell', 'Plates'],
    musclesWorked: ['Full body', 'Legs', 'Shoulders'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Dumbbell Thruster',
            description: 'Use dumbbells for lighter load',
            equipment: ['Dumbbells'],
            difficulty: 'beginner',
          },
          {
            name: 'Light Thruster',
            description: 'Significantly reduce weight',
            equipment: ['Barbell'],
            difficulty: 'beginner',
          },
          {
            name: 'Front Squat + Press',
            description: 'Separate the movements',
            equipment: ['Barbell'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'mobility',
        options: [
          {
            name: 'Partial Thruster',
            description: 'Reduce squat depth',
            equipment: ['Barbell'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Dumbbell Thruster',
            description: 'More joint-friendly',
            equipment: ['Dumbbells'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Dumbbell Thruster',
            description: 'Minimal equipment',
            equipment: ['Dumbbells'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'pregnancy',
        options: [
          {
            name: 'Dumbbell Thruster',
            description: 'Lighter weight, controlled movement',
            equipment: ['Light dumbbells'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
  {
    id: 16,
    name: 'Bench Press',
    category: 'weightlifting',
    description: 'Press barbell from chest to full extension',
    equipment: ['Barbell', 'Bench', 'Plates'],
    musclesWorked: ['Chest', 'Triceps', 'Shoulders'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Dumbbell Bench Press',
            description: 'Use lighter dumbbells',
            equipment: ['Dumbbells', 'Bench'],
            difficulty: 'beginner',
          },
          {
            name: 'Push-Up',
            description: 'Bodyweight alternative',
            equipment: ['None'],
            difficulty: 'beginner',
          },
          {
            name: 'Light Bench Press',
            description: 'Reduce weight significantly',
            equipment: ['Barbell', 'Bench'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Floor Press',
            description: 'Reduced range of motion',
            equipment: ['Barbell or dumbbells'],
            difficulty: 'intermediate',
          },
          {
            name: 'Incline Push-Up',
            description: 'Low-impact alternative',
            equipment: ['Box'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Push-Up',
            description: 'No equipment needed',
            equipment: ['None'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
  {
    id: 17,
    name: 'Shoulder Press',
    category: 'weightlifting',
    description: 'Press barbell from shoulders to overhead',
    equipment: ['Barbell', 'Plates'],
    musclesWorked: ['Shoulders', 'Triceps', 'Core'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Dumbbell Press',
            description: 'Use lighter dumbbells',
            equipment: ['Dumbbells'],
            difficulty: 'beginner',
          },
          {
            name: 'Pike Push-Up',
            description: 'Bodyweight shoulder work',
            equipment: ['None'],
            difficulty: 'intermediate',
          },
          {
            name: 'Light Shoulder Press',
            description: 'Reduce weight',
            equipment: ['Barbell'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'mobility',
        options: [
          {
            name: 'Seated Press',
            description: 'Seated for stability',
            equipment: ['Barbell or dumbbells', 'Bench'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Dumbbell Press',
            description: 'More natural movement pattern',
            equipment: ['Dumbbells'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Pike Push-Up',
            description: 'No equipment needed',
            equipment: ['None'],
            difficulty: 'intermediate',
          },
        ],
      },
    ],
  },

  // CARDIO MOVEMENTS
  {
    id: 18,
    name: 'Running',
    category: 'cardio',
    description: 'Run specified distance or time',
    equipment: ['None'],
    musclesWorked: ['Legs', 'Cardio'],
    scalings: [
      {
        limitation: 'injury',
        options: [
          {
            name: 'Rowing',
            description: 'Low-impact cardio alternative',
            equipment: ['Rowing machine'],
            difficulty: 'beginner',
          },
          {
            name: 'Bike',
            description: 'Low-impact cardio',
            equipment: ['Bike or assault bike'],
            difficulty: 'beginner',
          },
          {
            name: 'Walking',
            description: 'Low-impact, same distance',
            equipment: ['None'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Jumping Jacks',
            description: 'Indoor cardio alternative',
            equipment: ['None'],
            difficulty: 'beginner',
          },
          {
            name: 'High Knees',
            description: 'Stationary running',
            equipment: ['None'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'pregnancy',
        options: [
          {
            name: 'Walking',
            description: 'Low-impact, safe alternative',
            equipment: ['None'],
            difficulty: 'beginner',
          },
          {
            name: 'Bike',
            description: 'Seated cardio',
            equipment: ['Bike'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'senior',
        options: [
          {
            name: 'Walking',
            description: 'Safe, effective cardio',
            equipment: ['None'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
  {
    id: 19,
    name: 'Rowing',
    category: 'cardio',
    description: 'Row specified distance or time on rowing machine',
    equipment: ['Rowing machine'],
    musclesWorked: ['Full body', 'Cardio'],
    scalings: [
      {
        limitation: 'injury',
        options: [
          {
            name: 'Bike',
            description: 'Lower back friendly',
            equipment: ['Bike'],
            difficulty: 'beginner',
          },
          {
            name: 'Ski Erg',
            description: 'Upper body cardio',
            equipment: ['Ski erg'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Running',
            description: 'No equipment needed',
            equipment: ['None'],
            difficulty: 'beginner',
          },
          {
            name: 'Jumping Jacks',
            description: 'Indoor alternative',
            equipment: ['None'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'pregnancy',
        options: [
          {
            name: 'Bike',
            description: 'Seated, low-impact',
            equipment: ['Bike'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
  {
    id: 20,
    name: 'Assault Bike',
    category: 'cardio',
    description: 'Bike with arms and legs for specified calories or time',
    equipment: ['Assault bike'],
    musclesWorked: ['Full body', 'Cardio'],
    scalings: [
      {
        limitation: 'injury',
        options: [
          {
            name: 'Regular Bike',
            description: 'Legs only, less intense',
            equipment: ['Bike'],
            difficulty: 'beginner',
          },
          {
            name: 'Rowing',
            description: 'Full body, different pattern',
            equipment: ['Rowing machine'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Burpees',
            description: 'Full body cardio',
            equipment: ['None'],
            difficulty: 'intermediate',
          },
          {
            name: 'Mountain Climbers',
            description: 'High intensity bodyweight',
            equipment: ['None'],
            difficulty: 'intermediate',
          },
        ],
      },
    ],
  },
  {
    id: 21,
    name: 'Wall Ball',
    category: 'mixed',
    description: 'Squat and throw medicine ball to target',
    equipment: ['Medicine ball', 'Wall target'],
    musclesWorked: ['Legs', 'Shoulders', 'Core'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Lighter Wall Ball',
            description: 'Reduce ball weight',
            equipment: ['Light medicine ball'],
            difficulty: 'beginner',
          },
          {
            name: 'Air Squat + Press',
            description: 'Separate movements, no ball',
            equipment: ['None'],
            difficulty: 'beginner',
          },
          {
            name: 'Goblet Squat',
            description: 'Hold weight, no throw',
            equipment: ['Dumbbell'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'mobility',
        options: [
          {
            name: 'Partial Wall Ball',
            description: 'Reduce squat depth',
            equipment: ['Medicine ball'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Front Squat',
            description: 'No throwing motion',
            equipment: ['Barbell'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Thruster',
            description: 'Similar movement pattern',
            equipment: ['Dumbbells'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'pregnancy',
        options: [
          {
            name: 'Goblet Squat',
            description: 'Controlled, no throwing',
            equipment: ['Light dumbbell'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
  {
    id: 22,
    name: 'Kettlebell Swing',
    category: 'mixed',
    description: 'Hip hinge movement swinging kettlebell to eye level',
    equipment: ['Kettlebell'],
    musclesWorked: ['Glutes', 'Hamstrings', 'Core', 'Shoulders'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Light Kettlebell Swing',
            description: 'Use lighter kettlebell',
            equipment: ['Light kettlebell'],
            difficulty: 'beginner',
          },
          {
            name: 'Dumbbell Swing',
            description: 'Use dumbbell instead',
            equipment: ['Dumbbell'],
            difficulty: 'beginner',
          },
          {
            name: 'Russian Swing',
            description: 'Swing to chest height only',
            equipment: ['Kettlebell'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Romanian Deadlift',
            description: 'Similar hip hinge, no swing',
            equipment: ['Barbell or dumbbells'],
            difficulty: 'beginner',
          },
          {
            name: 'Good Morning',
            description: 'Hip hinge pattern',
            equipment: ['Barbell or PVC'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Dumbbell Swing',
            description: 'Use dumbbell',
            equipment: ['Dumbbell'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'pregnancy',
        options: [
          {
            name: 'Romanian Deadlift',
            description: 'Controlled hip hinge',
            equipment: ['Light dumbbells'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
  {
    id: 23,
    name: 'Rope Climb',
    category: 'gymnastics',
    description: 'Climb rope to specified height',
    equipment: ['Climbing rope'],
    musclesWorked: ['Grip', 'Arms', 'Core', 'Legs'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Lying Rope Climb',
            description: 'Pull rope while lying down',
            equipment: ['Rope'],
            difficulty: 'beginner',
          },
          {
            name: 'Rope Pull-Up',
            description: 'Pull up on rope without climbing',
            equipment: ['Rope'],
            difficulty: 'intermediate',
          },
          {
            name: 'Towel Pull-Up',
            description: 'Grip strength work',
            equipment: ['Towel', 'Pull-up bar'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Ring Row',
            description: 'Similar pulling pattern',
            equipment: ['Rings'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Pull-Up',
            description: 'Similar pulling movement',
            equipment: ['Pull-up bar'],
            difficulty: 'intermediate',
          },
        ],
      },
    ],
  },
  {
    id: 24,
    name: 'Pistol Squat',
    category: 'gymnastics',
    description: 'Single-leg squat to full depth',
    equipment: ['None'],
    musclesWorked: ['Quads', 'Glutes', 'Balance', 'Core'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Box Pistol',
            description: 'Squat to box for assistance',
            equipment: ['Box'],
            difficulty: 'intermediate',
          },
          {
            name: 'Assisted Pistol',
            description: 'Hold onto pole or ring',
            equipment: ['Pole or ring'],
            difficulty: 'intermediate',
          },
          {
            name: 'Lunges',
            description: 'Single-leg work, easier',
            equipment: ['None'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'mobility',
        options: [
          {
            name: 'Partial Pistol',
            description: 'Reduce depth',
            equipment: ['None'],
            difficulty: 'intermediate',
          },
          {
            name: 'Bulgarian Split Squat',
            description: 'Single-leg with rear foot elevated',
            equipment: ['Box or bench'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Step-Up',
            description: 'Single-leg work, less stress',
            equipment: ['Box'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'beginner',
        options: [
          {
            name: 'Air Squat',
            description: 'Build foundational strength',
            equipment: ['None'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
  {
    id: 25,
    name: 'GHD Sit-Up',
    category: 'gymnastics',
    description: 'Sit-up on GHD machine with full extension',
    equipment: ['GHD machine'],
    musclesWorked: ['Abs', 'Hip Flexors'],
    scalings: [
      {
        limitation: 'strength',
        options: [
          {
            name: 'Abmat Sit-Up',
            description: 'Sit-up with abmat support',
            equipment: ['Abmat'],
            difficulty: 'beginner',
          },
          {
            name: 'Partial GHD Sit-Up',
            description: 'Reduce range of motion',
            equipment: ['GHD machine'],
            difficulty: 'intermediate',
          },
          {
            name: 'V-Up',
            description: 'Ground-based core work',
            equipment: ['None'],
            difficulty: 'intermediate',
          },
        ],
      },
      {
        limitation: 'injury',
        options: [
          {
            name: 'Dead Bug',
            description: 'Low-impact core work',
            equipment: ['None'],
            difficulty: 'beginner',
          },
          {
            name: 'Plank',
            description: 'Isometric core work',
            equipment: ['None'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'equipment',
        options: [
          {
            name: 'Sit-Up',
            description: 'Standard sit-up',
            equipment: ['None'],
            difficulty: 'beginner',
          },
        ],
      },
      {
        limitation: 'pregnancy',
        options: [
          {
            name: 'Standing Pallof Press',
            description: 'Anti-rotation core work',
            equipment: ['Band'],
            difficulty: 'beginner',
          },
        ],
      },
    ],
  },
];

export default { movements, limitationTypes, movementCategories };