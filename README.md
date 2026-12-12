# WorkTrack: Employee Task and Productivity Manager

## About the project

WorkTrack is a beginner-friendly Python application for organizing work tasks and reviewing task progress. It uses fictional sample records and summarizes task activity. It does not rank employees.

## Project features

- Add, view, update, search, and delete tasks
- Mark a task as completed
- Save task records in a CSV file
- Check the total, completed, and pending task counts
- Calculate the task completion rate
- Show which category has the most tasks
- Create and save charts

## Task details

Each task record contains:

| Field | Meaning |
|---|---|
| Task ID | A number assigned to the task |
| Title | Short task name |
| Description | Extra details; may be blank |
| Category | Projects, Meetings, Administration, Customer Support, or Other |
| Priority | High, Medium, or Low |
| Due date | Date in DD-MM-YYYY format |
| Status | Pending or Completed |
| Completion date | Date completed; blank while pending |

A new task starts with the status **Pending**. When a task is marked completed, WorkTrack records its completion date.

## Requirements

- Python 3
- Pandas
- Matplotlib

Install Pandas and Matplotlib from the project folder using a terminal:

```text
python -m pip install pandas matplotlib
```

## How to run

1. Open a terminal in the project folder.
2. Install the required packages using the command above.
3. Start the program:

   ```text
   python main.py
   ```

4. Choose an option from the numbered menu. Choose **8** to exit.

## Productivity summary and charts

Choose menu option **7** to view the summary. WorkTrack shows the total number of tasks, completed tasks,
pending tasks, completion rate, and category with the most tasks.

It saves these charts in `evidence/charts/`:

- `task_status_pie.png` — shows tasks by status.
- `tasks_by_category.png` — shows the number of tasks in each category.

The charts are created when option 7 is selected.

## Testing

The program can be checked with normal and incorrect inputs, such as:

- Entering a valid task and searching for it
- Entering an invalid menu choice
- Leaving the task title blank
- Entering an invalid category or priority choice
- Entering a date that is not valid in DD-MM-YYYY format
- Searching for a task ID that does not exist

WorkTrack displays messages for invalid input and common file problems, such as a missing task file.

## Project files

- `main.py` — the application code
- `DATA/tasks.csv` — sample task records and saved tasks
- `report.md` — the short project report
- `evidence/screenshots/` — screenshots or output evidence
- `evidence/charts/` — charts created by the program
- `README.md` — project information and run instructions

## Conclusion

This project uses Python functions, loops, lists, dictionaries, CSV file handling, input validation, Pandas, and Matplotlib.
It helped me practise building a small program that manages records and presents simple productivity information.
