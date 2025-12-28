"""
CrossFit Workout Planner Desktop Application
Windows desktop application for generating and managing CrossFit workouts
Based on Greg Glassman's theoretical template for CrossFit programming
"""

import sys
import os
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional

from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QTabWidget, QLabel, QPushButton, 
                             QTextEdit, QComboBox, QSpinBox, QSlider, 
                             QListWidget, QListWidgetItem, QMessageBox,
                             QDialog, QFormLayout, QLineEdit, QCheckBox,
                             QGroupBox, QScrollArea, QFrame, QSplitter,
                             QTableWidget, QTableWidgetItem, QHeaderView,
                             QProgressBar, QFileDialog, QMenuBar, QMenu,
                             QAction, QStatusBar)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal, QThread
from PyQt5.QtGui import QFont, QIcon, QPixmap, QPalette, QColor

from workout_generator import WorkoutGenerator

class WorkoutGenerationThread(QThread):
    """Thread for generating workouts to prevent UI freezing"""
    workout_generated = pyqtSignal(dict)
    plan_generated = pyqtSignal(dict)
    error_occurred = pyqtSignal(str)
    
    def __init__(self, generator, workout_type, **kwargs):
        super().__init__()
        self.generator = generator
        self.workout_type = workout_type
        self.kwargs = kwargs
    
    def run(self):
        try:
            if self.workout_type == 'single':
                workout = self.generator.generate_single_element_workout(
                    self.kwargs['modality'], 
                    self.kwargs['difficulty']
                )
                self.workout_generated.emit(workout)
            elif self.workout_type == 'couplet':
                workout = self.generator.generate_couplet_workout(
                    self.kwargs['modalities'], 
                    self.kwargs['difficulty']
                )
                self.workout_generated.emit(workout)
            elif self.workout_type == 'triplet':
                workout = self.generator.generate_triplet_workout(
                    self.kwargs['difficulty']
                )
                self.workout_generated.emit(workout)
            elif self.workout_type == 'weekly':
                schedule = self.generator.generate_weekly_workout_schedule(
                    self.kwargs['theme'], 
                    self.kwargs['difficulty']
                )
                self.workout_generated.emit({'weekly_schedule': schedule})
            elif self.workout_type == 'plan':
                plan = self.generator.generate_12_week_plan(
                    self.kwargs['theme'], 
                    self.kwargs['difficulty']
                )
                self.plan_generated.emit(plan)
        except Exception as e:
            self.error_occurred.emit(str(e))

class WorkoutDisplayWidget(QWidget):
    """Widget for displaying workout details"""
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.current_workout = None
    
    def setup_ui(self):
        layout = QVBoxLayout()
        
        # Workout title
        self.title_label = QLabel("Select a workout to view details")
        self.title_label.setFont(QFont("Arial", 14, QFont.Bold))
        layout.addWidget(self.title_label)
        
        # Workout info
        info_frame = QFrame()
        info_layout = QFormLayout()
        
        self.type_label = QLabel("")
        self.difficulty_label = QLabel("")
        self.duration_label = QLabel("")
        self.description_label = QLabel("")
        
        info_layout.addRow("Type:", self.type_label)
        info_layout.addRow("Difficulty:", self.difficulty_label)
        info_layout.addRow("Duration:", self.duration_label)
        info_layout.addRow("Description:", self.description_label)
        
        info_frame.setLayout(info_layout)
        layout.addWidget(info_frame)
        
        # Exercises
        self.exercises_label = QLabel("Exercises:")
        self.exercises_label.setFont(QFont("Arial", 12, QFont.Bold))
        layout.addWidget(self.exercises_label)
        
        self.exercises_text = QTextEdit()
        self.exercises_text.setReadOnly(True)
        self.exercises_text.setMaximumHeight(200)
        layout.addWidget(self.exercises_text)
        
        # Workout notes
        self.notes_label = QLabel("Notes:")
        self.notes_label.setFont(QFont("Arial", 12, QFont.Bold))
        layout.addWidget(self.notes_label)
        
        self.notes_text = QTextEdit()
        self.notes_text.setReadOnly(True)
        self.notes_text.setMaximumHeight(100)
        layout.addWidget(self.notes_text)
        
        # Action buttons
        button_layout = QHBoxLayout()
        
        self.save_button = QPushButton("Save Workout")
        self.save_button.clicked.connect(self.save_workout)
        
        self.export_button = QPushButton("Export for BTB")
        self.export_button.clicked.connect(self.export_workout)
        
        self.regenerate_button = QPushButton("Regenerate")
        self.regenerate_button.clicked.connect(self.regenerate_workout)
        
        button_layout.addWidget(self.save_button)
        button_layout.addWidget(self.export_button)
        button_layout.addWidget(self.regenerate_button)
        button_layout.addStretch()
        
        layout.addLayout(button_layout)
        layout.addStretch()
        
        self.setLayout(layout)
    
    def display_workout(self, workout: Dict):
        """Display workout details"""
        self.current_workout = workout
        
        self.title_label.setText(workout.get('name', 'Workout'))
        self.type_label.setText(workout.get('type', ''))
        self.difficulty_label.setText(f"{workout.get('difficulty_level', 3)}/5")
        self.duration_label.setText(f"{workout.get('estimated_duration', 30)} minutes")
        self.description_label.setText(workout.get('description', ''))
        
        # Display exercises
        exercises_text = ""
        for i, exercise_data in enumerate(workout.get('exercises', []), 1):
            exercise = exercise_data.get('exercise', {})
            exercises_text += f"{i}. {exercise.get('name', 'Exercise')}\n"
            
            if exercise_data.get('reps'):
                exercises_text += f"   Reps: {exercise_data['reps']}\n"
            if exercise_data.get('weight'):
                exercises_text += f"   Weight: {exercise_data['weight']}\n"
            if exercise_data.get('distance'):
                exercises_text += f"   Distance: {exercise_data['distance']}\n"
            if exercise_data.get('workout_type'):
                exercises_text += f"   Type: {exercise_data['workout_type']}\n"
            if exercise_data.get('specification'):
                exercises_text += f"   Specification: {exercise_data['specification']}\n"
            
            exercises_text += f"   Notes: {exercise_data.get('notes', '')}\n\n"
        
        self.exercises_text.setPlainText(exercises_text)
        
        # Additional notes
        notes = ""
        if workout.get('rounds'):
            notes += f"Complete {workout['rounds']} rounds for time\n"
        if workout.get('time_cap'):
            notes += f"AMRAP {workout['time_cap']} minutes\n"
        if workout.get('priority_type'):
            notes += f"Priority: {workout['priority_type']}\n"
        
        self.notes_text.setPlainText(notes)
    
    def save_workout(self):
        """Save current workout"""
        if self.current_workout:
            # Save logic would go here
            QMessageBox.information(self, "Saved", "Workout saved successfully!")
    
    def export_workout(self):
        """Export workout for Beyond the Whiteboard"""
        if self.current_workout:
            # Export logic would go here
            QMessageBox.information(self, "Exported", "Workout exported for Beyond the Whiteboard!")
    
    def regenerate_workout(self):
        """Regenerate current workout type"""
        # This would trigger regeneration
        QMessageBox.information(self, "Regenerate", "Workout regeneration triggered!")

class WorkoutGeneratorWidget(QWidget):
    """Main workout generation interface"""
    
    workout_generated = pyqtSignal(dict)
    
    def __init__(self):
        super().__init__()
        self.generator = WorkoutGenerator()
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("CrossFit Workout Generator")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Generator controls
        controls_group = QGroupBox("Workout Controls")
        controls_layout = QFormLayout()
        
        # Workout type selection
        self.workout_type_combo = QComboBox()
        self.workout_type_combo.addItems([
            "Single Element - Metabolic",
            "Single Element - Gymnastics", 
            "Single Element - Weightlifting",
            "Couplet - Mixed Modalities",
            "Triplet - All Modalities"
        ])
        controls_layout.addRow("Workout Type:", self.workout_type_combo)
        
        # Theme selection
        self.theme_combo = QComboBox()
        self.theme_combo.addItems([
            "General Fitness",
            "Olympic Lifting",
            "Cardio Endurance", 
            "Bodyweight Skills",
            "Competition Prep",
            "Strength Focus"
        ])
        controls_layout.addRow("Theme:", self.theme_combo)
        
        # Difficulty slider
        self.difficulty_slider = QSlider(Qt.Horizontal)
        self.difficulty_slider.setRange(1, 5)
        self.difficulty_slider.setValue(3)
        self.difficulty_label = QLabel("3")
        difficulty_layout = QHBoxLayout()
        difficulty_layout.addWidget(self.difficulty_slider)
        difficulty_layout.addWidget(self.difficulty_label)
        self.difficulty_slider.valueChanged.connect(
            lambda v: self.difficulty_label.setText(str(v))
        )
        controls_layout.addRow("Difficulty:", difficulty_layout)
        
        controls_group.setLayout(controls_layout)
        layout.addWidget(controls_group)
        
        # Generate buttons
        button_layout = QHBoxLayout()
        
        self.generate_workout_button = QPushButton("Generate Workout")
        self.generate_workout_button.clicked.connect(self.generate_workout)
        self.generate_workout_button.setFont(QFont("Arial", 12, QFont.Bold))
        
        self.generate_week_button = QPushButton("Generate Week")
        self.generate_week_button.clicked.connect(self.generate_week)
        
        self.generate_plan_button = QPushButton("Generate 12-Week Plan")
        self.generate_plan_button.clicked.connect(self.generate_plan)
        
        button_layout.addWidget(self.generate_workout_button)
        button_layout.addWidget(self.generate_week_button)
        button_layout.addWidget(self.generate_plan_button)
        
        layout.addLayout(button_layout)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        layout.addWidget(self.progress_bar)
        
        # Status label
        self.status_label = QLabel("Ready to generate workouts")
        layout.addWidget(self.status_label)
        
        layout.addStretch()
        self.setLayout(layout)
    
    def generate_workout(self):
        """Generate a single workout"""
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)  # Indeterminate progress
        self.status_label.setText("Generating workout...")
        
        workout_type = self.workout_type_combo.currentText()
        difficulty = self.difficulty_slider.value()
        
        # Use thread for generation
        if "Single Element" in workout_type:
            modality = workout_type.split()[-1][0]  # M, G, or W
            thread = WorkoutGenerationThread(self.generator, 'single', 
                                           modality=modality, difficulty=difficulty)
        elif "Couplet" in workout_type:
            thread = WorkoutGenerationThread(self.generator, 'couplet', 
                                           modalities='MG', difficulty=difficulty)
        else:  # Triplet
            thread = WorkoutGenerationThread(self.generator, 'triplet', 
                                           difficulty=difficulty)
        
        thread.workout_generated.connect(self.on_workout_generated)
        thread.error_occurred.connect(self.on_error)
        thread.start()
    
    def generate_week(self):
        """Generate weekly workout schedule"""
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)
        self.status_label.setText("Generating weekly schedule...")
        
        theme = self.theme_combo.currentText()
        difficulty = self.difficulty_slider.value()
        
        thread = WorkoutGenerationThread(self.generator, 'weekly', 
                                       theme=theme, difficulty=difficulty)
        thread.workout_generated.connect(self.on_workout_generated)
        thread.error_occurred.connect(self.on_error)
        thread.start()
    
    def generate_plan(self):
        """Generate 12-week training plan"""
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)
        self.status_label.setText("Generating 12-week plan...")
        
        theme = self.theme_combo.currentText()
        difficulty = self.difficulty_slider.value()
        
        thread = WorkoutGenerationThread(self.generator, 'plan', 
                                       theme=theme, difficulty=difficulty)
        thread.plan_generated.connect(self.on_plan_generated)
        thread.error_occurred.connect(self.on_error)
        thread.start()
    
    def on_workout_generated(self, workout):
        """Handle workout generation completion"""
        self.progress_bar.setVisible(False)
        self.status_label.setText("Workout generated successfully!")
        self.workout_generated.emit(workout)
    
    def on_plan_generated(self, plan):
        """Handle plan generation completion"""
        self.progress_bar.setVisible(False)
        self.status_label.setText("12-week plan generated successfully!")
        self.workout_generated.emit(plan)
    
    def on_error(self, error_msg):
        """Handle generation errors"""
        self.progress_bar.setVisible(False)
        self.status_label.setText(f"Error: {error_msg}")
        QMessageBox.critical(self, "Generation Error", error_msg)

class CustomWorkoutWidget(QWidget):
    """Widget for creating and managing custom workouts"""
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Custom Workout Creator")
        title.setFont(QFont("Arial", 14, QFont.Bold))
        layout.addWidget(title)
        
        # Workout name
        name_layout = QHBoxLayout()
        name_layout.addWidget(QLabel("Workout Name:"))
        self.name_input = QLineEdit()
        name_layout.addWidget(self.name_input)
        layout.addLayout(name_layout)
        
        # Workout description
        layout.addWidget(QLabel("Description:"))
        self.description_input = QTextEdit()
        self.description_input.setMaximumHeight(80)
        layout.addWidget(self.description_input)
        
        # Exercise builder
        exercise_group = QGroupBox("Add Exercises")
        exercise_layout = QVBoxLayout()
        
        # Exercise selection
        selection_layout = QHBoxLayout()
        selection_layout.addWidget(QLabel("Category:"))
        self.category_combo = QComboBox()
        self.category_combo.addItems(["Metabolic", "Gymnastics", "Weightlifting"])
        selection_layout.addWidget(self.category_combo)
        
        selection_layout.addWidget(QLabel("Exercise:"))
        self.exercise_combo = QComboBox()
        selection_layout.addWidget(self.exercise_combo)
        
        exercise_layout.addLayout(selection_layout)
        
        # Exercise details
        details_layout = QFormLayout()
        self.reps_input = QLineEdit()
        self.weight_input = QLineEdit()
        self.sets_input = QLineEdit()
        
        details_layout.addRow("Reps:", self.reps_input)
        details_layout.addRow("Weight:", self.weight_input)
        details_layout.addRow("Sets:", self.sets_input)
        
        exercise_layout.addLayout(details_layout)
        
        # Add exercise button
        self.add_exercise_button = QPushButton("Add Exercise")
        exercise_layout.addWidget(self.add_exercise_button)
        
        # Exercise list
        self.exercise_list = QListWidget()
        exercise_layout.addWidget(self.exercise_list)
        
        exercise_group.setLayout(exercise_layout)
        layout.addWidget(exercise_group)
        
        # Save buttons
        button_layout = QHBoxLayout()
        self.save_custom_button = QPushButton("Save Custom Workout")
        self.save_custom_button.clicked.connect(self.save_custom_workout)
        
        self.clear_button = QPushButton("Clear")
        self.clear_button.clicked.connect(self.clear_form)
        
        button_layout.addWidget(self.save_custom_button)
        button_layout.addWidget(self.clear_button)
        button_layout.addStretch()
        
        layout.addLayout(button_layout)
        layout.addStretch()
        
        self.setLayout(layout)
        self.load_exercises()
    
    def load_exercises(self):
        """Load exercises based on selected category"""
        # This would load from database
        pass
    
    def save_custom_workout(self):
        """Save custom workout"""
        # Save logic here
        QMessageBox.information(self, "Saved", "Custom workout saved!")
    
    def clear_form(self):
        """Clear all form fields"""
        self.name_input.clear()
        self.description_input.clear()
        self.reps_input.clear()
        self.weight_input.clear()
        self.sets_input.clear()
        self.exercise_list.clear()

class PlanManagerWidget(QWidget):
    """Widget for managing training plans"""
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Training Plan Manager")
        title.setFont(QFont("Arial", 14, QFont.Bold))
        layout.addWidget(title)
        
        # Plan table
        self.plan_table = QTableWidget()
        self.plan_table.setColumnCount(4)
        self.plan_table.setHorizontalHeaderLabels(["Name", "Theme", "Duration", "Created"])
        self.plan_table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.plan_table)
        
        # Action buttons
        button_layout = QHBoxLayout()
        
        self.load_plan_button = QPushButton("Load Plan")
        self.edit_plan_button = QPushButton("Edit Plan")
        self.delete_plan_button = QPushButton("Delete Plan")
        self.export_plan_button = QPushButton("Export Plan")
        
        button_layout.addWidget(self.load_plan_button)
        button_layout.addWidget(self.edit_plan_button)
        button_layout.addWidget(self.delete_plan_button)
        button_layout.addWidget(self.export_plan_button)
        button_layout.addStretch()
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        self.load_saved_plans()
    
    def load_saved_plans(self):
        """Load saved training plans"""
        # Load from database
        pass

class CrossFitWorkoutPlanner(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CrossFit Workout Planner")
        self.setGeometry(100, 100, 1200, 800)
        
        # Set application style
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
            QGroupBox {
                font-weight: bold;
                border: 2px solid #cccccc;
                border-radius: 5px;
                margin-top: 1ex;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
        """)
        
        self.setup_ui()
        self.create_menu()
        self.create_status_bar()
    
    def setup_ui(self):
        """Setup main user interface"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QHBoxLayout()
        
        # Left panel - Generator
        self.generator_widget = WorkoutGeneratorWidget()
        self.generator_widget.setMaximumWidth(400)
        
        # Right panel - Display
        right_panel = QWidget()
        right_layout = QVBoxLayout()
        
        # Tab widget for different views
        self.tab_widget = QTabWidget()
        
        # Workout display tab
        self.workout_display = WorkoutDisplayWidget()
        self.tab_widget.addTab(self.workout_display, "Workout Details")
        
        # Custom workout tab
        self.custom_workout_widget = CustomWorkoutWidget()
        self.tab_widget.addTab(self.custom_workout_widget, "Custom Workout")
        
        # Plan manager tab
        self.plan_manager_widget = PlanManagerWidget()
        self.tab_widget.addTab(self.plan_manager_widget, "Plan Manager")
        
        right_layout.addWidget(self.tab_widget)
        right_panel.setLayout(right_layout)
        
        # Add to main layout with splitter
        splitter = QSplitter(Qt.Horizontal)
        splitter.addWidget(self.generator_widget)
        splitter.addWidget(right_panel)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 2)
        
        main_layout.addWidget(splitter)
        central_widget.setLayout(main_layout)
        
        # Connect signals
        self.generator_widget.workout_generated.connect(self.display_generated_workout)
    
    def create_menu(self):
        """Create application menu bar"""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("File")
        
        new_action = QAction("New Workout", self)
        new_action.triggered.connect(self.new_workout)
        file_menu.addAction(new_action)
        
        open_action = QAction("Open Plan", self)
        open_action.triggered.connect(self.open_plan)
        file_menu.addAction(open_action)
        
        save_action = QAction("Save Plan", self)
        save_action.triggered.connect(self.save_plan)
        file_menu.addAction(save_action)
        
        file_menu.addSeparator()
        
        export_action = QAction("Export to BTB", self)
        export_action.triggered.connect(self.export_to_btb)
        file_menu.addAction(export_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Tools menu
        tools_menu = menubar.addMenu("Tools")
        
        preferences_action = QAction("Preferences", self)
        preferences_action.triggered.connect(self.show_preferences)
        tools_menu.addAction(preferences_action)
        
        # Help menu
        help_menu = menubar.addMenu("Help")
        
        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def create_status_bar(self):
        """Create status bar"""
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready")
    
    def display_generated_workout(self, workout_data):
        """Display generated workout in the display widget"""
        self.tab_widget.setCurrentIndex(0)  # Switch to workout details tab
        self.workout_display.display_workout(workout_data)
        self.status_bar.showMessage("Workout generated and displayed")
    
    def new_workout(self):
        """Create new workout"""
        self.tab_widget.setCurrentIndex(1)  # Custom workout tab
    
    def open_plan(self):
        """Open existing plan"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open Plan", "", "JSON Files (*.json)")
        if file_path:
            # Load plan logic
            self.status_bar.showMessage(f"Plan loaded from {file_path}")
    
    def save_plan(self):
        """Save current plan"""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Plan", "", "JSON Files (*.json)")
        if file_path:
            # Save plan logic
            self.status_bar.showMessage(f"Plan saved to {file_path}")
    
    def export_to_btb(self):
        """Export workout for Beyond the Whiteboard"""
        # Export logic
        QMessageBox.information(self, "Export", "Workout exported for Beyond the Whiteboard!")
    
    def show_preferences(self):
        """Show preferences dialog"""
        QMessageBox.information(self, "Preferences", "Preferences dialog would open here")
    
    def show_about(self):
        """Show about dialog"""
        QMessageBox.about(self, "About CrossFit Workout Planner",
                         "CrossFit Workout Planner v1.0\n\n"
                         "A comprehensive workout planning application\n"
                         "based on Greg Glassman's CrossFit programming template.\n\n"
                         "Generated workouts follow CrossFit principles\n"
                         "and can be exported to Beyond the Whiteboard.")

def main():
    """Main application entry point"""
    app = QApplication(sys.argv)
    app.setApplicationName("CrossFit Workout Planner")
    app.setApplicationVersion("1.0")
    
    # Set application icon (if available)
    # app.setWindowIcon(QIcon("icon.png"))
    
    window = CrossFitWorkoutPlanner()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()