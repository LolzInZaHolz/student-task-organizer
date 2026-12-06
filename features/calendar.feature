Feature: Weekly calendar
  As a student
  I want to see my week at a glance
  So that I can plan the effort each day needs

  Scenario: Show a task on its due day
    Given I have a course named "Databases"
    And I have a task due on "2026-12-09" with 3 hours of effort
    When I open the week starting "2026-12-07"
    Then the task appears on Wednesday
    And the week needs 3 hours of effort

  Scenario: Any day normalises to the Monday of its week
    Given I have no tasks
    When I open the week starting "2026-12-10"
    Then the week starts on "2026-12-07"
