# Chapter 8: Modules, Packages and Built-in Collections

Programs from Chapter 8 of *Python Programming – From Fundamentals to Advanced Programming and Software Development* by Dr. Ritesh Kumar.

Run a program from inside this folder, for example:

```bash
python program_08_02_inspecting_a_module_object.py
```

Programs that are made of several files, or that work together, are kept in their own sub-folder. Run the file named in the table from inside that sub-folder.

| No. | Program | File | Output | Note |
|---|---|---|---|---|
| 8.1 | A module and a program that imports it | [`program_08_01_a_module_and_a_program_that_imports_it/main.py`](program_08_01_a_module_and_a_program_that_imports_it/main.py) | [output](outputs/output_08_01_result_of_running_main_py.txt) |  |
| 8.2 | Inspecting a module object | [`program_08_02_inspecting_a_module_object.py`](program_08_02_inspecting_a_module_object.py) | [output](outputs/output_08_02_result_of_the_module_object_program.txt) |  |
| 8.3 | The same name in two module namespaces | [`program_08_03_the_same_name_in_two_module_namespaces/main.py`](program_08_03_the_same_name_in_two_module_namespaces/main.py) | [output](outputs/output_08_03_result_of_the_namespace_program.txt) |  |
| 8.4 | A short tour of the standard library | [`program_08_04_a_short_tour_of_the_standard_library.py`](program_08_04_a_short_tour_of_the_standard_library.py) | [output](outputs/output_08_04_result_of_the_standard_library_tour.txt) |  |
| 8.5 | Four forms of import applied to one module | [`program_08_05_four_forms_of_import_applied_to_one_module/app.py`](program_08_05_four_forms_of_import_applied_to_one_module/app.py) | [output](outputs/output_08_05_result_of_the_import_forms_program.txt) |  |
| 8.6 | A from-import copies the binding at import time | [`program_08_06_a_from_import_copies_the_binding_at_import_time/main.py`](program_08_06_a_from_import_copies_the_binding_at_import_time/main.py) | [output](outputs/output_08_06_result_of_the_binding_program.txt) |  |
| 8.7 | Underscore names and __all__ | [`program_08_07_underscore_names_and_all/main.py`](program_08_07_underscore_names_and_all/main.py) | [output](outputs/output_08_07_result_of_the_export_control_program.txt) |  |
| 8.8 | A module executed once, then reloaded | [`program_08_08_a_module_executed_once_then_reloaded/main.py`](program_08_08_a_module_executed_once_then_reloaded/main.py) | [output](outputs/output_08_08_result_of_the_import_once_program.txt) |  |
| 8.9 | One file used as a program and as a module | [`program_08_09_one_file_used_as_a_program_and_as_a_module/transcript.py`](program_08_09_one_file_used_as_a_program_and_as_a_module/transcript.py) | [output](outputs/output_08_09_result_of_running_both_files.txt) |  |
| 8.10 | ModuleNotFoundError and ImportError | [`program_08_10_modulenotfounderror_and_importerror.py`](program_08_10_modulenotfounderror_and_importerror.py) | [output](outputs/output_08_10_result_of_the_import_error_program.txt) |  |
| 8.11 | A local random.py hides the standard random module | [`program_08_11_a_local_random_py_hides_the_standard_random_modu/main.py`](program_08_11_a_local_random_py_hides_the_standard_random_modu/main.py) | [output](outputs/output_08_11_result_of_the_shadowing_program.txt) | shows an error on purpose |
| 8.12 | Two modules that import each other | [`program_08_12_two_modules_that_import_each_other/main.py`](program_08_12_two_modules_that_import_each_other/main.py) | [output](outputs/output_08_12_result_of_the_circular_import_program.txt) |  |
| 8.13 | Breaking the cycle with a shared module | [`program_08_13_breaking_the_cycle_with_a_shared_module/main.py`](program_08_13_breaking_the_cycle_with_a_shared_module/main.py) | [output](outputs/output_08_13_result_of_the_corrected_program.txt) |  |
| 8.14 | The module cache and module specifications | [`program_08_14_the_module_cache_and_module_specifications.py`](program_08_14_the_module_cache_and_module_specifications.py) | [output](outputs/output_08_14_result_of_the_module_cache_program.txt) |  |
| 8.15 | Inspecting the module search path | [`program_08_15_inspecting_the_module_search_path/app/main.py`](program_08_15_inspecting_the_module_search_path/app/main.py) | [output](outputs/output_08_15_result_of_the_search_path_program.txt) |  |
| 8.16 | Making a shared folder importable | [`program_08_16_making_a_shared_folder_importable/project/main_insert.py`](program_08_16_making_a_shared_folder_importable/project/main_insert.py) | [output](outputs/output_08_16_result_of_the_pythonpath_program.txt) |  |
| 8.17 | Where the interpreter and its packages live | [`program_08_17_where_the_interpreter_and_its_packages_live.py`](program_08_17_where_the_interpreter_and_its_packages_live.py) | [output](outputs/output_08_17_result_of_the_site_program.txt) |  |
| 8.18 | Creating and using a virtual environment | [`program_08_18_creating_and_using_a_virtual_environment/check.py`](program_08_18_creating_and_using_a_virtual_environment/check.py) | [output](outputs/output_08_18_result_of_the_virtual_environment_program.txt) |  |
| 8.19 | A regular package and the ways to import from it | [`program_08_19_a_regular_package_and_the_ways_to_import_from_it/app.py`](program_08_19_a_regular_package_and_the_ways_to_import_from_it/app.py) | [output](outputs/output_08_19_result_of_the_package_program.txt) |  |
| 8.20 | Relative imports with python -m and without it | [`program_08_20_relative_imports_with_python_m_and_without_it/university/academics/report.py`](program_08_20_relative_imports_with_python_m_and_without_it/university/academics/report.py) | [output](outputs/output_08_20_result_of_running_the_package_module_two_ways.txt) |  |
| 8.21 | A namespace package split across two folders | [`program_08_21_a_namespace_package_split_across_two_folders/main.py`](program_08_21_a_namespace_package_split_across_two_folders/main.py) | [output](outputs/output_08_21_result_of_the_namespace_package_program.txt) |  |
| 8.22 | Points to remember about lists and tuples | [`program_08_22_points_to_remember_about_lists_and_tuples.py`](program_08_22_points_to_remember_about_lists_and_tuples.py) | [output](outputs/output_08_22_result_of_the_list_and_tuple_program.txt) |  |
| 8.23 | Points to remember about dictionaries and sets | [`program_08_23_points_to_remember_about_dictionaries_and_sets.py`](program_08_23_points_to_remember_about_dictionaries_and_sets.py) | [output](outputs/output_08_23_result_of_the_dictionary_and_set_program.txt) |  |
| 8.24 | Hashable and unhashable values | [`program_08_24_hashable_and_unhashable_values.py`](program_08_24_hashable_and_unhashable_values.py) | [output](outputs/output_08_24_result_of_the_hashability_program.txt) |  |
| 8.25 | Course enrolments with set operations | [`program_08_25_course_enrolments_with_set_operations.py`](program_08_25_course_enrolments_with_set_operations.py) | [output](outputs/output_08_25_result_of_the_course_overlap_program.txt) |  |
| 8.26 | A list, a tuple, a dictionary and sets working together | [`program_08_26_a_list_a_tuple_a_dictionary_and_sets_working_tog.py`](program_08_26_a_list_a_tuple_a_dictionary_and_sets_working_tog.py) | [output](outputs/output_08_26_result_of_the_enrolment_program.txt) |  |
| 8.27 | Building and updating counters | [`program_08_27_building_and_updating_counters.py`](program_08_27_building_and_updating_counters.py) | [output](outputs/output_08_27_result_of_the_counter_program.txt) |  |
| 8.28 | Ranking survey answers | [`program_08_28_ranking_survey_answers.py`](program_08_28_ranking_survey_answers.py) | [output](outputs/output_08_28_result_of_the_ranking_program.txt) |  |
| 8.29 | Arithmetic on counters | [`program_08_29_arithmetic_on_counters.py`](program_08_29_arithmetic_on_counters.py) | [output](outputs/output_08_29_result_of_the_counter_arithmetic_program.txt) |  |
| 8.30 | Finding shortages with Counter subtraction | [`program_08_30_finding_shortages_with_counter_subtraction.py`](program_08_30_finding_shortages_with_counter_subtraction.py) | [output](outputs/output_08_30_result_of_the_recipe_check_program.txt) |  |
| 8.31 | Grouping with defaultdict(list) and defaultdict(set) | [`program_08_31_grouping_with_defaultdict_list_and_defaultdict_s.py`](program_08_31_grouping_with_defaultdict_list_and_defaultdict_s.py) | [output](outputs/output_08_31_result_of_the_grouping_program.txt) |  |
| 8.32 | Totals and per-key statistics with defaultdict | [`program_08_32_totals_and_per_key_statistics_with_defaultdict.py`](program_08_32_totals_and_per_key_statistics_with_defaultdict.py) | [output](outputs/output_08_32_result_of_the_aggregation_program.txt) |  |
| 8.33 | Counting and grouping in one pass | [`program_08_33_counting_and_grouping_in_one_pass.py`](program_08_33_counting_and_grouping_in_one_pass.py) | [output](outputs/output_08_33_result_of_the_course_analysis_program.txt) |  |
| 8.34 | Reordering keys and order-sensitive equality | [`program_08_34_reordering_keys_and_order_sensitive_equality.py`](program_08_34_reordering_keys_and_order_sensitive_equality.py) | [output](outputs/output_08_34_result_of_the_ordereddict_program.txt) |  |
| 8.35 | Operations at both ends of a deque | [`program_08_35_operations_at_both_ends_of_a_deque.py`](program_08_35_operations_at_both_ends_of_a_deque.py) | [output](outputs/output_08_35_result_of_the_deque_program.txt) |  |
| 8.36 | Front insertion and removal: list versus deque | [`program_08_36_front_insertion_and_removal_list_versus_deque.py`](program_08_36_front_insertion_and_removal_list_versus_deque.py) | [output](outputs/output_08_36_result_of_the_list_versus_deque_program_times_va.txt) |  |
| 8.37 | A validated collection built by composition | [`program_08_37_a_validated_collection_built_by_composition.py`](program_08_37_a_validated_collection_built_by_composition.py) | [output](outputs/output_08_37_result_of_the_validated_collection_program.txt) |  |
| 8.38 | A case-insensitive mapping built on MutableMapping | [`program_08_38_a_case_insensitive_mapping_built_on_mutablemappi.py`](program_08_38_a_case_insensitive_mapping_built_on_mutablemappi.py) | [output](outputs/output_08_38_result_of_the_header_dictionary_program.txt) |  |
| 8.39 | A read-only sequence | [`program_08_39_a_read_only_sequence.py`](program_08_39_a_read_only_sequence.py) | [output](outputs/output_08_39_result_of_the_read_only_sequence_program.txt) |  |
| 8.40 | A computed collection with fast membership | [`program_08_40_a_computed_collection_with_fast_membership.py`](program_08_40_a_computed_collection_with_fast_membership.py) | [output](outputs/output_08_40_result_of_the_number_range_program.txt) |  |
| 8.41 | An undirected graph built on defaultdict(set) | [`program_08_41_an_undirected_graph_built_on_defaultdict_set.py`](program_08_41_an_undirected_graph_built_on_defaultdict_set.py) | [output](outputs/output_08_41_result_of_the_graph_program.txt) |  |
