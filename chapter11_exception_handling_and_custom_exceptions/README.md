# Chapter 11: Exception Handling and Custom Exceptions

Programs from Chapter 11 of *Python Programming – From Fundamentals to Advanced Programming and Software Development* by Dr. Ritesh Kumar.

Run a program from inside this folder, for example:

```bash
python program_11_01_a_logical_error_the_program_runs_but_is_wrong.py
```



| No. | Program | File | Output | Note |
|---|---|---|---|---|
| 11.1 | A logical error: the program runs but is wrong | [`program_11_01_a_logical_error_the_program_runs_but_is_wrong.py`](program_11_01_a_logical_error_the_program_runs_but_is_wrong.py) | [output](outputs/output_11_01_result_of_the_faulty_average.txt) |  |
| 11.2 | An uncaught exception ends the program | [`program_11_02_an_uncaught_exception_ends_the_program.py`](program_11_02_an_uncaught_exception_ends_the_program.py) | [output](outputs/output_11_02_the_first_report_and_the_traceback.txt) |  |
| 11.3 | A special return value compared with an exception | [`program_11_03_a_special_return_value_compared_with_an_exceptio.py`](program_11_03_a_special_return_value_compared_with_an_exceptio.py) | [output](outputs/output_11_03_result_of_the_two_styles.txt) |  |
| 11.4 | Asking until valid marks are entered | [`program_11_04_asking_until_valid_marks_are_entered.py`](program_11_04_asking_until_valid_marks_are_entered.py) | [output](outputs/output_11_04_a_run_with_two_invalid_answers.txt) | needs keyboard input |
| 11.5 | A syntax error stops the whole file | [`program_11_05_a_syntax_error_stops_the_whole_file.py`](program_11_05_a_syntax_error_stops_the_whole_file.py) | [output](outputs/output_11_05_result_of_running_the_file.txt) || Intentionally contains a SyntaxError; do not treat it as a working program. |
| 11.6 | Indentation errors | [`program_11_06_indentation_errors.py`](program_11_06_indentation_errors.py) | [output](outputs/output_11_06_diagnoses_of_the_indentation_errors.txt) |  |
| 11.7 | Ten common runtime exceptions | [`program_11_07_ten_common_runtime_exceptions.py`](program_11_07_ten_common_runtime_exceptions.py) | [output](outputs/output_11_07_exception_class_and_message_for_each_operation.txt) |  |
| 11.8 | A misspelt name | [`program_11_08_a_misspelt_name.py`](program_11_08_a_misspelt_name.py) | [output](outputs/output_11_08_python_suggests_the_intended_name.txt) |  |
| 11.9 | Printing the top of the exception hierarchy | [`program_11_09_printing_the_top_of_the_exception_hierarchy.py`](program_11_09_printing_the_top_of_the_exception_hierarchy.py) | [output](outputs/output_11_09_the_top_two_levels_selected_classes.txt) |  |
| 11.10 | except Exception does not catch SystemExit | [`program_11_10_except_exception_does_not_catch_systemexit.py`](program_11_10_except_exception_does_not_catch_systemexit.py) | [output](outputs/output_11_10_result_of_the_baseexception_program.txt) |  |
| 11.11 | Catching LookupError and ArithmeticError | [`program_11_11_catching_lookuperror_and_arithmeticerror.py`](program_11_11_catching_lookuperror_and_arithmeticerror.py) | [output](outputs/output_11_11_result_of_the_family_program.txt) |  |
| 11.12 | OSError and its subclasses | [`program_11_12_oserror_and_its_subclasses.py`](program_11_12_oserror_and_its_subclasses.py) | [output](outputs/output_11_12_result_of_the_oserror_program.txt) |  |
| 11.13 | Exception classes and their ancestors | [`program_11_13_exception_classes_and_their_ancestors.py`](program_11_13_exception_classes_and_their_ancestors.py) | [output](outputs/output_11_13_result_of_the_inspection_program.txt) |  |
| 11.14 | Reporting several validation errors with an exception group | [`program_11_14_reporting_several_validation_errors_with_an_exce.py`](program_11_14_reporting_several_validation_errors_with_an_exce.py) | [output](outputs/output_11_14_result_of_the_exception_group_program.txt) |  |
| 11.15 | Splitting a bill with try and except | [`program_11_15_splitting_a_bill_with_try_and_except.py`](program_11_15_splitting_a_bill_with_try_and_except.py) | [output](outputs/output_11_15_three_runs_with_different_input.txt) | needs keyboard input |
| 11.16 | Information carried by an exception object | [`program_11_16_information_carried_by_an_exception_object.py`](program_11_16_information_carried_by_an_exception_object.py) | [output](outputs/output_11_16_result_of_the_exception_object_program.txt) |  |
| 11.17 | Code that runs only after success | [`program_11_17_code_that_runs_only_after_success.py`](program_11_17_code_that_runs_only_after_success.py) | [output](outputs/output_11_17_result_of_the_else_program.txt) |  |
| 11.18 | Clean-up that runs on every path | [`program_11_18_clean_up_that_runs_on_every_path.py`](program_11_18_clean_up_that_runs_on_every_path.py) | [output](outputs/output_11_18_result_of_the_finally_program.txt) |  |
| 11.19 | Tracing the four clauses | [`program_11_19_tracing_the_four_clauses.py`](program_11_19_tracing_the_four_clauses.py) | [output](outputs/output_11_19_the_three_execution_paths.txt) |  |
| 11.20 | An inner handler with a local default and an outer handler | [`program_11_20_an_inner_handler_with_a_local_default_and_an_out.py`](program_11_20_an_inner_handler_with_a_local_default_and_an_out.py) | [output](outputs/output_11_20_result_of_the_nested_program.txt) |  |
| 11.21 | An exception handled two levels above the failure | [`program_11_21_an_exception_handled_two_levels_above_the_failur.py`](program_11_21_an_exception_handled_two_levels_above_the_failur.py) | [output](outputs/output_11_21_result_of_the_propagation_program.txt) |  |
| 11.22 | The same failure without a handler | [`program_11_22_the_same_failure_without_a_handler.py`](program_11_22_the_same_failure_without_a_handler.py) | [output](outputs/output_11_22_the_traceback_shows_the_path_of_propagation.txt) |  |
| 11.23 | return in finally discards an exception | [`program_11_23_return_in_finally_discards_an_exception.py`](program_11_23_return_in_finally_discards_an_exception.py) | [output](outputs/output_11_23_the_error_disappears.txt) |  |
| 11.24 | Different responses to different errors | [`program_11_24_different_responses_to_different_errors.py`](program_11_24_different_responses_to_different_errors.py) | [output](outputs/output_11_24_four_runs_of_the_instalment_program.txt) | needs keyboard input |
| 11.25 | One handler for two exception types | [`program_11_25_one_handler_for_two_exception_types.py`](program_11_25_one_handler_for_two_exception_types.py) | [output](outputs/output_11_25_result_of_the_conversion_program.txt) |  |
| 11.26 | Handler order: general before specific is wrong | [`program_11_26_handler_order_general_before_specific_is_wrong.py`](program_11_26_handler_order_general_before_specific_is_wrong.py) | [output](outputs/output_11_26_result_of_the_handler_order_program.txt) |  |
| 11.27 | Processing a list and recording rejected entries | [`program_11_27_processing_a_list_and_recording_rejected_entries.py`](program_11_27_processing_a_list_and_recording_rejected_entries.py) | [output](outputs/output_11_27_valid_marks_and_a_report_of_rejected_rows.txt) |  |
| 11.28 | Limited attempts with for ... else | [`program_11_28_limited_attempts_with_for_else.py`](program_11_28_limited_attempts_with_for_else.py) | [output](outputs/output_11_28_two_runs_of_the_roll_number_program.txt) | needs keyboard input |
| 11.29 | A last-resort handler at the top level | [`program_11_29_a_last_resort_handler_at_the_top_level.py`](program_11_29_a_last_resort_handler_at_the_top_level.py) | [output](outputs/output_11_29_result_of_the_sgpa_program.txt) |  |
| 11.30 | Raising TypeError and ValueError for invalid arguments | [`program_11_30_raising_typeerror_and_valueerror_for_invalid_arg.py`](program_11_30_raising_typeerror_and_valueerror_for_invalid_arg.py) | [output](outputs/output_11_30_result_of_the_percentage_checker.txt) |  |
| 11.31 | raise with a class, an instance and a non-exception | [`program_11_31_raise_with_a_class_an_instance_and_a_non_excepti.py`](program_11_31_raise_with_a_class_an_instance_and_a_non_excepti.py) | [output](outputs/output_11_31_result_of_the_raise_forms_program.txt) |  |
| 11.32 | Handling an exception partly and re-raising it | [`program_11_32_handling_an_exception_partly_and_re_raising_it.py`](program_11_32_handling_an_exception_partly_and_re_raising_it.py) | [output](outputs/output_11_32_result_of_the_re_raise_program.txt) |  |
| 11.33 | The attributes of chained exceptions | [`program_11_33_the_attributes_of_chained_exceptions.py`](program_11_33_the_attributes_of_chained_exceptions.py) | [output](outputs/output_11_33_result_of_the_chaining_program.txt) |  |
| 11.34 | The traceback of an explicitly chained exception | [`program_11_34_the_traceback_of_an_explicitly_chained_exception.py`](program_11_34_the_traceback_of_an_explicitly_chained_exception.py) | [output](outputs/output_11_34_both_exceptions_appear_linked_by_their_relations.txt) |  |
| 11.35 | Adding a note to an exception before re-raising it | [`program_11_35_adding_a_note_to_an_exception_before_re_raising.py`](program_11_35_adding_a_note_to_an_exception_before_re_raising.py) | [output](outputs/output_11_35_the_original_message_and_the_added_note.txt) |  |
| 11.36 | A user-defined exception derived from ValueError | [`program_11_36_a_user_defined_exception_derived_from_valueerror.py`](program_11_36_a_user_defined_exception_derived_from_valueerror.py) | [output](outputs/output_11_36_result_of_the_voter_program.txt) |  |
| 11.37 | An exception that carries structured information | [`program_11_37_an_exception_that_carries_structured_information.py`](program_11_37_an_exception_that_carries_structured_information.py) | [output](outputs/output_11_37_result_of_the_withdrawal_program.txt) |  |
| 11.38 | Raising and handling a custom exception hierarchy | [`program_11_38_raising_and_handling_a_custom_exception_hierarch.py`](program_11_38_raising_and_handling_a_custom_exception_hierarch.py) | [output](outputs/output_11_38_result_of_the_library_program.txt) |  |
| 11.39 | Translating a low-level error into a ConfigurationError | [`program_11_39_translating_a_low_level_error_into_a_configurati.py`](program_11_39_translating_a_low_level_error_into_a_configurati.py) | [output](outputs/output_11_39_result_of_the_configuration_program.txt) |  |
| 11.40 | Unit tests for normal and exceptional cases | [`program_11_40_unit_tests_for_normal_and_exceptional_cases.py`](program_11_40_unit_tests_for_normal_and_exceptional_cases.py) | [output](outputs/output_11_40_result_of_running_the_tests.txt) |  |
| 11.41 | A large try block hides a bug | [`program_11_41_a_large_try_block_hides_a_bug.py`](program_11_41_a_large_try_block_hides_a_bug.py) | [output](outputs/output_11_41_result_of_the_two_versions.txt) |  |
| 11.42 | A transaction context manager that rolls back on failure | [`program_11_42_a_transaction_context_manager_that_rolls_back_on.py`](program_11_42_a_transaction_context_manager_that_rolls_back_on.py) | [output](outputs/output_11_42_result_of_the_transaction_program.txt) |  |
| 11.43 | Logging warnings and exceptions with tracebacks | [`program_11_43_logging_warnings_and_exceptions_with_tracebacks.py`](program_11_43_logging_warnings_and_exceptions_with_tracebacks.py) | [output](outputs/output_11_43_log_output.txt) |  |
