# To-Do Web App

A modern, feature-rich task management application built with **Streamlit**. Manage your tasks efficiently with an intuitive web interface, advanced filtering, and automatic backups.

## 🎯 Features

### Task Management
- ✅ **Add Tasks** - Create new tasks with detailed information
- ✏️ **Edit Tasks** - Modify task details anytime
- 🗑️ **Delete Tasks** - Remove completed or unwanted tasks
- ✔️ **Mark Complete** - Toggle task completion status

### Organization & Filtering
- 🏷️ **Categories** - Organize tasks by General, Work, Personal, Shopping, Health, or Other
- 🎯 **Priority Levels** - Set task importance (Low, Medium, High)
- 🔍 **Search Functionality** - Find tasks by name, description, or category
- 📅 **Date & Time Scheduling** - Set due dates and times for tasks

### Advanced Features
- 📊 **Dashboard** - View task statistics and recent tasks at a glance
- ⚠️ **Overdue Tracking** - Get alerts for overdue tasks with days overdue calculation
- 📈 **Analytics** - View statistics by category, priority, and timeline
- 💾 **Auto-Backup** - Automatic backups stored (last 5 kept)
- 📥 **Import/Export** - Backup and restore tasks via JSON
- 🔐 **Data Validation** - Robust error handling and data integrity

### Reliability Features
- 🔒 **Automatic Backups** - Keeps last 5 backups automatically
- ✓ **Data Validation** - Validates all task data before saving
- 🛡️ **Error Handling** - Comprehensive exception handling
- 🆔 **Proper ID Management** - Unique IDs for all tasks
- 💾 **Persistent Storage** - JSON file-based storage with recovery

## 📋 Task Tabs

1. **All Tasks** - View, edit, toggle, and delete all tasks
2. **Pending** - Focus on incomplete tasks
3. **Completed** - View finished tasks
4. **Overdue** - Track tasks past their due date
5. **By Category** - Filter tasks by specific categories

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/To-Do-Web App.git
   cd To-Do-Web App
   ```

2. **Install dependencies**
   ```bash
   pip install streamlit
   ```

3. **Run the application**
   ```bash
   streamlit run "To-Do Web App.py"
   ```

4. **Access the app**
   - Open your browser and navigate to `http://localhost:8501`

## 📁 Project Structure

```
To-Do-Web App/
├── To-Do Web App.py          # Main Streamlit application
├── tasks_data.json           # Task storage (auto-created)
├── backups/                  # Automatic backup folder
├── README.md                 # This file
└── requirements.txt          # Python dependencies
```

## 🎨 User Interface

### Dashboard
- Quick overview of task statistics
- Visual progress bar
- Recent tasks list
- Overdue task alerts

### Add Task Page
- Form to create new tasks
- Set due date, time, category, and priority
- Add detailed descriptions

### View Tasks Page
- Multiple tabs for different views
- Search functionality
- Sort by date, priority, category, or creation time
- Quick action buttons (toggle, edit, delete)

### Statistics Page
- Visual charts showing task distribution
- Category breakdown
- Priority distribution
- Task timeline

### Settings Page
- Export tasks to JSON backup
- Import tasks from JSON file
- View backup information
- Clear all tasks (with confirmation)

## 📊 Statistics Available

- **Total Tasks** - Count of all tasks
- **Completed** - Count of finished tasks
- **Pending** - Count of incomplete tasks
- **Overdue** - Count of tasks past due date
- **Completion Rate** - Percentage of completed tasks

## 💾 Data Storage

- Tasks are stored in `tasks_data.json`
- Automatic backups created in `backups/` folder
- Last 5 backups are kept
- Corrupted files are detected and reported

## 🔧 Usage Examples

### Adding a Task
1. Go to "Add Task" page
2. Enter task name (required)
3. Set due date and time (optional)
4. Choose category and priority
5. Add description (optional)
6. Click "Add Task"

### Managing Tasks
- **Toggle Completion**: Click "✔️ Toggle" button
- **Edit Task**: Click "✏️ Edit" button and modify details
- **Delete Task**: Click "🗑️ Delete" button (click again to confirm)
- **Search**: Use search box to find tasks
- **Filter**: Sort by date, priority, category, or creation time

### Viewing Analytics
1. Go to "Statistics" page
2. View metrics at the top
3. Check category breakdown chart
4. Review priority distribution
5. Analyze task timeline

## 🐛 Troubleshooting

### Tasks Not Saving
- Check if `tasks_data.json` file exists and is writable
- Verify disk space availability
- Check browser console for errors

### Import Not Working
- Ensure JSON file is properly formatted
- Verify all tasks have required fields (id, task, completed)
- Check file encoding is UTF-8

### Performance Issues
- Large number of tasks may slow down sorting
- Consider archiving completed tasks periodically
- Clear browser cache if UI feels slow

## 📝 Notes

- Tasks are stored locally in JSON format
- No internet connection needed after initial setup
- Data persists between sessions
- Automatic backups prevent data loss

## 🔮 Future Enhancements

Potential features for future versions:
- User authentication and cloud sync
- Multiple user support
- Recurring tasks
- Task reminders
- Collaboration features
- Dark mode
- Mobile app version

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

Created by **Krish Savani**

## 🙏 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📞 Support

For issues or questions, please open an issue on GitHub.

---

Made with ❤️ using Streamlit

