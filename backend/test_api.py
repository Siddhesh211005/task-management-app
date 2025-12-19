"""
Simplified API Testing Script for Task Management Backend
"""

import requests
import json
import sys

BASE_URL = "http://127.0.0.1:8000"

def main():
    print("="*70)
    print(" TASK MANAGEMENT API - COMPREHENSIVE TEST SUITE")
    print("="*70)
    
    results = []
    
    # Test 1: User Registration
    print("\n[1/7] Testing User Registration...")
    try:
        response = requests.post(
            f"{BASE_URL}/api/users/register/",
            json={
                "username": "testuser123",
                "email": "testuser123@example.com",
                "password": "TestPass123!",
                "password2": "TestPass123!"
            }
        )
        if response.status_code == 201:
            print("✅ PASSED - User registered successfully")
            results.append(("User Registration", True))
        elif response.status_code == 400 and "username" in response.text:
            print("✅ PASSED - User already exists (expected)")
            results.append(("User Registration", True))
        else:
            print(f"❌ FAILED - Status: {response.status_code}")
            results.append(("User Registration", False))
    except Exception as e:
        print(f"❌ FAILED - Error: {e}")
        results.append(("User Registration", False))
    
    # Test 2: User Login
    print("\n[2/7] Testing User Login...")
    try:
        response = requests.post(
            f"{BASE_URL}/api/users/login/",
            json={
                "username": "testuser123",
                "password": "TestPass123!"
            }
        )
        if response.status_code == 200:
            data = response.json()
            access_token = data.get('access')
            print("✅ PASSED - Login successful, JWT token received")
            results.append(("User Login", True))
        else:
            print(f"❌ FAILED - Status: {response.status_code}")
            results.append(("User Login", False))
            access_token = None
    except Exception as e:
        print(f"❌ FAILED - Error: {e}")
        results.append(("User Login", False))
        access_token = None
    
    if not access_token:
        print("\n⚠️  Cannot continue - Login failed")
        sys.exit(1)
    
    # Test 3: Unauthorized Access
    print("\n[3/7] Testing Unauthorized Access...")
    try:
        response = requests.get(f"{BASE_URL}/api/tasks/")
        if response.status_code == 401:
            print("✅ PASSED - Unauthorized access blocked")
            results.append(("Unauthorized Access Protection", True))
        else:
            print(f"❌ FAILED - Expected 401, got {response.status_code}")
            results.append(("Unauthorized Access Protection", False))
    except Exception as e:
        print(f"❌ FAILED - Error: {e}")
        results.append(("Unauthorized Access Protection", False))
    
    # Test 4: Create Task
    print("\n[4/7] Testing Task Creation...")
    try:
        response = requests.post(
            f"{BASE_URL}/api/tasks/",
            headers={"Authorization": f"Bearer {access_token}"},
            json={
                "title": "Test Task from API",
                "description": "This is a test task",
                "status": "Pending"
            }
        )
        if response.status_code == 201:
            task_data = response.json()
            task_id = task_data.get('id')
            print(f"✅ PASSED - Task created with ID: {task_id}")
            results.append(("Task Creation", True))
        else:
            print(f"❌ FAILED - Status: {response.status_code}")
            results.append(("Task Creation", False))
            task_id = None
    except Exception as e:
        print(f"❌ FAILED - Error: {e}")
        results.append(("Task Creation", False))
        task_id = None
    
    # Test 5: List Tasks
    print("\n[5/7] Testing List Tasks...")
    try:
        response = requests.get(
            f"{BASE_URL}/api/tasks/",
            headers={"Authorization": f"Bearer {access_token}"}
        )
        if response.status_code == 200:
            tasks = response.json()
            print(f"✅ PASSED - Retrieved {len(tasks)} tasks")
            results.append(("List Tasks", True))
        else:
            print(f"❌ FAILED - Status: {response.status_code}")
            results.append(("List Tasks", False))
    except Exception as e:
        print(f"❌ FAILED - Error: {e}")
        results.append(("List Tasks", False))
    
    # Test 6: Update Task
    if task_id:
        print("\n[6/7] Testing Task Update...")
        try:
            response = requests.put(
                f"{BASE_URL}/api/tasks/{task_id}/",
                headers={"Authorization": f"Bearer {access_token}"},
                json={
                    "title": "Updated Test Task",
                    "description": "Task has been updated",
                    "status": "In Progress"
                }
            )
            if response.status_code == 200:
                print("✅ PASSED - Task updated successfully")
                results.append(("Task Update", True))
            else:
                print(f"❌ FAILED - Status: {response.status_code}")
                results.append(("Task Update", False))
        except Exception as e:
            print(f"❌ FAILED - Error: {e}")
            results.append(("Task Update", False))
    
    # Test 7: Delete Task
    if task_id:
        print("\n[7/7] Testing Task Deletion...")
        try:
            response = requests.delete(
                f"{BASE_URL}/api/tasks/{task_id}/",
                headers={"Authorization": f"Bearer {access_token}"}
            )
            if response.status_code == 204:
                print("✅ PASSED - Task deleted successfully")
                results.append(("Task Deletion", True))
            else:
                print(f"❌ FAILED - Status: {response.status_code}")
                results.append(("Task Deletion", False))
        except Exception as e:
            print(f"❌ FAILED - Error: {e}")
            results.append(("Task Deletion", False))
    
    # Summary
    print("\n" + "="*70)
    print(" TEST SUMMARY")
    print("="*70)
    
    for test_name, passed in results:
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{test_name:<35} {status}")
    
    total = len(results)
    passed = sum(1 for _, p in results if p)
    print(f"\nTotal: {passed}/{total} tests passed")
    print("="*70)
    
    # Write to file
    with open("test_results.txt", "w", encoding="utf-8") as f:
        f.write("="*70 + "\n")
        f.write(" TASK MANAGEMENT API - TEST RESULTS\n")
        f.write("="*70 + "\n\n")
        for test_name, passed in results:
            status = "PASSED" if passed else "FAILED"
            f.write(f"{test_name:<35} {status}\n")
        f.write(f"\nTotal: {passed}/{total} tests passed\n")

if __name__ == "__main__":
    main()
