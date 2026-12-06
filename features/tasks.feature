Feature: Task management
  As a student
  I want to record assignments and exams with due dates
  So that I know what to work on and when it is due

  Scenario: Add an assignment to a course
    Given I have a course named "Databases"
    When I add an assignment titled "Normalisation essay" due on "2026-12-10" with 3 hours of effort
    Then the task is stored with type "assignment"
    And the task is open

  Scenario: Track progress by completing a task
    Given I have a course named "Databases"
    And I have an open task titled "Normalisation essay"
    When I mark the task as completed
    Then the task is reported as completed

  Scenario: Reject a task for an unknown course
    Given no course exists with id 999
    When I add a task for course 999
    Then the API responds with status 404
