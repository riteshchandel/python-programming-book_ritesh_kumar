# Chapter 7: Decorators, Generators and Iterators

Programs from Chapter 7 of *Python Programming – From Fundamentals to Advanced Programming and Software Development* by Dr. Ritesh Kumar.

Run a program from inside this folder, for example:

```bash
python program_07_01_the_same_logging_code_repeated_in_two_functions.py
```



| No. | Program | File | Output | Note |
|---|---|---|---|---|
| 7.1 | The same logging code repeated in two functions | [`program_07_01_the_same_logging_code_repeated_in_two_functions.py`](program_07_01_the_same_logging_code_repeated_in_two_functions.py) | [output](outputs/output_07_01_result_of_the_repeated_logging_program.txt) |  |
| 7.2 | A decorator applied by explicit assignment | [`program_07_02_a_decorator_applied_by_explicit_assignment.py`](program_07_02_a_decorator_applied_by_explicit_assignment.py) | [output](outputs/output_07_02_result_of_the_first_decorator.txt) |  |
| 7.3 | Forwarding arguments and returning the result | [`program_07_03_forwarding_arguments_and_returning_the_result.py`](program_07_03_forwarding_arguments_and_returning_the_result.py) | [output](outputs/output_07_03_result_of_the_general_wrapper_program.txt) |  |
| 7.4 | Explicit application and the @ syntax | [`program_07_04_explicit_application_and_the_syntax.py`](program_07_04_explicit_application_and_the_syntax.py) | [output](outputs/output_07_04_result_of_the_syntax_program.txt) |  |
| 7.5 | Metadata with and without functools.wraps | [`program_07_05_metadata_with_and_without_functools_wraps.py`](program_07_05_metadata_with_and_without_functools_wraps.py) | [output](outputs/output_07_05_result_of_the_metadata_program.txt) |  |
| 7.6 | An auditing decorator that records failures without hiding them | [`program_07_06_an_auditing_decorator_that_records_failures_with.py`](program_07_06_an_auditing_decorator_that_records_failures_with.py) | [output](outputs/output_07_06_result_of_the_audit_trail_program.txt) |  |
| 7.7 | Code that runs at decoration time and at call time | [`program_07_07_code_that_runs_at_decoration_time_and_at_call_ti.py`](program_07_07_code_that_runs_at_decoration_time_and_at_call_ti.py) | [output](outputs/output_07_07_result_of_the_decoration_time_program.txt) |  |
| 7.8 | A route registry filled at decoration time | [`program_07_08_a_route_registry_filled_at_decoration_time.py`](program_07_08_a_route_registry_filled_at_decoration_time.py) | [output](outputs/output_07_08_result_of_the_route_registry_program.txt) |  |
| 7.9 | A decorator with an argument | [`program_07_09_a_decorator_with_an_argument.py`](program_07_09_a_decorator_with_an_argument.py) | [output](outputs/output_07_09_result_of_the_repeat_decorator.txt) |  |
| 7.10 | A labelled call counter | [`program_07_10_a_labelled_call_counter.py`](program_07_10_a_labelled_call_counter.py) | [output](outputs/output_07_10_result_of_the_call_counter_program.txt) |  |
| 7.11 | A retry decorator with exponential back-off | [`program_07_11_a_retry_decorator_with_exponential_back_off.py`](program_07_11_a_retry_decorator_with_exponential_back_off.py) | [output](outputs/output_07_11_result_of_the_retry_program.txt) |  |
| 7.12 | A decorator usable with or without arguments | [`program_07_12_a_decorator_usable_with_or_without_arguments.py`](program_07_12_a_decorator_usable_with_or_without_arguments.py) | [output](outputs/output_07_12_result_of_the_optional_argument_decorator_times.txt) |  |
| 7.13 | A decorated function is a closure over the original | [`program_07_13_a_decorated_function_is_a_closure_over_the_origi.py`](program_07_13_a_decorated_function_is_a_closure_over_the_origi.py) | [output](outputs/output_07_13_result_of_the_closure_inspection_program.txt) |  |
| 7.14 | Application order and call order of two decorators | [`program_07_14_application_order_and_call_order_of_two_decorato.py`](program_07_14_application_order_and_call_order_of_two_decorato.py) | [output](outputs/output_07_14_result_of_the_chain_order_program.txt) |  |
| 7.15 | Logging and validation in both orders | [`program_07_15_logging_and_validation_in_both_orders.py`](program_07_15_logging_and_validation_in_both_orders.py) | [output](outputs/output_07_15_result_of_the_decorator_order_program.txt) |  |
| 7.16 | A parameterised decorator in a chain | [`program_07_16_a_parameterised_decorator_in_a_chain.py`](program_07_16_a_parameterised_decorator_in_a_chain.py) | [output](outputs/output_07_16_result_of_the_parameterised_chain.txt) |  |
| 7.17 | A generator function and the object it returns | [`program_07_17_a_generator_function_and_the_object_it_returns.py`](program_07_17_a_generator_function_and_the_object_it_returns.py) | [output](outputs/output_07_17_result_of_the_first_generator.txt) |  |
| 7.18 | Watching a generator suspend and resume | [`program_07_18_watching_a_generator_suspend_and_resume.py`](program_07_18_watching_a_generator_suspend_and_resume.py) | [output](outputs/output_07_18_result_of_the_suspend_and_resume_program.txt) |  |
| 7.19 | A generator is an iterator | [`program_07_19_a_generator_is_an_iterator.py`](program_07_19_a_generator_is_an_iterator.py) | [output](outputs/output_07_19_result_of_the_protocol_program.txt) |  |
| 7.20 | return inside a generator, and the PEP 479 rule | [`program_07_20_return_inside_a_generator_and_the_pep_479_rule.py`](program_07_20_return_inside_a_generator_and_the_pep_479_rule.py) | [output](outputs/output_07_20_result_of_the_return_in_generator_program.txt) |  |
| 7.21 | A running total kept inside a generator | [`program_07_21_a_running_total_kept_inside_a_generator.py`](program_07_21_a_running_total_kept_inside_a_generator.py) | [output](outputs/output_07_21_result_of_the_running_total_program.txt) |  |
| 7.22 | A loan amortisation schedule produced lazily | [`program_07_22_a_loan_amortisation_schedule_produced_lazily.py`](program_07_22_a_loan_amortisation_schedule_produced_lazily.py) | [output](outputs/output_07_22_result_of_the_amortisation_program.txt) |  |
| 7.23 | Size of a list and of a generator | [`program_07_23_size_of_a_list_and_of_a_generator.py`](program_07_23_size_of_a_list_and_of_a_generator.py) | [output](outputs/output_07_23_result_of_the_memory_comparison.txt) |  |
| 7.24 | An infinite Fibonacci generator | [`program_07_24_an_infinite_fibonacci_generator.py`](program_07_24_an_infinite_fibonacci_generator.py) | [output](outputs/output_07_24_result_of_the_infinite_generator_program.txt) |  |
| 7.25 | Generator expressions and their use in function calls | [`program_07_25_generator_expressions_and_their_use_in_function.py`](program_07_25_generator_expressions_and_their_use_in_function.py) | [output](outputs/output_07_25_result_of_the_generator_expression_program.txt) |  |
| 7.26 | Immediate and delayed evaluation in a generator expression | [`program_07_26_immediate_and_delayed_evaluation_in_a_generator.py`](program_07_26_immediate_and_delayed_evaluation_in_a_generator.py) | [output](outputs/output_07_26_result_of_the_evaluation_timing_program.txt) |  |
| 7.27 | Generator expressions consumed by built-in functions | [`program_07_27_generator_expressions_consumed_by_built_in_funct.py`](program_07_27_generator_expressions_consumed_by_built_in_funct.py) | [output](outputs/output_07_27_result_of_the_built_in_consumer_program.txt) |  |
| 7.28 | A two-stage pipeline of generator expressions | [`program_07_28_a_two_stage_pipeline_of_generator_expressions.py`](program_07_28_a_two_stage_pipeline_of_generator_expressions.py) | [output](outputs/output_07_28_result_of_the_chained_expression_program.txt) |  |
| 7.29 | A value travelling into a generator | [`program_07_29_a_value_travelling_into_a_generator.py`](program_07_29_a_value_travelling_into_a_generator.py) | [output](outputs/output_07_29_result_of_the_two_way_program.txt) |  |
| 7.30 | Priming a generator before sending values | [`program_07_30_priming_a_generator_before_sending_values.py`](program_07_30_priming_a_generator_before_sending_values.py) | [output](outputs/output_07_30_result_of_the_priming_program.txt) |  |
| 7.31 | Recovering from one exception and not from another | [`program_07_31_recovering_from_one_exception_and_not_from_anoth.py`](program_07_31_recovering_from_one_exception_and_not_from_anoth.py) | [output](outputs/output_07_31_result_of_the_throw_program.txt) |  |
| 7.32 | Cleanup on close() and the rule against ignoring it | [`program_07_32_cleanup_on_close_and_the_rule_against_ignoring_i.py`](program_07_32_cleanup_on_close_and_the_rule_against_ignoring_i.py) | [output](outputs/output_07_32_result_of_the_close_program.txt) |  |
| 7.33 | Following the states of a generator | [`program_07_33_following_the_states_of_a_generator.py`](program_07_33_following_the_states_of_a_generator.py) | [output](outputs/output_07_33_result_of_the_lifecycle_program.txt) |  |
| 7.34 | Flattening a nested catalogue with yield from | [`program_07_34_flattening_a_nested_catalogue_with_yield_from.py`](program_07_34_flattening_a_nested_catalogue_with_yield_from.py) | [output](outputs/output_07_34_result_of_the_yield_from_program.txt) |  |
| 7.35 | Classifying a list, a list iterator and a generator | [`program_07_35_classifying_a_list_a_list_iterator_and_a_generat.py`](program_07_35_classifying_a_list_a_list_iterator_and_a_generat.py) | [output](outputs/output_07_35_result_of_the_classification_program.txt) |  |
| 7.36 | An iterator written as a class | [`program_07_36_an_iterator_written_as_a_class.py`](program_07_36_an_iterator_written_as_a_class.py) | [output](outputs/output_07_36_result_of_the_iterator_class.txt) |  |
| 7.37 | The countdown as a generator function | [`program_07_37_the_countdown_as_a_generator_function.py`](program_07_37_the_countdown_as_a_generator_function.py) | [output](outputs/output_07_37_result_of_the_countdown_generator.txt) |  |
| 7.38 | Reusable iterables and single-use iterators | [`program_07_38_reusable_iterables_and_single_use_iterators.py`](program_07_38_reusable_iterables_and_single_use_iterators.py) | [output](outputs/output_07_38_result_of_the_exhaustion_program.txt) |  |
| 7.39 | Extracting errors from a log file lazily | [`program_07_39_extracting_errors_from_a_log_file_lazily.py`](program_07_39_extracting_errors_from_a_log_file_lazily.py) | [output](outputs/output_07_39_result_of_the_log_scanner.txt) |  |
| 7.40 | A lazy ETL pipeline that records bad input | [`program_07_40_a_lazy_etl_pipeline_that_records_bad_input.py`](program_07_40_a_lazy_etl_pipeline_that_records_bad_input.py) | [output](outputs/output_07_40_result_of_the_etl_pipeline.txt) |  |
| 7.41 | Stopping at the first match | [`program_07_41_stopping_at_the_first_match.py`](program_07_41_stopping_at_the_first_match.py) | [output](outputs/output_07_41_result_of_the_early_termination_program.txt) |  |
| 7.42 | Measuring the time to the first result | [`program_07_42_measuring_the_time_to_the_first_result.py`](program_07_42_measuring_the_time_to_the_first_result.py) | [output](outputs/output_07_42_result_of_the_timing_program_times_vary_by_machi.txt) |  |
| 7.43 | Infinite and lazy tools from itertools | [`program_07_43_infinite_and_lazy_tools_from_itertools.py`](program_07_43_infinite_and_lazy_tools_from_itertools.py) | [output](outputs/output_07_43_result_of_the_itertools_program.txt) |  |

The `data` folder holds the input files that some programs read. Copy the file next to the program (or run the program from a folder that contains it).
