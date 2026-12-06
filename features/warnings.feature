Feature: Deadline warnings
  As a student
  I want the app to flag risky weeks
  So that I can move work before it becomes a problem

  Scenario: Two exams on the same day clash
    Given I have a course named "Databases"
    And I have two exams due on "2026-12-10"
    When I load the warnings
    Then I see one exam clash warning for "2026-12-10"

  Scenario: Four deadlines in two days is an overload
    Given I have a course named "Databases"
    And I have four assignments due on "2026-12-10" and "2026-12-11"
    When I load the warnings
    Then I see one overload warning

  Scenario: Completed work does not raise warnings
    Given I have a course named "Databases"
    And I have two exams due on "2026-12-10"
    And the first exam is completed
    When I load the warnings
    Then there are no warnings
