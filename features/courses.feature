Feature: Course management
  As a student
  I want to keep my courses in one place
  So that every task can be grouped by the course it belongs to

  Scenario: Add a course
    Given the course list is empty
    When I add a course named "Software Engineering" with code "CS301"
    Then the course appears in my course list
    And the course has a generated id

  Scenario: Reject a duplicate course name
    Given I have a course named "Databases"
    When I add another course named "Databases"
    Then the API responds with status 409
