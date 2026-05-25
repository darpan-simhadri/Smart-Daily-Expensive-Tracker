"""
Smart Daily Expense & Habit Tracker
BTech CSE Mini Project
Author: [Your Name]
Roll No: [Your Roll Number]
Date: [Submission Date]
"""

import datetime
import os

# ==================== CLASS 1: EXPENSE ====================
class Expense:
    """
    Represents a single expense entry
    Attributes: date, category, amount, description
    """
    def __init__(self, date, category, amount, description=""):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.description = description
    
    def display(self):
        """Display expense details"""
        print(f"  Date: {self.date} | Category: {self.category} | "
              f"Amount: ₹{self.amount:.2f} | Note: {self.description}")
    
    def to_string(self):
        """Convert to string for file storage"""
        return f"{self.date}|{self.category}|{self.amount}|{self.description}"
    
    @staticmethod
    def from_string(data):
        """Create Expense object from string"""
        parts = data.strip().split('|')
        return Expense(parts[0], parts[1], float(parts[2]), parts[3])


# ==================== CLASS 2: HABIT ====================
class Habit:
    """
    Represents daily habit tracking
    Attributes: date, study_hours, exercise_minutes, water_glasses, sleep_hours
    """
    def __init__(self, date, study_hours=0, exercise_minutes=0, 
                 water_glasses=0, sleep_hours=0):
        self.date = date
        self.study_hours = float(study_hours)
        self.exercise_minutes = int(exercise_minutes)
        self.water_glasses = int(water_glasses)
        self.sleep_hours = float(sleep_hours)
    
    def display(self):
        """Display habit details"""
        print(f"\n  📅 Date: {self.date}")
        print(f"  📚 Study: {self.study_hours} hours")
        print(f"  💪 Exercise: {self.exercise_minutes} minutes")
        print(f"  💧 Water: {self.water_glasses} glasses")
        print(f"  😴 Sleep: {self.sleep_hours} hours")
        print(f"  Score: {self.calculate_score()}/100")
    
    def calculate_score(self):
        """Calculate daily habit score (0-100)"""
        score = 0
        # Study: max 25 points (4+ hours = full points)
        score += min(25, (self.study_hours / 4) * 25)
        # Exercise: max 25 points (30+ min = full points)
        score += min(25, (self.exercise_minutes / 30) * 25)
        # Water: max 25 points (8+ glasses = full points)
        score += min(25, (self.water_glasses / 8) * 25)
        # Sleep: max 25 points (7-8 hours = full points)
        if 7 <= self.sleep_hours <= 8:
            score += 25
        elif 6 <= self.sleep_hours < 7 or 8 < self.sleep_hours <= 9:
            score += 15
        else:
            score += 5
        return round(score, 1)
    
    def to_string(self):
        """Convert to string for file storage"""
        return f"{self.date}|{self.study_hours}|{self.exercise_minutes}|" \
               f"{self.water_glasses}|{self.sleep_hours}"
    
    @staticmethod
    def from_string(data):
        """Create Habit object from string"""
        parts = data.strip().split('|')
        return Habit(parts[0], float(parts[1]), int(parts[2]), 
                     int(parts[3]), float(parts[4]))


# ==================== CLASS 3: FILE MANAGER ====================
class FileManager:
    """
    Handles all file operations for expenses and habits
    """
    def __init__(self):
        self.expenses_file = "expenses.txt"
        self.habits_file = "habits.txt"
        self.settings_file = "settings.txt"
        self._initialize_files()
    
    def _initialize_files(self):
        """Create files if they don't exist"""
        try:
            if not os.path.exists(self.expenses_file):
                open(self.expenses_file, 'w').close()
            if not os.path.exists(self.habits_file):
                open(self.habits_file, 'w').close()
            if not os.path.exists(self.settings_file):
                with open(self.settings_file, 'w') as f:
                    f.write("daily_budget=500\n")
        except Exception as e:
            print(f"Error initializing files: {e}")
    
    def save_expense(self, expense):
        """Save a new expense"""
        try:
            with open(self.expenses_file, 'a') as f:
                f.write(expense.to_string() + '\n')
            return True
        except Exception as e:
            print(f"Error saving expense: {e}")
            return False
    
    def load_expenses(self):
        """Load all expenses"""
        expenses = []
        try:
            with open(self.expenses_file, 'r') as f:
                for line in f:
                    if line.strip():
                        expenses.append(Expense.from_string(line))
        except Exception as e:
            print(f"Error loading expenses: {e}")
        return expenses
    
    def save_habit(self, habit):
        """Save habit data (overwrites existing date)"""
        try:
            habits = self.load_habits()
            # Remove existing entry for same date
            habits = [h for h in habits if h.date != habit.date]
            habits.append(habit)
            
            with open(self.habits_file, 'w') as f:
                for h in habits:
                    f.write(h.to_string() + '\n')
            return True
        except Exception as e:
            print(f"Error saving habit: {e}")
            return False
    
    def load_habits(self):
        """Load all habits"""
        habits = []
        try:
            with open(self.habits_file, 'r') as f:
                for line in f:
                    if line.strip():
                        habits.append(Habit.from_string(line))
        except Exception as e:
            print(f"Error loading habits: {e}")
        return habits
    
    def get_daily_budget(self):
        """Get daily budget from settings"""
        try:
            with open(self.settings_file, 'r') as f:
                for line in f:
                    if 'daily_budget' in line:
                        return float(line.split('=')[1].strip())
        except:
            return 500.0  # Default
        return 500.0
    
    def set_daily_budget(self, budget):
        """Update daily budget"""
        try:
            with open(self.settings_file, 'w') as f:
                f.write(f"daily_budget={budget}\n")
            return True
        except Exception as e:
            print(f"Error setting budget: {e}")
            return False


# ==================== CLASS 4: EXPENSE MANAGER ====================
class ExpenseManager:
    """
    Manages all expense-related operations
    """
    def __init__(self, file_manager):
        self.file_manager = file_manager
        self.expenses = []
        self.load_expenses()
    
    def load_expenses(self):
        """Load expenses from file"""
        self.expenses = self.file_manager.load_expenses()
    
    def add_expense(self, category, amount, description=""):
        """Add a new expense"""
        try:
            date = datetime.datetime.now().strftime("%Y-%m-%d")
            new_expense = Expense(date, category, amount, description)
            
            if self.file_manager.save_expense(new_expense):
                self.expenses.append(new_expense)
                print(f"\n✓ Expense of ₹{amount} added successfully!")
                
                # Check daily budget
                self.check_daily_budget(date)
                return True
            else:
                print("\n✗ Failed to add expense.")
                return False
        except Exception as e:
            print(f"Error adding expense: {e}")
            return False
    
    def check_daily_budget(self, date):
        """Check if daily budget exceeded"""
        daily_total = sum(e.amount for e in self.expenses if e.date == date)
        budget = self.file_manager.get_daily_budget()
        
        if daily_total > budget:
            print(f"\n⚠️  WARNING: Daily budget exceeded!")
            print(f"   Budget: ₹{budget:.2f} | Spent: ₹{daily_total:.2f}")
        elif daily_total > budget * 0.8:
            print(f"\n⚠️  ALERT: 80% of daily budget used!")
            print(f"   Remaining: ₹{budget - daily_total:.2f}")
    
    def view_all_expenses(self):
        """View all expenses"""
        if not self.expenses:
            print("\n📭 No expenses recorded yet.")
            return
        
        print(f"\n{'='*70}")
        print(f"ALL EXPENSES (Total Records: {len(self.expenses)})")
        print(f"{'='*70}")
        for expense in self.expenses:
            expense.display()
        print(f"{'='*70}\n")
    
    def get_total_expense(self):
        """Calculate total expense"""
        return sum(expense.amount for expense in self.expenses)
    
    def get_category_wise_total(self):
        """Get total expense by category"""
        category_totals = {}
        for expense in self.expenses:
            if expense.category in category_totals:
                category_totals[expense.category] += expense.amount
            else:
                category_totals[expense.category] = expense.amount
        return category_totals
    
    def get_daily_expenses(self, date):
        """Get expenses for a specific date"""
        return [e for e in self.expenses if e.date == date]
    
    def generate_expense_report(self):
        """Generate detailed expense report"""
        if not self.expenses:
            print("\n📭 No expenses to analyze.")
            return
        
        total = self.get_total_expense()
        category_totals = self.get_category_wise_total()
        
        print(f"\n{'='*70}")
        print("💰 EXPENSE ANALYSIS REPORT")
        print(f"{'='*70}")
        print(f"Total Expenses: ₹{total:.2f}")
        print(f"Average Daily Expense: ₹{self.get_average_daily_expense():.2f}")
        print(f"\nCategory-wise Breakdown:")
        print("-" * 70)
        
        # Sort categories by amount (highest first)
        sorted_categories = sorted(category_totals.items(), 
                                   key=lambda x: x[1], reverse=True)
        
        for category, amount in sorted_categories:
            percentage = (amount / total) * 100
            bar = '█' * int(percentage / 5)
            print(f"  {category:15s} ₹{amount:8.2f} ({percentage:5.1f}%) {bar}")
        
        print("-" * 70)
        print(f"Highest Spending: {sorted_categories[0][0]} "
              f"(₹{sorted_categories[0][1]:.2f})")
        print(f"{'='*70}\n")
    
    def get_average_daily_expense(self):
        """Calculate average daily expense"""
        if not self.expenses:
            return 0
        
        # Get unique dates
        dates = set(expense.date for expense in self.expenses)
        total = self.get_total_expense()
        return total / len(dates) if dates else 0
    
    def get_weekly_expense_summary(self):
        """Get last 7 days expense summary"""
        today = datetime.datetime.now().date()
        weekly_data = []
        
        for i in range(7):
            date = (today - datetime.timedelta(days=i)).strftime("%Y-%m-%d")
            daily_total = sum(e.amount for e in self.expenses if e.date == date)
            weekly_data.append((date, daily_total))
        
        return weekly_data


# ==================== CLASS 5: HABIT TRACKER ====================
class HabitTracker:
    """
    Manages habit tracking and analysis
    """
    def __init__(self, file_manager):
        self.file_manager = file_manager
        self.habits = []
        self.load_habits()
    
    def load_habits(self):
        """Load habits from file"""
        self.habits = self.file_manager.load_habits()
    
    def log_today_habits(self):
        """Log today's habits"""
        try:
            today = datetime.datetime.now().strftime("%Y-%m-%d")
            
            print(f"\n{'='*60}")
            print(f"📊 LOG HABITS FOR {today}")
            print(f"{'='*60}")
            
            # Input validation with error handling
            while True:
                try:
                    study = float(input("📚 Study hours (0-24): "))
                    if 0 <= study <= 24:
                        break
                    print("   ✗ Please enter hours between 0 and 24")
                except ValueError:
                    print("   ✗ Please enter a valid number")
            
            while True:
                try:
                    exercise = int(input("💪 Exercise minutes (0-300): "))
                    if 0 <= exercise <= 300:
                        break
                    print("   ✗ Please enter minutes between 0 and 300")
                except ValueError:
                    print("   ✗ Please enter a valid number")
            
            while True:
                try:
                    water = int(input("💧 Water glasses (0-20): "))
                    if 0 <= water <= 20:
                        break
                    print("   ✗ Please enter glasses between 0 and 20")
                except ValueError:
                    print("   ✗ Please enter a valid number")
            
            while True:
                try:
                    sleep = float(input("😴 Sleep hours (0-24): "))
                    if 0 <= sleep <= 24:
                        break
                    print("   ✗ Please enter hours between 0 and 24")
                except ValueError:
                    print("   ✗ Please enter a valid number")
            
            new_habit = Habit(today, study, exercise, water, sleep)
            
            if self.file_manager.save_habit(new_habit):
                # Update local list
                self.habits = [h for h in self.habits if h.date != today]
                self.habits.append(new_habit)
                
                print(f"\n✓ Habits logged successfully!")
                print(f"   Your score: {new_habit.calculate_score()}/100")
                self.provide_feedback(new_habit)
                return True
            else:
                print("\n✗ Failed to save habits.")
                return False
                
        except Exception as e:
            print(f"Error logging habits: {e}")
            return False
    
    def provide_feedback(self, habit):
        """Provide motivational feedback based on habits"""
        score = habit.calculate_score()
        
        print(f"\n{'='*60}")
        print("💡 PERSONALIZED FEEDBACK")
        print(f"{'='*60}")
        
        if score >= 80:
            print("🌟 Excellent! You're maintaining great habits!")
        elif score >= 60:
            print("👍 Good job! Keep improving!")
        elif score >= 40:
            print("💪 You can do better! Stay motivated!")
        else:
            print("⚠️  Need improvement. Let's work on building better habits!")
        
        # Specific suggestions
        if habit.study_hours < 4:
            print("📚 Suggestion: Try to study at least 4 hours daily")
        if habit.exercise_minutes < 30:
            print("💪 Suggestion: Aim for 30 minutes of exercise")
        if habit.water_glasses < 8:
            print("💧 Suggestion: Drink at least 8 glasses of water")
        if habit.sleep_hours < 7 or habit.sleep_hours > 8:
            print("😴 Suggestion: Maintain 7-8 hours of sleep for best health")
        
        print(f"{'='*60}\n")
    
    def view_all_habits(self):
        """View all habit records"""
        if not self.habits:
            print("\n📭 No habits recorded yet.")
            return
        
        print(f"\n{'='*70}")
        print(f"📊 ALL HABIT RECORDS (Total Days: {len(self.habits)})")
        print(f"{'='*70}")
        for habit in sorted(self.habits, key=lambda h: h.date, reverse=True):
            habit.display()
        print(f"{'='*70}\n")
    
    def calculate_average_score(self):
        """Calculate average habit score"""
        if not self.habits:
            return 0
        scores = [habit.calculate_score() for habit in self.habits]
        return sum(scores) / len(scores)
    
    def get_streak(self, habit_type):
        """Calculate consecutive days streak for a habit"""
        if not self.habits:
            return 0
        
        # Sort by date descending
        sorted_habits = sorted(self.habits, key=lambda h: h.date, reverse=True)
        streak = 0
        
        for habit in sorted_habits:
            if habit_type == 'study' and habit.study_hours >= 4:
                streak += 1
            elif habit_type == 'exercise' and habit.exercise_minutes >= 30:
                streak += 1
            elif habit_type == 'water' and habit.water_glasses >= 8:
                streak += 1
            elif habit_type == 'sleep' and 7 <= habit.sleep_hours <= 8:
                streak += 1
            else:
                break
        
        return streak
    
    def generate_habit_report(self):
        """Generate comprehensive habit report"""
        if not self.habits:
            print("\n📭 No habits to analyze.")
            return
        
        avg_score = self.calculate_average_score()
        avg_study = sum(h.study_hours for h in self.habits) / len(self.habits)
        avg_exercise = sum(h.exercise_minutes for h in self.habits) / len(self.habits)
        avg_water = sum(h.water_glasses for h in self.habits) / len(self.habits)
        avg_sleep = sum(h.sleep_hours for h in self.habits) / len(self.habits)
        
        print(f"\n{'='*70}")
        print("📊 HABIT ANALYSIS REPORT")
        print(f"{'='*70}")
        print(f"Total Days Tracked: {len(self.habits)}")
        print(f"Average Overall Score: {avg_score:.1f}/100")
        print(f"\nAverage Habits:")
        print(f"  📚 Study: {avg_study:.1f} hours/day")
        print(f"  💪 Exercise: {avg_exercise:.0f} minutes/day")
        print(f"  💧 Water: {avg_water:.0f} glasses/day")
        print(f"  😴 Sleep: {avg_sleep:.1f} hours/day")
        
        print(f"\nCurrent Streaks:")
        print(f"  📚 Study (4+ hrs): {self.get_streak('study')} days")
        print(f"  💪 Exercise (30+ min): {self.get_streak('exercise')} days")
        print(f"  💧 Water (8+ glasses): {self.get_streak('water')} days")
        print(f"  😴 Sleep (7-8 hrs): {self.get_streak('sleep')} days")
        
        print(f"\n💡 INSIGHTS:")
        if avg_score >= 75:
            print("  🌟 You're maintaining excellent habits! Keep it up!")
        elif avg_score >= 50:
            print("  👍 Good progress! Focus on consistency for better results.")
        else:
            print("  ⚠️  There's room for improvement. Stay consistent!")
        
        print(f"{'='*70}\n")
    
    def get_weekly_habit_summary(self):
        """Get last 7 days habit summary"""
        today = datetime.datetime.now().date()
        weekly_data = []
        
        for i in range(7):
            date = (today - datetime.timedelta(days=i)).strftime("%Y-%m-%d")
            habit = next((h for h in self.habits if h.date == date), None)
            score = habit.calculate_score() if habit else 0
            weekly_data.append((date, score))
        
        return weekly_data


# ==================== CLASS 6: SMART TRACKER (MAIN SYSTEM) ====================
class SmartTracker:
    """
    Main system controller with intelligence and menu
    """
    def __init__(self):
        self.file_manager = FileManager()
        self.expense_manager = ExpenseManager(self.file_manager)
        self.habit_tracker = HabitTracker(self.file_manager)
    
    def show_banner(self):
        """Display welcome banner"""
        print("\n" + "="*70)
        print(" " * 15 + " SMART DAILY EXPENSE & HABIT TRACKER ")
        print("="*70)
        print(" " * 20 + "Track | Analyze | Improve")
        print("="*70 + "\n")
    
    def main_menu(self):
        """Main menu system"""
        while True:
            print("\n" + "="*70)
            print("MAIN MENU")
            print("="*70)
            print(" EXPENSE MANAGEMENT")
            print("  1. Add New Expense")
            print("  2. View All Expenses")
            print("  3. Expense Analysis Report")
            print("  4. Set Daily Budget")
            print("\n HABIT TRACKING")
            print("  5. Log Today's Habits")
            print("  6. View All Habit Records")
            print("  7. Habit Analysis Report")
            print("\n SMART REPORTS")
            print("  8. Weekly Summary (Combined)")
            print("  9. Settings")
            print("  0. Exit")
            print("="*70)
            
            try:
                choice = input("\nEnter your choice (0-9): ").strip()
                
                if choice == '1':
                    self.add_expense_menu()
                elif choice == '2':
                    self.expense_manager.view_all_expenses()
                elif choice == '3':
                    self.expense_manager.generate_expense_report()
                elif choice == '4':
                    self.set_budget()
                elif choice == '5':
                    self.habit_tracker.log_today_habits()
                elif choice == '6':
                    self.habit_tracker.view_all_habits()
                elif choice == '7':
                    self.habit_tracker.generate_habit_report()
                elif choice == '8':
                    self.generate_weekly_summary()
                elif choice == '9':
                    self.settings_menu()
                elif choice == '0':
                    print("\n" + "="*70)
                    print("Thank you for using Smart Tracker!")
                    print("Stay healthy, stay wealthy! ")
                    print("="*70 + "\n")
                    break
                else:
                    print("\n✗ Invalid choice! Please enter 0-9.")
                    
            except KeyboardInterrupt:
                print("\n\nProgram interrupted. Exiting...")
                break
            except Exception as e:
                print(f"Error: {e}")
    
    def add_expense_menu(self):
        """Menu for adding expense"""
        print(f"\n{'='*60}")
        print("💰 ADD NEW EXPENSE")
        print(f"{'='*60}")
        print("Categories:")
        print("  1. Food & Dining")
        print("  2. Transportation")
        print("  3. Shopping")
        print("  4. Bills & Utilities")
        print("  5. Education")
        print("  6. Entertainment")
        print("  7. Healthcare")
        print("  8. Other")
        print(f"{'='*60}")
        
        category_map = {
            '1': 'Food',
            '2': 'Transportation',
            '3': 'Shopping',
            '4': 'Bills',
            '5': 'Education',
            '6': 'Entertainment',
            '7': 'Healthcare',
            '8': 'Other'
        }
        
        cat_choice = input("Select category (1-8): ").strip()
        
        if cat_choice not in category_map:
            print("\n✗ Invalid category!")
            return
        
        category = category_map[cat_choice]
        
        try:
            amount = float(input("Enter amount (₹): "))
            if amount <= 0:
                print("\n✗ Amount must be positive!")
                return
            
            description = input("Enter description (optional): ").strip()
            
            self.expense_manager.add_expense(category, amount, description)
            
        except ValueError:
            print("\n✗ Invalid amount! Please enter a number.")
    
    def set_budget(self):
        """Set daily budget"""
        try:
            current_budget = self.file_manager.get_daily_budget()
            print(f"\nCurrent daily budget: ₹{current_budget:.2f}")
            
            new_budget = float(input("Enter new daily budget (₹): "))
            if new_budget <= 0:
                print("\n✗ Budget must be positive!")
                return
            
            if self.file_manager.set_daily_budget(new_budget):
                print(f"\n✓ Daily budget updated to ₹{new_budget:.2f}")
            else:
                print("\n✗ Failed to update budget.")
        except ValueError:
            print("\n✗ Invalid amount! Please enter a number.")
    
    def generate_weekly_summary(self):
        """Generate combined weekly summary"""
        print(f"\n{'='*70}")
        print("📈 WEEKLY SUMMARY (LAST 7 DAYS)")
        print(f"{'='*70}")
        
        # Expense summary
        expense_data = self.expense_manager.get_weekly_expense_summary()
        print("\n💰 EXPENSE TREND:")
        print("-" * 70)
        for date, amount in reversed(expense_data):
            bar = '█' * int(amount / 50)
            print(f"  {date}: ₹{amount:7.2f} {bar}")
        
        # Habit summary
        habit_data = self.habit_tracker.get_weekly_habit_summary()
        print("\n📊 HABIT SCORE TREND:")
        print("-" * 70)
        for date, score in reversed(habit_data):
            bar = '█' * int(score / 5)
            print(f"  {date}: {score:5.1f}/100 {bar}")
        
        # Overall insights
        total_expense = sum(amt for _, amt in expense_data)
        avg_expense = total_expense / 7
        avg_habit_score = sum(score for _, score in habit_data) / 7
        
        print("\n💡 WEEKLY INSIGHTS:")
        print("-" * 70)
        print(f"  Total Spending: ₹{total_expense:.2f}")
        print(f"  Average Daily Spending: ₹{avg_expense:.2f}")
        print(f"  Average Habit Score: {avg_habit_score:.1f}/100")
        
        if avg_expense > self.file_manager.get_daily_budget():
            print(f"  ⚠️  You exceeded your daily budget this week!")
        else:
            print(f"  ✓ Great! You stayed within budget this week!")
        
        if avg_habit_score >= 70:
            print(f"  🌟 Excellent habit consistency this week!")
        elif avg_habit_score >= 50:
            print(f"  👍 Good habits, keep improving!")
        else:
            print(f"  💪 Focus on building better habits!")
        
        print(f"{'='*70}\n")
    
    def settings_menu(self):
        """Settings and preferences"""
        while True:
            print(f"\n{'='*60}")
            print("⚙️  SETTINGS")
            print(f"{'='*60}")
            print("1. View Current Settings")
            print("2. Change Daily Budget")
            print("3. Clear All Data (Caution!)")
            print("4. Back to Main Menu")
            print(f"{'='*60}")
            
            choice = input("\nEnter choice (1-4): ").strip()
            
            if choice == '1':
                budget = self.file_manager.get_daily_budget()
                print(f"\nDaily Budget: ₹{budget:.2f}")
                print(f"Total Expenses Recorded: {len(self.expense_manager.expenses)}")
                print(f"Total Habit Days Tracked: {len(self.habit_tracker.habits)}")
            
            elif choice == '2':
                self.set_budget()
            
            elif choice == '3':
                confirm = input("\n⚠️  WARNING: This will delete all data! Type 'DELETE' to confirm: ")
                if confirm == 'DELETE':
                    try:
                        open('expenses.txt', 'w').close()
                        open('habits.txt', 'w').close()
                        self.expense_manager.expenses = []
                        self.habit_tracker.habits = []
                        print("\n✓ All data cleared!")
                    except Exception as e:
                        print(f"\n✗ Error clearing data: {e}")
                else:
                    print("\n✗ Data deletion cancelled.")
            
            elif choice == '4':
                break
            
            else:
                print("\n✗ Invalid choice!")
    
    def run(self):
        """Start the application"""
        self.show_banner()
        self.main_menu()


# ==================== PROGRAM ENTRY POINT ====================
if __name__ == "__main__":
    try:
        tracker = SmartTracker()
        tracker.run()
    except Exception as e:
        print(f"Fatal Error: {e}")