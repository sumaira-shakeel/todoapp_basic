#!/usr/bin/env python3
"""
Test script to verify the todo application functionality without interactive input.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo.services import TodoService
from todo.models import Task


def test_todo_functionality():
    print("Testing Todo Application functionality...\n")

    # Initialize service
    service = TodoService()

    # Test 1: Add tasks
    print("1. Testing add_task functionality:")
    task1 = service.add_task("Buy groceries")
    task2 = service.add_task("Walk the dog")
    task3 = service.add_task("Finish report")

    if task1 and task2 and task3:
        print(f"   [OK] Added task: {task1}")
        print(f"   [OK] Added task: {task2}")
        print(f"   [OK] Added task: {task3}")
    else:
        print("   [ERROR] Failed to add tasks")
        return False

    # Test 2: View all tasks
    print("\n2. Testing get_all_tasks functionality:")
    tasks = service.get_all_tasks()
    print(f"   Found {len(tasks)} tasks:")
    for task in tasks:
        print(f"   - {task}")

    # Test 3: Mark task as completed
    print("\n3. Testing mark_task_completed functionality:")
    success = service.mark_task_completed(task1.id)
    if success:
        print(f"   [OK] Task {task1.id} marked as completed")
        print(f"   Updated task: {task1}")
    else:
        print(f"   [ERROR] Failed to mark task {task1.id} as completed")
        return False

    # Test 4: Update task
    print("\n4. Testing update_task functionality:")
    success = service.update_task(task2.id, "Walk the cat")
    if success:
        updated_task = service.get_task_by_id(task2.id)
        print(f"   [OK] Task {task2.id} updated to: {updated_task.description}")
    else:
        print(f"   [ERROR] Failed to update task {task2.id}")
        return False

    # Test 5: Delete task
    print("\n5. Testing delete_task functionality:")
    success = service.delete_task(task3.id)
    if success:
        print(f"   [OK] Task {task3.id} deleted successfully")
    else:
        print(f"   [ERROR] Failed to delete task {task3.id}")
        return False

    # Verify deletion
    remaining_tasks = service.get_all_tasks()
    print(f"   Remaining tasks after deletion: {len(remaining_tasks)}")
    for task in remaining_tasks:
        print(f"   - {task}")

    # Test 6: Error handling
    print("\n6. Testing error handling:")

    # Try to update a non-existent task
    success = service.update_task(999, "Non-existent task")
    if not success:
        print("   [OK] Correctly handled update for non-existent task")
    else:
        print("   [ERROR] Failed to handle update for non-existent task")
        return False

    # Try to delete a non-existent task
    success = service.delete_task(999)
    if not success:
        print("   [OK] Correctly handled deletion of non-existent task")
    else:
        print("   [ERROR] Failed to handle deletion of non-existent task")
        return False

    # Try to mark a non-existent task as completed
    success = service.mark_task_completed(999)
    if not success:
        print("   [OK] Correctly handled marking non-existent task as completed")
    else:
        print("   [ERROR] Failed to handle marking non-existent task as completed")
        return False

    # Try to add an empty task
    empty_task = service.add_task("")
    if empty_task is None:
        print("   [OK] Correctly handled empty task description")
    else:
        print("   [ERROR] Failed to handle empty task description")
        return False

    print("\n[SUCCESS] All tests passed! The Todo application is working correctly.")
    return True


if __name__ == "__main__":
    success = test_todo_functionality()
    if not success:
        print("\n[ERROR] Some tests failed.")
        sys.exit(1)
    else:
        print("\n[SUCCESS] All functionality tests passed.")