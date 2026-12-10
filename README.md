# WorkTrack: Employee Task and Productivity Manager

## Project plan

### Purpose
WorkTrack is a beginner-friendly Python application for organizing work tasks and reviewing task progress. It can be used for personal work tracking or a small team with fictional sample records. It summarizes task activity and does not rank employees.

### Planned features
- Add, view, update, delete, and search tasks.
- Mark tasks as pending or completed.
- Save task records in a CSV file.
- Show productivity summaries and labelled charts.

### Task fields

| Field | Description | Example |
|---|---|---|
| Task ID | Unique number created by the app | 1 |
| Title | Short name for the task | Prepare weekly report |
| Description | Extra details; may be left empty | Collect team updates |
| Category | Type of work | Projects |
| Priority | High, Medium, or Low | High |
| Due date | Deadline in DD-MM-YYYY format | 15-12-2026 |
| Status | Pending or Completed | Pending |
| Completion date | Date completed; blank while pending | 16-12-2026 |

### Categories and priority rules
Categories: Projects, Meetings, Administration, Customer Support, and Other.

The user chooses priority based on urgency and importance: High means urgent or important, Medium means regular, and Low means it can wait. A new task starts as Pending. When marked Completed, the app records the completion date.

### Menu plan
1. Add a task
2. View all tasks
3. Search tasks
4. Update a task
5. Mark a task completed
6. Delete a task
7. View productivity summary and charts
8. Exit

### Task flow
The user selects a numbered menu option. WorkTrack asks for the needed information, checks inputs such as category and date, saves changes to the CSV file, and displays a result message.

### Planned analysis and outputs
The app will summarize pending and completed tasks, show the number of tasks in each category, and create labelled charts: a pie chart for categories, a bar chart for task status, and a line chart for completions over time.

### Technologies
Python, CSV, Pandas, and Matplotlib. The program will use beginner-level concepts such as functions, loops, lists, dictionaries, and input validation.
