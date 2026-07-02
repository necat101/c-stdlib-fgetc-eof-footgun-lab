#!/usr/bin/env python3
"""Generate deterministic synthetic fgetc/EOF/char-signedness test cases."""
import json

cases = []
def add(cid, category, name, **kw):
    case = {"id": cid, "category": category, "name": name}
    case.update(kw)
    cases.append(case)

# fgetc returns int / EOF negative sentinel
add("c01", "fgetc_returns_int", "fgetc_returns_int_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[0x41, 0x42], input_byte_count=2,
    operation="fgetc_returns_int",
    expected_outcome="success", expected_fgetc_observation="int_return", expected_eof_observation=False,
    naive_should_fail=False)
add("c02", "eof_negative_sentinel", "eof_negative_sentinel_toy_eof_case",
    fake_record="toy_eof_case", synthetic_bytes=[], input_byte_count=0,
    operation="eof_negative_sentinel",
    expected_outcome="success", expected_fgetc_observation="eof_sentinel", expected_eof_observation=True,
    naive_should_fail=False)
add("c03", "byte_ff_int_preserved", "byte_ff_int_preserved_demo_bytes",
    fake_record="demo_bytes", synthetic_bytes=[0xff], input_byte_count=1,
    operation="byte_ff_int_preserved",
    expected_outcome="success", expected_fgetc_observation="int_255", expected_eof_observation=False,
    naive_should_fail=False)
add("c04", "byte_ff_char_ambiguous", "byte_ff_char_ambiguous_demo_bytes",
    fake_record="demo_bytes", synthetic_bytes=[0xff], input_byte_count=1,
    operation="byte_ff_char_ambiguous",
    expected_outcome="error", expected_fgetc_observation="char_narrow_ambiguous", expected_eof_observation=True,
    naive_should_fail=True)
add("c05", "signed_char_local_observation", "signed_char_local_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[0x41], input_byte_count=1,
    operation="signed_char_local_observation",
    expected_outcome="success", expected_char_signedness="local",
    naive_should_fail=False)
add("c06", "unsigned_char_simulated_comparison", "unsigned_char_sim_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[0xff], input_byte_count=1,
    operation="unsigned_char_simulated",
    expected_outcome="success", expected_char_signedness="unsigned_sim",
    naive_should_fail=False)
add("c07", "plain_char_signedness_local", "plain_char_signedness_local_demo_bytes",
    fake_record="demo_bytes", synthetic_bytes=[0x7f], input_byte_count=1,
    operation="plain_char_signedness_local",
    expected_outcome="success", expected_char_signedness="plain_char_local",
    naive_should_fail=False)
add("c08", "char_narrow_before_eof", "char_narrow_before_eof_toy_eof_case",
    fake_record="toy_eof_case", synthetic_bytes=[0xff], input_byte_count=1,
    operation="char_narrow_before_eof",
    expected_outcome="error", expected_fgetc_observation="narrow_before_check", expected_eof_observation=True,
    naive_should_fail=True)

# correct int temporary
add("c09", "int_temporary_correct", "int_temp_correct_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[0x41, 0xff, 0x42], input_byte_count=3,
    operation="int_temporary_correct",
    expected_outcome="success", expected_fgetc_observation="int_temp_ok",
    naive_should_fail=False)

# EOF / feof / ferror
add("c10", "eof_after_consumption", "eof_after_consumption_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[0x41, 0x42], input_byte_count=2,
    operation="eof_after_consumption",
    expected_outcome="success", expected_eof_observation=True, expected_feof_observation=True,
    naive_should_fail=False)
add("c11", "feof_false_before_failed_read", "feof_false_before_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[0x41], input_byte_count=1,
    operation="feof_false_before",
    expected_outcome="success", expected_feof_observation=False,
    naive_should_fail=False)
add("c12", "feof_true_after_failed_read", "feof_true_after_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[], input_byte_count=0,
    operation="feof_true_after",
    expected_outcome="success", expected_feof_observation=True,
    naive_should_fail=False)
add("c13", "ferror_false_normal_eof", "ferror_false_normal_eof_case",
    fake_record="toy_eof_case", synthetic_bytes=[], input_byte_count=0,
    operation="ferror_false_normal_eof",
    expected_outcome="success", expected_ferror_observation=False,
    naive_should_fail=False)
add("c14", "ferror_vs_eof_distinction", "ferror_vs_eof_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[], input_byte_count=0,
    operation="ferror_vs_eof",
    expected_outcome="success", expected_ferror_observation=False, expected_feof_observation=True,
    naive_should_fail=False)
add("c15", "clearerr_clears_eof", "clearerr_clears_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[], input_byte_count=0,
    operation="clearerr_clears",
    expected_outcome="success", expected_feof_observation=False,
    naive_should_fail=False)

# getc/getchar scope
add("c16", "getc_macro_side_effect_not_run", "getc_macro_not_run_demo_bytes",
    fake_record="demo_bytes", synthetic_bytes=[0x41], input_byte_count=1,
    operation="getc_macro_side_effect_not_run",
    expected_outcome="not_tested", naive_should_fail=False)
add("c17", "getchar_stdin_not_run", "getchar_stdin_not_run_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[], input_byte_count=0,
    operation="getchar_stdin_not_run",
    expected_outcome="not_tested", naive_should_fail=False)

# tmpfile / fread / fgets
add("c18", "tmpfile_synthetic_stream", "tmpfile_synthetic_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[0x41, 0x42], input_byte_count=2,
    operation="tmpfile_synthetic_stream",
    expected_outcome="success", naive_should_fail=False)
add("c19", "fread_bulk_read", "fread_bulk_demo_bytes",
    fake_record="demo_bytes", synthetic_bytes=[0x41, 0x42, 0x43], input_byte_count=3,
    operation="fread_bulk_read",
    expected_outcome="success", naive_should_fail=False)
add("c20", "fgets_line_read", "fgets_line_demo_line",
    fake_record="demo_line", synthetic_bytes=[0x41, 0x42, 0x0a], input_byte_count=3,
    operation="fgets_line_read",
    expected_outcome="success", naive_should_fail=False)
add("c21", "fgets_truncation", "fgets_truncation_demo_line",
    fake_record="demo_line", synthetic_bytes=[0x41]*20, input_byte_count=20,
    operation="fgets_truncation",
    expected_outcome="success", expected_truncation=True,
    naive_should_fail=False)

# delimiter scan / bounded output
add("c22", "delimiter_scan_strchr", "delimiter_scan_synthetic_token",
    fake_record="synthetic_token", synthetic_bytes=[0x41, 0x3a, 0x42], input_byte_count=3,
    delimiter_byte=0x3a, output_capacity=16,
    operation="delimiter_scan_strchr",
    expected_outcome="success", naive_should_fail=False)
add("c23", "delimiter_not_found_before_capacity", "delimiter_not_found_toy_delimiter",
    fake_record="toy_delimiter", synthetic_bytes=[0x41, 0x42, 0x43], input_byte_count=3,
    delimiter_byte=0x3a, output_capacity=16,
    operation="delimiter_not_found_before_capacity",
    expected_outcome="success", expected_truncation=False,
    naive_should_fail=False)
add("c24", "bounded_output_exact_fit", "bounded_exact_fit_synthetic_token",
    fake_record="synthetic_token", synthetic_bytes=[0x41, 0x42, 0x43], input_byte_count=3,
    delimiter_byte=0x00, output_capacity=4,
    operation="bounded_output_exact_fit",
    expected_outcome="success", expected_truncation=False,
    naive_should_fail=False)
add("c25", "bounded_output_truncation", "bounded_truncation_synthetic_token",
    fake_record="synthetic_token", synthetic_bytes=[0x41]*20, input_byte_count=20,
    delimiter_byte=0x00, output_capacity=8,
    operation="bounded_output_truncation",
    expected_outcome="success", expected_truncation=True,
    naive_should_fail=False)

# terminator placement
add("c26", "single_nul_terminator", "single_nul_synthetic_token",
    fake_record="synthetic_token", synthetic_bytes=[0x41, 0x42], input_byte_count=2,
    delimiter_byte=0x00, output_capacity=8,
    operation="single_nul_terminator",
    expected_outcome="success", expected_truncation=False,
    naive_should_fail=False)
add("c27", "multiple_terminator_writes_not_run", "multi_terminator_not_run_demo_bytes",
    fake_record="demo_bytes", synthetic_bytes=[0x41], input_byte_count=1,
    operation="multiple_terminator_writes_not_run",
    expected_outcome="not_tested", naive_should_fail=False)
add("c28", "zero_capacity_not_run", "zero_capacity_not_run_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[], input_byte_count=0,
    output_capacity=0, operation="zero_capacity_not_run",
    expected_outcome="not_tested", naive_should_fail=False)
add("c29", "one_byte_capacity", "one_byte_capacity_synthetic_token",
    fake_record="synthetic_token", synthetic_bytes=[0x41], input_byte_count=1,
    delimiter_byte=0x00, output_capacity=1,
    operation="one_byte_capacity",
    expected_outcome="success", expected_truncation=True,
    naive_should_fail=False)
add("c30", "max_token_length_policy", "max_token_length_example_record",
    fake_record="example_record", synthetic_bytes=[0x41]*10, input_byte_count=10,
    delimiter_byte=0x00, output_capacity=6,
    operation="max_token_length_policy",
    expected_outcome="success", expected_truncation=True,
    naive_should_fail=False)

# parser state
add("c31", "parser_state_cursor", "parser_cursor_fictional_parser_state",
    fake_record="fictional_parser_state", synthetic_bytes=[0x41, 0x42, 0x3a, 0x43], input_byte_count=4,
    delimiter_byte=0x3a, output_capacity=16,
    operation="parser_state_cursor",
    expected_outcome="success", naive_should_fail=False)
add("c32", "line_column_tracking", "line_column_demo_line",
    fake_record="demo_line", synthetic_bytes=[0x41, 0x0a, 0x42], input_byte_count=3,
    delimiter_byte=0x0a, output_capacity=16,
    operation="line_column_tracking",
    expected_outcome="success", naive_should_fail=False)

# ungetc
add("c33", "ungetc_one_byte_pushback", "ungetc_pushback_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[0x41, 0x42], input_byte_count=2,
    operation="ungetc_one_byte_pushback",
    expected_outcome="success", naive_should_fail=False)
add("c34", "ungetc_portability_caveat", "ungetc_portability_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[0x41], input_byte_count=1,
    operation="ungetc_portability_caveat",
    expected_outcome="not_tested", naive_should_fail=False)

# ctype
add("c35", "ctype_eof_allowed", "ctype_eof_synthetic_token",
    fake_record="synthetic_token", synthetic_bytes=[0x30], input_byte_count=1,
    operation="ctype_eof_allowed",
    expected_outcome="success", expected_ctype_observation="eof_allowed",
    naive_should_fail=False)
add("c36", "ctype_unsigned_char_cast", "ctype_unsigned_cast_demo_bytes",
    fake_record="demo_bytes", synthetic_bytes=[0x41], input_byte_count=1,
    operation="ctype_unsigned_char_cast",
    expected_outcome="success", expected_ctype_observation="unsigned_cast_ok",
    naive_should_fail=False)
add("c37", "ctype_negative_char_not_run", "ctype_negative_not_run_demo_bytes",
    fake_record="demo_bytes", synthetic_bytes=[0xff], input_byte_count=1,
    operation="ctype_negative_char_not_run",
    expected_outcome="not_tested", naive_should_fail=False)
add("c38", "locale_ctype_not_tested", "locale_ctype_not_tested_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[0x41], input_byte_count=1,
    operation="locale_ctype_not_tested",
    expected_outcome="not_tested", naive_should_fail=False)

# parser generators / real parsers NOT tested
add("c39", "parser_generator_not_used", "parser_gen_not_used_fictional_parser_state",
    fake_record="fictional_parser_state", synthetic_bytes=[], input_byte_count=0,
    operation="parser_generator_not_used",
    expected_outcome="not_tested", naive_should_fail=False)
add("c40", "real_ini_not_implemented", "real_ini_not_implemented_sample_section",
    fake_record="sample_section", synthetic_bytes=[], input_byte_count=0,
    operation="real_ini_not_implemented",
    expected_outcome="not_tested", naive_should_fail=False)
add("c41", "real_config_not_tested", "real_config_not_tested_fake_config_key",
    fake_record="fake_config_key", synthetic_bytes=[], input_byte_count=0,
    operation="real_config_not_tested",
    expected_outcome="not_tested", naive_should_fail=False)
add("c42", "real_protocol_not_tested", "real_protocol_not_tested_synthetic_payload",
    fake_record="synthetic_payload", synthetic_bytes=[], input_byte_count=0,
    operation="real_protocol_not_tested",
    expected_outcome="not_tested", naive_should_fail=False)

# compiler warnings / portability
add("c43", "compiler_warning_target_dependence", "compiler_warning_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[0xff], input_byte_count=1,
    operation="compiler_warning_target_dependence",
    expected_outcome="not_tested", naive_should_fail=False)
add("c44", "arm_cross_target_not_tested", "arm_cross_not_tested_demo_bytes",
    fake_record="demo_bytes", synthetic_bytes=[], input_byte_count=0,
    operation="arm_cross_target_not_tested",
    expected_outcome="not_tested", naive_should_fail=False)
add("c45", "x86_local_not_generalized", "x86_local_not_generalized_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[], input_byte_count=0,
    operation="x86_local_not_generalized",
    expected_outcome="not_tested", naive_should_fail=False)
add("c46", "freestanding_caveat", "freestanding_caveat_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[], input_byte_count=0,
    operation="freestanding_caveat",
    expected_outcome="not_tested", naive_should_fail=False)
add("c47", "stdio_file_opacity", "stdio_opacity_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[], input_byte_count=0,
    operation="stdio_file_opacity",
    expected_outcome="not_tested", naive_should_fail=False)

# naive failures – char narrow before EOF, signedness confusion, feof before read, ctype negative, truncation as success
add("c48", "naive_char_eof_char_narrow", "naive_char_narrow_demo_bytes",
    fake_record="demo_bytes", synthetic_bytes=[0xff], input_byte_count=1,
    operation="naive_char_eof",
    expected_outcome="error", expected_fgetc_observation="char_narrow_fail",
    naive_should_fail=True)
add("c49", "naive_feof_before_read", "naive_feof_before_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[0x41], input_byte_count=1,
    operation="naive_feof_before_read",
    expected_outcome="error", expected_feof_observation=False,
    naive_should_fail=True)
add("c50", "naive_truncation_as_success", "naive_truncation_synthetic_token",
    fake_record="synthetic_token", synthetic_bytes=[0x41]*20, input_byte_count=20,
    delimiter_byte=0x00, output_capacity=4,
    operation="naive_truncation_as_success",
    expected_outcome="error", expected_truncation=True,
    naive_should_fail=True)
add("c51", "naive_ctype_negative", "naive_ctype_negative_demo_bytes",
    fake_record="demo_bytes", synthetic_bytes=[0xff], input_byte_count=1,
    operation="naive_ctype_negative",
    expected_outcome="error", expected_ctype_observation="negative_char_ub",
    naive_should_fail=True)
add("c52", "naive_getc_side_effect", "naive_getc_side_effect_fake_stream",
    fake_record="fake_stream", synthetic_bytes=[0x41], input_byte_count=1,
    operation="naive_getc_side_effect",
    expected_outcome="error",
    naive_should_fail=True)
add("c53", "naive_char_signedness_assumed", "naive_char_signedness_demo_bytes",
    fake_record="demo_bytes", synthetic_bytes=[0xff], input_byte_count=1,
    operation="naive_char_signedness_assumed",
    expected_outcome="error", expected_char_signedness="assumed_portable",
    naive_should_fail=True)

with open("cases.json", "w") as f:
    json.dump(cases, f, indent=2)
print(f"Generated {len(cases)} cases")
