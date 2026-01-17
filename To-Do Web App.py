import streamlit as st
import json
import os
from datetime import datetime, timedelta
from pathlib import Path
import shutil
import uuid

# Page configuration
st.set_page_config(
    page_title="📝 To-Do Web App",
    page_icon="✅",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        text-align: center;
        color: #2E86AB;
        font-size: 2.5em;
        font-weight: bold;
        margin-bottom: 1em;
    }
    .task-card {
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        border-left: 5px solid #2E86AB;
    }
    .completed-task {
        background-color: #E8F5E9;
        text-decoration: line-through;
    }
    .pending-task {
        background-color: #FFF3E0;
    }
    .urgent-task {
        border-left-color: #D32F2F;
        background-color: #FFEBEE;
    }
    </style>
    """, unsafe_allow_html=True)

class EnhancedToDoApp:
    def __init__(self, data_file='tasks_data.json'):
        self.data_file = data_file
        self.backup_dir = 'backups'
        self._ensure_backup_dir()
        self.tasks = self.load_from_file()

    def _ensure_backup_dir(self):
        """Ensure backup directory exists"""
        if not os.path.exists(self.backup_dir):
            os.makedirs(self.backup_dir)

    def _create_backup(self):
        """Create a backup of the current data file"""
        try:
            if os.path.exists(self.data_file):
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                backup_file = os.path.join(self.backup_dir, f"tasks_backup_{timestamp}.json")
                shutil.copy2(self.data_file, backup_file)

                # Keep only last 5 backups
                backups = sorted([f for f in os.listdir(self.backup_dir) if f.startswith('tasks_backup_')])
                if len(backups) > 5:
                    for old_backup in backups[:-5]:
                        os.remove(os.path.join(self.backup_dir, old_backup))
        except Exception as e:
            st.warning(f"Backup creation failed: {str(e)}")

    def load_from_file(self):
        """Load tasks from JSON file with error handling"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    # Validate data structure
                    if isinstance(data, list):
                        return [task for task in data if self._validate_task(task)]
                    return []
            except json.JSONDecodeError as e:
                st.error(f"Error loading tasks: Corrupted file. {str(e)}")
                return []
            except Exception as e:
                st.error(f"Error loading tasks: {str(e)}")
                return []
        return []

    def _validate_task(self, task):
        """Validate task structure"""
        required_fields = ['id', 'task', 'completed']
        return all(field in task for field in required_fields)

    def save_to_file(self):
        """Save tasks to JSON file with backup and error handling"""
        try:
            # Create backup before saving
            self._create_backup()

            # Save to file
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.tasks, f, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            st.error(f"Error saving tasks: {str(e)}")
            return False

    def _generate_unique_id(self):
        """Generate a unique ID for tasks"""
        if not self.tasks:
            return 1
        return max(task['id'] for task in self.tasks) + 1

    def add_task(self, task, date=None, time=None, category="General", priority="Medium", description=""):
        """Add a new task with proper ID generation"""
        try:
            task_entry = {
                'id': self._generate_unique_id(),
                'task': task.strip(),
                'description': description.strip(),
                'date': date,
                'time': time,
                'category': category,
                'priority': priority,
                'completed': False,
                'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'completed_at': None
            }
            self.tasks.append(task_entry)
            self.save_to_file()
            return True
        except Exception as e:
            st.error(f"Error adding task: {str(e)}")
            return False

    def edit_task(self, task_id, task=None, date=None, time=None, category=None, priority=None, description=None):
        """Edit an existing task"""
        try:
            for t in self.tasks:
                if t['id'] == task_id:
                    if task is not None:
                        t['task'] = task.strip()
                    if description is not None:
                        t['description'] = description.strip()
                    if date is not None:
                        t['date'] = date
                    if time is not None:
                        t['time'] = time
                    if category is not None:
                        t['category'] = category
                    if priority is not None:
                        t['priority'] = priority
                    t['modified_at'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    self.save_to_file()
                    return True
            return False
        except Exception as e:
            st.error(f"Error editing task: {str(e)}")
            return False

    def delete_task(self, task_id):
        """Delete a task by ID"""
        try:
            self.tasks = [task for task in self.tasks if task['id'] != task_id]
            self.save_to_file()
            return True
        except Exception as e:
            st.error(f"Error deleting task: {str(e)}")
            return False

    def mark_complete(self, task_id):
        """Mark task as completed"""
        try:
            for task in self.tasks:
                if task['id'] == task_id:
                    task['completed'] = not task['completed']
                    if task['completed']:
                        task['completed_at'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    else:
                        task['completed_at'] = None
            self.save_to_file()
            return True
        except Exception as e:
            st.error(f"Error updating task: {str(e)}")
            return False

    def search_tasks(self, query):
        """Search tasks by keyword"""
        query = query.lower().strip()
        if not query:
            return self.tasks

        return [task for task in self.tasks
                if query in task['task'].lower()
                or query in task.get('description', '').lower()
                or query in task.get('category', '').lower()]

    def get_tasks_by_category(self, category=None):
        """Get tasks filtered by category"""
        if category:
            return [task for task in self.tasks if task['category'] == category]
        return self.tasks

    def get_pending_tasks(self):
        """Get all pending tasks"""
        return [task for task in self.tasks if not task['completed']]

    def get_completed_tasks(self):
        """Get all completed tasks"""
        return [task for task in self.tasks if task['completed']]

    def get_overdue_tasks(self):
        """Get all overdue tasks"""
        today = datetime.now().date()
        overdue = []

        for task in self.tasks:
            if not task['completed'] and task.get('date'):
                try:
                    task_date = datetime.strptime(task['date'], "%Y-%m-%d").date()
                    if task_date < today:
                        overdue.append(task)
                except:
                    pass

        return overdue

    def sort_tasks(self, tasks, sort_by='date'):
        """Sort tasks by specified criteria"""
        if sort_by == 'date':
            return sorted(tasks, key=lambda x: x.get('date') or '9999-12-31')
        elif sort_by == 'priority':
            priority_order = {'High': 0, 'Medium': 1, 'Low': 2}
            return sorted(tasks, key=lambda x: priority_order.get(x.get('priority', 'Medium'), 1))
        elif sort_by == 'category':
            return sorted(tasks, key=lambda x: x.get('category', ''))
        elif sort_by == 'created':
            return sorted(tasks, key=lambda x: x.get('created_at', ''), reverse=True)
        return tasks

    def get_stats(self):
        """Get task statistics"""
        total = len(self.tasks)
        completed = len(self.get_completed_tasks())
        pending = len(self.get_pending_tasks())
        overdue = len(self.get_overdue_tasks())

        return {
            'total': total,
            'completed': completed,
            'pending': pending,
            'overdue': overdue,
            'completion_rate': (completed / total * 100) if total > 0 else 0
        }

    def import_tasks(self, imported_data):
        """Import tasks from JSON data"""
        try:
            if isinstance(imported_data, list):
                for task in imported_data:
                    if self._validate_task(task):
                        # Assign new ID to avoid conflicts
                        task['id'] = self._generate_unique_id()
                        self.tasks.append(task)
                self.save_to_file()
                return True, len(imported_data)
            return False, 0
        except Exception as e:
            st.error(f"Error importing tasks: {str(e)}")
            return False, 0

# Initialize session state
if 'app' not in st.session_state:
    st.session_state.app = EnhancedToDoApp()

app = st.session_state.app

# Main header
st.markdown("<div class='main-header'>📝 To-Do Web App</div>", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Controls")
    page = st.radio("Select Page:", ["Dashboard", "Add Task", "View Tasks", "Statistics", "Settings"])

# Dashboard Page
if page == "Dashboard":
    st.header("📊 Dashboard")

    # Statistics
    stats = app.get_stats()
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.metric("Total Tasks", stats['total'])
    with col2:
        st.metric("Completed", stats['completed'])
    with col3:
        st.metric("Pending", stats['pending'])
    with col4:
        st.metric("⚠️ Overdue", stats['overdue'], delta=None if stats['overdue'] == 0 else f"-{stats['overdue']}")
    with col5:
        st.metric("Completion Rate", f"{stats['completion_rate']:.1f}%")

    # Progress bar
    if stats['total'] > 0:
        st.progress(stats['completion_rate'] / 100)

    st.divider()

    # Overdue tasks alert
    if stats['overdue'] > 0:
        st.error(f"⚠️ You have {stats['overdue']} overdue task(s)!")
        with st.expander("View Overdue Tasks"):
            overdue_tasks = app.get_overdue_tasks()
            for task in overdue_tasks:
                st.write(f"🔴 **{task['task']}** - Due: {task['date']}")

    # Quick view of recent tasks
    st.subheader("📌 Recent Tasks")
    recent_tasks = app.tasks[-5:] if app.tasks else []

    if recent_tasks:
        for task in reversed(recent_tasks):
            status_icon = "✅" if task['completed'] else "⏳"
            priority_color = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}
            priority_icon = priority_color.get(task['priority'], "🟡")

            col1, col2, col3, col4 = st.columns([3, 1, 1, 1])
            with col1:
                st.write(f"{status_icon} **{task['task']}** - {priority_icon} {task['priority']}")
            with col2:
                st.write(f"📅 {task['date']}" if task['date'] else "No date")
            with col3:
                st.write(f"🏷️ {task['category']}")
            with col4:
                if st.button("Toggle", key=f"dashboard_toggle_{task['id']}"):
                    app.mark_complete(task['id'])
                    st.rerun()
    else:
        st.info("No tasks yet. Create one to get started! 🚀")

# Add Task Page
elif page == "Add Task":
    st.header("➕ Add New Task")

    with st.form("add_task_form"):
        col1, col2 = st.columns(2)

        with col1:
            task_name = st.text_input("Task Name *", placeholder="Enter your task")
            date = st.date_input("Due Date (Optional)", value=None)
            category = st.selectbox("Category", ["General", "Work", "Personal", "Shopping", "Health", "Other"])

        with col2:
            time = st.time_input("Due Time (Optional)", value=None)
            priority = st.selectbox("Priority", ["Low", "Medium", "High"])
            description = st.text_area("Description (Optional)", placeholder="Add more details about your task")

        if st.form_submit_button("➕ Add Task", use_container_width=True):
            if task_name.strip():
                date_str = str(date) if date else None
                time_str = str(time) if time else None
                app.add_task(task_name, date_str, time_str, category, priority, description)
                st.success(f"✅ Task '{task_name}' added successfully!")
                st.rerun()
            else:
                st.error("❌ Task name cannot be empty!")

# View Tasks Page
elif page == "View Tasks":
    st.header("📋 View Tasks")

    # Search and sort controls
    col1, col2 = st.columns([3, 1])
    with col1:
        search_query = st.text_input("🔍 Search tasks", placeholder="Search by task name, description, or category...")
    with col2:
        sort_option = st.selectbox("Sort by", ["Date", "Priority", "Category", "Created"])

    st.divider()

    tab1, tab2, tab3, tab4, tab5 = st.tabs(["All Tasks", "Pending", "Completed", "Overdue", "By Category"])

    # Get filtered tasks
    if search_query:
        display_tasks = app.search_tasks(search_query)
    else:
        display_tasks = app.tasks

    # Sort tasks
    sort_mapping = {"Date": "date", "Priority": "priority", "Category": "category", "Created": "created"}
    display_tasks = app.sort_tasks(display_tasks, sort_mapping[sort_option])

    # All Tasks
    with tab1:
        st.subheader("All Tasks")
        if display_tasks:
            for task in display_tasks:
                status_icon = "✅" if task['completed'] else "⏳"
                priority_color = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}
                priority_icon = priority_color.get(task['priority'], "🟡")

                with st.container(border=True):
                    col1, col2, col3, col4 = st.columns([3, 1, 1, 1])

                    with col1:
                        st.markdown(f"### {status_icon} {task['task']}")
                        if task['description']:
                            st.write(f"📝 {task['description']}")
                        info_col1, info_col2, info_col3, info_col4 = st.columns(4)
                        with info_col1:
                            st.caption(f"📅 {task['date']}" if task['date'] else "No date")
                        with info_col2:
                            st.caption(f"🕐 {task['time']}" if task['time'] else "No time")
                        with info_col3:
                            st.caption(f"🏷️ {task['category']}")
                        with info_col4:
                            st.caption(f"{priority_icon} {task['priority']}")

                    with col2:
                        if st.button("✔️ Toggle", key=f"all_toggle_{task['id']}", use_container_width=True):
                            app.mark_complete(task['id'])
                            st.rerun()

                    with col3:
                        if st.button("✏️ Edit", key=f"all_edit_{task['id']}", use_container_width=True):
                            st.session_state[f'edit_task_{task["id"]}'] = True
                            st.rerun()

                    with col4:
                        if st.button("🗑️ Delete", key=f"all_delete_{task['id']}", use_container_width=True):
                            if st.session_state.get(f'confirm_delete_{task["id"]}', False):
                                app.delete_task(task['id'])
                                st.session_state[f'confirm_delete_{task["id"]}'] = False
                                st.success("Task deleted!")
                                st.rerun()
                            else:
                                st.session_state[f'confirm_delete_{task["id"]}'] = True
                                st.warning("Click again to confirm deletion")

                    # Edit form (shows when edit button is clicked)
                    if st.session_state.get(f'edit_task_{task["id"]}', False):
                        with st.form(f"edit_form_{task['id']}"):
                            st.subheader("Edit Task")
                            edit_col1, edit_col2 = st.columns(2)

                            with edit_col1:
                                new_task_name = st.text_input("Task Name", value=task['task'])
                                new_date = st.date_input("Due Date", value=datetime.strptime(task['date'], "%Y-%m-%d").date() if task['date'] else None)
                                new_category = st.selectbox("Category", ["General", "Work", "Personal", "Shopping", "Health", "Other"],
                                                          index=["General", "Work", "Personal", "Shopping", "Health", "Other"].index(task.get('category', 'General')))

                            with edit_col2:
                                new_time = st.time_input("Due Time", value=datetime.strptime(task['time'], "%H:%M:%S").time() if task.get('time') else None)
                                new_priority = st.selectbox("Priority", ["Low", "Medium", "High"],
                                                          index=["Low", "Medium", "High"].index(task.get('priority', 'Medium')))
                                new_description = st.text_area("Description", value=task.get('description', ''))

                            submit_col1, submit_col2 = st.columns(2)
                            with submit_col1:
                                if st.form_submit_button("💾 Save Changes", use_container_width=True):
                                    app.edit_task(task['id'], new_task_name, str(new_date) if new_date else None,
                                                str(new_time) if new_time else None, new_category, new_priority, new_description)
                                    st.session_state[f'edit_task_{task["id"]}'] = False
                                    st.success("Task updated!")
                                    st.rerun()
                            with submit_col2:
                                if st.form_submit_button("❌ Cancel", use_container_width=True):
                                    st.session_state[f'edit_task_{task["id"]}'] = False
                                    st.rerun()
        else:
            st.info("No tasks found matching your search." if search_query else "No tasks available. Create one to get started! 🚀")

    # Pending Tasks
    with tab2:
        st.subheader("Pending Tasks")
        pending = [t for t in display_tasks if not t['completed']]
        if pending:
            for task in pending:
                priority_color = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}
                priority_icon = priority_color.get(task['priority'], "🟡")

                with st.container(border=True):
                    col1, col2, col3 = st.columns([3, 1, 1])

                    with col1:
                        st.markdown(f"### ⏳ {task['task']}")
                        if task['description']:
                            st.write(f"📝 {task['description']}")
                        st.caption(f"📅 {task['date']} | 🕐 {task['time']} | 🏷️ {task['category']} | {priority_icon} {task['priority']}")

                    with col2:
                        if st.button("✔️ Complete", key=f"pending_toggle_{task['id']}", use_container_width=True):
                            app.mark_complete(task['id'])
                            st.rerun()

                    with col3:
                        if st.button("🗑️ Delete", key=f"pending_delete_{task['id']}", use_container_width=True):
                            app.delete_task(task['id'])
                            st.rerun()
        else:
            st.success("🎉 No pending tasks! You're all caught up!")

    # Completed Tasks
    with tab3:
        st.subheader("Completed Tasks")
        completed = [t for t in display_tasks if t['completed']]
        if completed:
            for task in completed:
                with st.container(border=True):
                    col1, col2 = st.columns([4, 1])

                    with col1:
                        st.markdown(f"### ✅ {task['task']}")
                        st.caption(f"📅 {task['date']} | 🕐 {task['time']} | 🏷️ {task['category']}")
                        if task.get('completed_at'):
                            st.caption(f"✓ Completed: {task['completed_at']}")

                    with col2:
                        if st.button("🗑️ Delete", key=f"completed_delete_{task['id']}", use_container_width=True):
                            app.delete_task(task['id'])
                            st.rerun()
        else:
            st.info("No completed tasks yet.")

    # Overdue Tasks
    with tab4:
        st.subheader("⚠️ Overdue Tasks")
        overdue = app.get_overdue_tasks()
        if overdue:
            st.warning(f"You have {len(overdue)} overdue task(s)")
            for task in overdue:
                # Calculate days overdue
                try:
                    task_date = datetime.strptime(task['date'], "%Y-%m-%d").date()
                    days_overdue = (datetime.now().date() - task_date).days
                except:
                    days_overdue = 0

                with st.container(border=True):
                    col1, col2, col3 = st.columns([3, 1, 1])

                    with col1:
                        st.markdown(f"### 🔴 {task['task']}")
                        if task['description']:
                            st.write(f"📝 {task['description']}")
                        st.caption(f"📅 Due: {task['date']} | ⚠️ {days_overdue} day(s) overdue")

                    with col2:
                        if st.button("✔️ Complete", key=f"overdue_toggle_{task['id']}", use_container_width=True):
                            app.mark_complete(task['id'])
                            st.rerun()

                    with col3:
                        if st.button("🗑️ Delete", key=f"overdue_delete_{task['id']}", use_container_width=True):
                            app.delete_task(task['id'])
                            st.rerun()
        else:
            st.success("🎉 No overdue tasks!")

    # By Category
    with tab5:
        st.subheader("Filter by Category")
        categories = list(set(task['category'] for task in app.tasks)) if app.tasks else []
        selected_category = st.selectbox("Select Category:", categories if categories else ["No categories"])

        if categories and selected_category != "No categories":
            category_tasks = app.get_tasks_by_category(selected_category)
            if category_tasks:
                for task in category_tasks:
                    status_icon = "✅" if task['completed'] else "⏳"
                    with st.container(border=True):
                        col1, col2, col3 = st.columns([3, 1, 1])

                        with col1:
                            st.markdown(f"### {status_icon} {task['task']}")

                        with col2:
                            if st.button("Toggle", key=f"cat_toggle_{task['id']}", use_container_width=True):
                                app.mark_complete(task['id'])
                                st.rerun()

                        with col3:
                            if st.button("Delete", key=f"cat_delete_{task['id']}", use_container_width=True):
                                app.delete_task(task['id'])
                                st.rerun()
            else:
                st.info(f"No tasks in '{selected_category}' category.")

# Statistics Page
elif page == "Statistics":
    st.header("📈 Statistics & Analytics")

    col1, col2, col3, col4 = st.columns(4)
    stats = app.get_stats()

    with col1:
        st.metric("Total Tasks", stats['total'])
    with col2:
        st.metric("Completed", stats['completed'])
    with col3:
        st.metric("Pending", stats['pending'])
    with col4:
        st.metric("Completion Rate", f"{stats['completion_rate']:.1f}%")

    st.divider()

    # Category breakdown
    if app.tasks:
        st.subheader("📊 Tasks by Category")
        categories = {}
        for task in app.tasks:
            cat = task['category']
            categories[cat] = categories.get(cat, 0) + 1

        st.bar_chart(categories)

        st.subheader("🎯 Priority Distribution")
        priorities = {}
        for task in app.tasks:
            pri = task['priority']
            priorities[pri] = priorities.get(pri, 0) + 1

        st.bar_chart(priorities)

        st.subheader("📅 Task Timeline")
        dates = {}
        for task in app.tasks:
            if task['date']:
                dates[task['date']] = dates.get(task['date'], 0) + 1

        if dates:
            st.line_chart(dates)
        else:
            st.info("No date information available.")
    else:
        st.info("No tasks to analyze.")

# Settings Page
elif page == "Settings":
    st.header("⚙️ Settings")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📂 Data Management")

        # Export
        if st.button("📥 Export Tasks (JSON)", use_container_width=True):
            st.download_button(
                label="Download Tasks",
                data=json.dumps(app.tasks, indent=4),
                file_name="tasks_backup.json",
                mime="application/json",
                use_container_width=True
            )

        # Import
        st.subheader("📤 Import Tasks")
        uploaded_file = st.file_uploader("Upload JSON file", type=['json'])
        if uploaded_file is not None:
            try:
                imported_data = json.load(uploaded_file)
                success, count = app.import_tasks(imported_data)
                if success:
                    st.success(f"✅ Successfully imported {count} task(s)!")
                    st.rerun()
                else:
                    st.error("❌ Failed to import tasks. Invalid format.")
            except Exception as e:
                st.error(f"❌ Error importing file: {str(e)}")

        # Backup info
        st.subheader("💾 Backups")
        if os.path.exists(app.backup_dir):
            backups = [f for f in os.listdir(app.backup_dir) if f.startswith('tasks_backup_')]
            st.info(f"📁 {len(backups)} backup(s) available in '{app.backup_dir}' folder")

        # Clear all tasks
        st.subheader("⚠️ Danger Zone")
        if 'confirm_clear_all' not in st.session_state:
            st.session_state.confirm_clear_all = False

        if st.button("🗑️ Clear All Tasks", use_container_width=True, type="secondary"):
            st.session_state.confirm_clear_all = True

        if st.session_state.confirm_clear_all:
            st.warning("⚠️ This action cannot be undone. All tasks will be deleted.")
            col_a, col_b = st.columns(2)
            with col_a:
                if st.button("✅ Yes, Delete All", use_container_width=True, type="primary"):
                    app.tasks = []
                    app.save_to_file()
                    st.session_state.confirm_clear_all = False
                    st.success("All tasks cleared!")
                    st.rerun()
            with col_b:
                if st.button("❌ Cancel", use_container_width=True):
                    st.session_state.confirm_clear_all = False
                    st.rerun()

    with col2:
        st.subheader("📝 App Information")
        st.info("""
        **To-Do Web App - Enhanced**
        
        A modern task management application built with Streamlit.
        
        **Features:**
        - ✅ Add, edit, delete, and complete tasks
        - 🏷️ Organize by category
        - 🎯 Set priority levels
        - 📅 Schedule with dates and times
        - 🔍 Search and filter tasks
        - ⚠️ Overdue task tracking
        - 📊 Track statistics and analytics
        - 💾 Auto-save with backups
        - 📥 Import/Export JSON data
        
        **Reliability Features:**
        - 🔒 Automatic backups (last 5 kept)
        - ✓ Data validation
        - 🛡️ Error handling
        - 🆔 Proper ID management
        """)

        st.subheader("📊 Database Info")
        st.write(f"**Data File:** {app.data_file}")
        st.write(f"**Backup Folder:** {app.backup_dir}")
        if os.path.exists(app.data_file):
            file_size = os.path.getsize(app.data_file)
            st.write(f"**File Size:** {file_size} bytes")
            modified_time = datetime.fromtimestamp(os.path.getmtime(app.data_file))
            st.write(f"**Last Modified:** {modified_time.strftime('%Y-%m-%d %H:%M:%S')}")

# Footer
st.divider()
st.markdown("""
    <div style='text-align: center; color: #888; margin-top: 2em;'>
        <p>Made with ❤️ using Streamlit By Krish Savani | Last updated: {}</p>
    </div>
    """.format(datetime.now().strftime("%Y-%m-%d %H:%M")), unsafe_allow_html=True)

