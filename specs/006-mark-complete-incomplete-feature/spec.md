# Feature Specification: Toggle Task Status

## 1. Introduction

This document outlines the specifications for the "Toggle Task Status" feature in the Todo In-Memory Console App. This feature will allow users to change a task's status between complete and incomplete.

## 2. Feature Description

The user can mark a task as either complete or incomplete. This functionality will act as a toggle: if a task is currently complete, it will be marked incomplete, and vice versa. The timestamp of the status change will be updated, and the user will receive visual confirmation of the status change.

## 3. Functional Requirements

- **FR1: Toggle Status by ID:** The system MUST allow the user to toggle the completion status (complete/incomplete) of a task by providing its unique ID.
- **FR2: Update Status Timestamp:** When a task's status is toggled, its internal timestamp reflecting the last status change MUST be updated.
- **FR3: Visual Confirmation:** After successfully toggling a task's status, the system MUST provide visual confirmation of the new status to the user.
- **FR4: Handle Invalid ID:** If the user provides an ID that does not correspond to an existing task, the system MUST display an error message (e.g., "Task with ID [ID] not found.").

## 4. User Interaction Flow

1. User enters the command to toggle a task's status with a task ID (e.g., `todo toggle 7`).
2. The system retrieves the task with the specified ID.
3. If the task's current status is 'complete', the system changes it to 'incomplete'.
4. If the task's current status is 'incomplete', the system changes it to 'complete'.
5. The system updates the task's status change timestamp.
6. The system displays a confirmation message showing the task's ID and its new status (e.g., "Task 7 status changed to Complete.").

## 5. Edge Cases

- **EC1: Invalid Task ID:** The user provides an ID for a task that does not exist. The system should display an error message and not attempt to toggle.
- **EC2: Already in Desired State:** If the user tries to mark an already complete task as complete (or incomplete as incomplete), the system should still perform the toggle operation to change its state.

## 6. Success Criteria

- **SC1:** A user can successfully change a task's status between complete and incomplete.
- **SC2:** The system correctly updates the status change timestamp for the modified task.
- **SC3:** The user receives immediate and clear visual feedback about the task's new status.
- **SC4:** The system handles invalid task IDs gracefully, preventing errors and informing the user.
- **SC5:** The toggle functionality works correctly regardless of the task's initial state (e.g., toggling an already complete task still results in a status change to incomplete).
