# Chapter 16: NumPy, Persistence and Python Project Development

Programs from Chapter 16 of *Python Programming – From Fundamentals to Advanced Programming and Software Development* by Dr. Ritesh Kumar.

Run a program from inside this folder, for example:

```bash
python program_16_01_a_first_numpy_array_and_its_attributes.py
```

Programs that are made of several files, or that work together, are kept in their own sub-folder. Run the file named in the table from inside that sub-folder.

| No. | Program | File | Output | Note |
|---|---|---|---|---|
| 16.1 | A first NumPy array and its attributes | [`program_16_01_a_first_numpy_array_and_its_attributes.py`](program_16_01_a_first_numpy_array_and_its_attributes.py) | [output](outputs/output_16_01_list_and_array_arithmetic_and_array_attributes.txt) |  |
| 16.2 | Memory needed by a million floats in a list and in arrays | [`program_16_02_memory_needed_by_a_million_floats_in_a_list_and.py`](program_16_02_memory_needed_by_a_million_floats_in_a_list_and.py) | [output](outputs/output_16_02_memory_used.txt) |  |
| 16.3 | Common ways of creating arrays | [`program_16_03_common_ways_of_creating_arrays.py`](program_16_03_common_ways_of_creating_arrays.py) | [output](outputs/output_16_03_the_arrays_created.txt) |  |
| 16.4 | Overflow, precision and memory of different dtypes | [`program_16_04_overflow_precision_and_memory_of_different_dtype.py`](program_16_04_overflow_precision_and_memory_of_different_dtype.py) | [output](outputs/output_16_04_wrap_around_precision_limits_and_sizes.txt) |  |
| 16.5 | Indexing and slicing a matrix of readings | [`program_16_05_indexing_and_slicing_a_matrix_of_readings.py`](program_16_05_indexing_and_slicing_a_matrix_of_readings.py) | [output](outputs/output_16_05_the_selected_elements_rows_columns_and_blocks.txt) |  |
| 16.6 | Views share memory; copies do not | [`program_16_06_views_share_memory_copies_do_not.py`](program_16_06_views_share_memory_copies_do_not.py) | [output](outputs/output_16_06_the_effect_of_changing_views_and_copies.txt) |  |
| 16.7 | Selecting readings by position and by condition | [`program_16_07_selecting_readings_by_position_and_by_condition.py`](program_16_07_selecting_readings_by_position_and_by_condition.py) | [output](outputs/output_16_07_answers_obtained_with_masks.txt) |  |
| 16.8 | Reshaping, flattening, transposing, adding axes, joining and splitting | [`program_16_08_reshaping_flattening_transposing_adding_axes_joi.py`](program_16_08_reshaping_flattening_transposing_adding_axes_joi.py) | [output](outputs/output_16_08_shapes_and_contents_after_each_operation.txt) |  |
| 16.9 | A list comprehension against a vectorised expression | [`program_16_09_a_list_comprehension_against_a_vectorised_expres.py`](program_16_09_a_list_comprehension_against_a_vectorised_expres.py) | [output](outputs/output_16_09_time_per_call_and_speed_up.txt) | long-running timing experiment |
| 16.10 | Universal functions, reductions along axes and in-place operations | [`program_16_10_universal_functions_reductions_along_axes_and_in.py`](program_16_10_universal_functions_reductions_along_axes_and_in.py) | [output](outputs/output_16_10_per_station_and_per_hour_results.txt) |  |
| 16.11 | Broadcasting in calibration and standardisation | [`program_16_11_broadcasting_in_calibration_and_standardisation.py`](program_16_11_broadcasting_in_calibration_and_standardisation.py) | [output](outputs/output_16_11_shapes_calibrated_values_and_a_broadcasting_erro.txt) |  |
| 16.12 | Atomic saving and validated loading of JSON metadata | [`program_16_12_atomic_saving_and_validated_loading_of_json_meta.py`](program_16_12_atomic_saving_and_validated_loading_of_json_meta.py) | [output](outputs/output_16_12_the_rejected_numpy_integer_the_saved_file_and_tw.txt) |  |
| 16.13 | The same array saved as CSV, JSON, NPY and compressed NPZ | [`program_16_13_the_same_array_saved_as_csv_json_npy_and_compres.py`](program_16_13_the_same_array_saved_as_csv_json_npy_and_compres.py) | [output](outputs/output_16_13_file_sizes_load_times_and_whether_the_data_came.txt) |  |
| 16.14 | A data set of related arrays in one NPZ file | [`program_16_14_a_data_set_of_related_arrays_in_one_npz_file.py`](program_16_14_a_data_set_of_related_arrays_in_one_npz_file.py) | [output](outputs/output_16_14_the_arrays_in_the_bundle_and_a_refused_object_ar.txt) |  |
| 16.15 | Loading a pickle runs code chosen by its author | [`program_16_15_loading_a_pickle_runs_code_chosen_by_its_author.py`](program_16_15_loading_a_pickle_runs_code_chosen_by_its_author.py) | [output](outputs/output_16_15_the_payload_ran_during_loading.txt) |  |
| 16.16 | src/aqikit/__init__.py: the public interface | [`program_16_16_init/__init__.py`](program_16_16_init/__init__.py) | – |  |
| 16.17 | src/aqikit/analysis.py: the calculations | [`program_16_17_analysis/analysis.py`](program_16_17_analysis/analysis.py) | – |  |
| 16.18 | bad_style.py: a working program in poor style | [`program_16_18_bad_style/bad_style.py`](program_16_18_bad_style/bad_style.py) | [output](outputs/output_16_16_the_report_from_ruff.txt) |  |
| T16.1 | Terminal session: Formatting with black, then checking again | [`terminal_16_01_formatting_with_black_then_checking_again_shell.txt`](terminal_16_01_formatting_with_black_then_checking_again_shell.txt) | – |  |
| 16.19 | typed_tools.py: aliases, generics, protocols, TypedDict, Callable and NDArray | [`program_16_19_typed_tools/typed_tools.py`](program_16_19_typed_tools/typed_tools.py) | [output](outputs/output_16_17_what_mypy_infers_and_reports.txt) | shows an error on purpose |
| T16.2 | Terminal session: Checking aqikit with mypy in strict mode | [`terminal_16_02_checking_aqikit_with_mypy_in_strict_mode_shell.txt`](terminal_16_02_checking_aqikit_with_mypy_in_strict_mode_shell.txt) | – |  |
| 16.20 | pyproject.toml for aqikit | [`program_16_20_pyproject_toml_for_aqikit.toml`](program_16_20_pyproject_toml_for_aqikit.toml) | – |  |
| T16.3 | Terminal session: Building a source distribution and a wheel, checking them, and installing the wheel in a new environment | [`terminal_16_03_building_a_source_distribution_and_a_wheel_check_shell.txt`](terminal_16_03_building_a_source_distribution_and_a_wheel_check_shell.txt) | – |  |
| T16.4 | Terminal session: Documentation of a function, and an HTML page, from pydoc | [`terminal_16_04_documentation_of_a_function_and_an_html_page_fro_shell.txt`](terminal_16_04_documentation_of_a_function_and_an_html_page_fro_shell.txt) | – |  |
| 16.21 | docs/conf.py: the Sphinx configuration | [`program_16_21_conf/conf.py`](program_16_21_conf/conf.py) | – |  |
| 16.22 | docs/index.rst, docs/usage.rst and docs/api.rst | [`program_16_22_docs_index_rst_docs_usage_rst_and_docs_api_rst.rst`](program_16_22_docs_index_rst_docs_usage_rst_and_docs_api_rst.rst) | – |  |
| T16.5 | Terminal session: Building HTML and text output and running the documentation's examples with Sphinx | [`terminal_16_05_building_html_and_text_output_and_running_the_do_shell.txt`](terminal_16_05_building_html_and_text_output_and_running_the_do_shell.txt) | – |  |

## The aqikit project

`aqikit_project/` is the complete air-quality analysis package built in this chapter, with its `src` layout, tests, `pyproject.toml` and Sphinx documentation.

```bash
cd aqikit_project
pip install -e .
aqi-report data/sample.npz
python -m unittest discover -s tests
```
