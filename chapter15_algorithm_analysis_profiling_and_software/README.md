# Chapter 15: Algorithm Analysis, Profiling and Software Testing

Programs from Chapter 15 of *Python Programming – From Fundamentals to Advanced Programming and Software Development* by Dr. Ritesh Kumar.

Run a program from inside this folder, for example:

```bash
python program_15_01_counting_the_basic_operation_of_linear_search.py
```

Programs that are made of several files, or that work together, are kept in their own sub-folder. Run the file named in the table from inside that sub-folder.

| No. | Program | File | Output | Note |
|---|---|---|---|---|
| 15.1 | Counting the basic operation of linear search | [`program_15_01_counting_the_basic_operation_of_linear_search.py`](program_15_01_counting_the_basic_operation_of_linear_search.py) | [output](outputs/output_15_01_comparisons_for_registers_of_10_and_1_000_studen.txt) |  |
| 15.2 | The time needed by g(n) operations at 10⁹ operations per second | [`program_15_02_the_time_needed_by_g_n_operations_at_10_operatio.py`](program_15_02_the_time_needed_by_g_n_operations_at_10_operatio.py) | [output](outputs/output_15_02_time_for_different_growth_rates_and_input_sizes.txt) |  |
| 15.3 | Counting the iterations of common loop patterns | [`program_15_03_counting_the_iterations_of_common_loop_patterns.py`](program_15_03_counting_the_iterations_of_common_loop_patterns.py) | [output](outputs/output_15_03_iterations_for_n_10_100_and_1_000.txt) |  |
| 15.4 | A slice that copies the list, and an index loop that does not | [`program_15_04_a_slice_that_copies_the_list_and_an_index_loop_t.py`](program_15_04_a_slice_that_copies_the_list_and_an_index_loop_t.py) | [output](outputs/output_15_04_peak_memory_allocated_during_each_function.txt) |  |
| 15.5 | Counting calls and recursion depth for four recurrences | [`program_15_05_counting_calls_and_recursion_depth_for_four_recu.py`](program_15_05_counting_calls_and_recursion_depth_for_four_recu.py) | [output](outputs/output_15_05_calls_and_maximum_depth.txt) |  |
| 15.6 | A doubling experiment to estimate growth exponents | [`program_15_06_a_doubling_experiment_to_estimate_growth_exponen.py`](program_15_06_a_doubling_experiment_to_estimate_growth_exponen.py) | [output](outputs/output_15_06_times_per_call_and_the_estimated_exponents_k.txt) | long-running timing experiment |
| 15.7 | Checking upper and lower bounds numerically | [`program_15_07_checking_upper_and_lower_bounds_numerically.py`](program_15_07_checking_upper_and_lower_bounds_numerically.py) | [output](outputs/output_15_07_thresholds_n0_for_different_constants_c.txt) |  |
| 15.8 | results.py: a result-processing program to be profiled | [`program_15_08_12_results_profiling/results.py`](program_15_08_12_results_profiling/results.py) | [output](outputs/output_15_08_the_first_lines_of_the_cprofile_report_sorted_by.txt) |  |
| 15.9 | Comparing memory snapshots to find the costly line | [`program_15_09_comparing_memory_snapshots_to_find_the_costly_li.py`](program_15_09_comparing_memory_snapshots_to_find_the_costly_li.py) | [output](outputs/output_15_09_memory_allocated_by_each_line.txt) |  |
| 15.10 | Three timeit commands | [`program_15_10_three_timeit_commands_shell.txt`](program_15_10_three_timeit_commands_shell.txt) | [output](outputs/output_15_10_results_of_the_three_commands.txt) |  |
| 15.11 | Comparing three implementations with repeated measurements | [`program_15_11_comparing_three_implementations_with_repeated_me.py`](program_15_11_comparing_three_implementations_with_repeated_me.py) | [output](outputs/output_15_11_minimum_median_and_maximum_time_per_call.txt) |  |
| 15.12 | Profiling, saving and comparing two versions of the result program | [`program_15_08_12_results_profiling/program_15_12_profiling_saving_and_comparing_two_versions_of_t.py`](program_15_08_12_results_profiling/program_15_12_profiling_saving_and_comparing_two_versions_of_t.py) | [output](outputs/output_15_12_the_two_profiles_read_back_from_their_saved_file.txt) |  |
| 15.13 | marks.py: the module under test | [`program_15_13_14_marks_and_tests/marks.py`](program_15_13_14_marks_and_tests/marks.py) | – |  |
| 15.14 | test_marks.py: unit tests for marks.py | [`program_15_13_14_marks_and_tests/test_marks.py`](program_15_13_14_marks_and_tests/test_marks.py) | [output](outputs/output_15_13_the_test_report_with_one_failure.txt) | shows an error on purpose |
| 15.15 | The corrected median() in marks.py | [`program_15_15_marks/marks.py`](program_15_15_marks/marks.py) | [output](outputs/output_15_14_the_tests_after_the_correction.txt) |  |
| 15.16 | test_csv.py: fixtures with temporary files, and table-driven subtests | [`program_15_16_test_csv/test_csv.py`](program_15_16_test_csv/test_csv.py) | [output](outputs/output_15_15_running_the_tests.txt) |  |
| 15.17 | test_fee.py: replacing a web service by a mock object | [`program_15_17_test_fee/test_fee.py`](program_15_17_test_fee/test_fee.py) | [output](outputs/output_15_16_the_tests_pass_without_any_network_access.txt) |  |
| 15.18 | emi.py: a function documented with doctest examples | [`program_15_18_emi/emi.py`](program_15_18_emi/emi.py) | [output](outputs/output_15_17_checking_the_docstring_and_the_user_guide_with_d.txt) |  |
| 15.19 | The cost of checking a loop invariant at every iteration | [`program_15_19_the_cost_of_checking_a_loop_invariant_at_every_i.py`](program_15_19_the_cost_of_checking_a_loop_invariant_at_every_i.py) | [output](outputs/output_15_18_time_with_and_without_the_invariant_check.txt) |  |
| 15.20 | A decorator that verifies the postcondition of a sort | [`program_15_20_a_decorator_that_verifies_the_postcondition_of_a.py`](program_15_20_a_decorator_that_verifies_the_postcondition_of_a.py) | [output](outputs/output_15_19_the_check_passes_on_distinct_items_and_catches_t.txt) |  |
| 15.21 | stock.py: a stock register with four type errors | [`program_15_21_stock/stock.py`](program_15_21_stock/stock.py) | [output](outputs/output_15_20_the_report_from_mypy.txt) | shows an error on purpose |
| 15.22 | narrowing.py: type narrowing, object and Any | [`program_15_22_narrowing/narrowing.py`](program_15_22_narrowing/narrowing.py) | [output](outputs/output_15_21_mypy_s_notes_and_errors.txt) |  |
| 15.23 | Runtime type checking with typeguard | [`program_15_23_runtime_type_checking_with_typeguard.py`](program_15_23_runtime_type_checking_with_typeguard.py) | [output](outputs/output_15_22_an_unchecked_call_two_rejected_calls_and_a_corre.txt) |  |
| 15.24 | bill.py: a canteen bill with a defect, paused by breakpoint() | [`program_15_24_bill/bill.py`](program_15_24_bill/bill.py) | [output](outputs/output_15_23_a_pdb_session_that_locates_the_defect.txt) | shows an error on purpose |
| 15.25 | The corrected function with regression checks | [`program_15_25_the_corrected_function_with_regression_checks.py`](program_15_25_the_corrected_function_with_regression_checks.py) | [output](outputs/output_15_24_the_checks_pass.txt) |  |
| 15.26 | Logging the processing of orders at several levels | [`program_15_26_logging_the_processing_of_orders_at_several_leve.py`](program_15_26_logging_the_processing_of_orders_at_several_leve.py) | [output](outputs/output_15_25_the_log_at_level_info.txt) |  |
