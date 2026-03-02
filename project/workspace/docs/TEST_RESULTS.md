============================= test session starts ==============================
platform linux -- Python 3.12.12, pytest-9.0.2, pluggy-1.6.0 -- /usr/local/bin/python
cachedir: .pytest_cache
rootdir: /workspace/project/workspace
plugins: anyio-4.12.1, asyncio-1.3.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 21 items

tests/integration/test_kirjautuminen_api.py::test_check_in_child ERROR   [  4%]
tests/integration/test_kirjautuminen_api.py::test_duplicate_check_in_prevention ERROR [  9%]
tests/integration/test_kirjautuminen_api.py::test_check_out_after_check_in ERROR [ 14%]
tests/integration/test_kirjautuminen_api.py::test_get_attendance_by_date ERROR [ 19%]
tests/integration/test_kirjautuminen_api.py::test_get_child_attendance_history ERROR [ 23%]
tests/integration/test_kirjautuminen_api.py::test_get_group_ratio_status ERROR [ 28%]
tests/integration/test_kirjautuminen_api.py::test_get_all_groups_ratio_status ERROR [ 33%]
tests/integration/test_kirjautuminen_api.py::test_unauthorized_access ERROR [ 38%]
tests/integration/test_kirjautuminen_api.py::test_check_in_nonexistent_child ERROR [ 42%]
tests/integration/test_lapsi_api.py::test_create_lapsi_valid_data ERROR  [ 47%]
tests/integration/test_lapsi_api.py::test_create_lapsi_missing_fields ERROR [ 52%]
tests/integration/test_lapsi_api.py::test_get_lapset_without_token ERROR [ 57%]
tests/integration/test_lapsi_api.py::test_get_lapset_with_token ERROR    [ 61%]
tests/integration/test_lapsi_api.py::test_gdpr_delete_lapsi ERROR        [ 66%]
tests/integration/test_lapsi_api.py::test_unauthorized_gdpr_delete ERROR [ 71%]
tests/integration/test_lapsi_api.py::test_search_lapset ERROR            [ 76%]
tests/integration/test_lapsi_api.py::test_update_lapsi ERROR             [ 80%]
tests/unit/test_ratio_calculator.py::test_calculate_age_in_years PASSED  [ 85%]
tests/unit/test_ratio_calculator.py::test_ratio_calculation_under_3_alert PASSED [ 90%]
tests/unit/test_ratio_calculator.py::test_ratio_calculation_over_3_alert PASSED [ 95%]
tests/unit/test_ratio_calculator.py::test_ratio_calculation_within_limits FAILED [100%]

==================================== ERRORS ====================================
____________________ ERROR at setup of test_check_in_child _____________________
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:134: in _compiler_dispatch
    meth = getter(visitor)
           ^^^^^^^^^^^^^^^
E   AttributeError: 'SQLiteTypeCompiler' object has no attribute 'visit_JSONB'. Did you mean: 'visit_JSON'?

The above exception was the direct cause of the following exception:
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6838: in visit_create_table
    processed = self.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6869: in visit_create_column
    text = self.get_column_specification(column, first_pk=first_pk)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/dialects/sqlite/base.py:1703: in get_column_specification
    coltype = self.dialect.type_compiler_instance.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:992: in process
    return type_._compiler_dispatch(self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:136: in _compiler_dispatch
    return visitor.visit_unsupported_compilation(self, err, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:997: in visit_unsupported_compilation
    raise exc.UnsupportedCompilationError(self, element) from err
E   sqlalchemy.exc.UnsupportedCompilationError: Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB (Background on this error at: https://sqlalche.me/e/20/l7de)

The above exception was the direct cause of the following exception:
tests/integration/test_kirjautuminen_api.py:30: in client
    Base.metadata.create_all(bind=engine)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/schema.py:5928: in create_all
    bind._run_ddl_visitor(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:3268: in _run_ddl_visitor
    conn._run_ddl_visitor(visitorcallable, element, **kwargs)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:2467: in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:984: in visit_metadata
    self.traverse_single(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:1022: in visit_table
    )._invoke_with(self.connection)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:321: in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1419: in execute
    return meth(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:187: in _execute_on_connection
    return connection._execute_ddl(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1527: in _execute_ddl
    compiled = ddl.compile(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/elements.py:312: in compile
    return self._compiler(dialect, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:76: in _compiler
    return dialect.ddl_compiler(dialect, self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:901: in __init__
    self.string = self.process(self.statement, **compile_kwargs)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6848: in visit_create_table
    raise exc.CompileError(
E   sqlalchemy.exc.CompileError: (in table 'audit_log', column 'vanhat_arvot'): Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB
_____________ ERROR at setup of test_duplicate_check_in_prevention _____________
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:134: in _compiler_dispatch
    meth = getter(visitor)
           ^^^^^^^^^^^^^^^
E   AttributeError: 'SQLiteTypeCompiler' object has no attribute 'visit_JSONB'. Did you mean: 'visit_JSON'?

The above exception was the direct cause of the following exception:
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6838: in visit_create_table
    processed = self.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6869: in visit_create_column
    text = self.get_column_specification(column, first_pk=first_pk)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/dialects/sqlite/base.py:1703: in get_column_specification
    coltype = self.dialect.type_compiler_instance.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:992: in process
    return type_._compiler_dispatch(self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:136: in _compiler_dispatch
    return visitor.visit_unsupported_compilation(self, err, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:997: in visit_unsupported_compilation
    raise exc.UnsupportedCompilationError(self, element) from err
E   sqlalchemy.exc.UnsupportedCompilationError: Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB (Background on this error at: https://sqlalche.me/e/20/l7de)

The above exception was the direct cause of the following exception:
tests/integration/test_kirjautuminen_api.py:30: in client
    Base.metadata.create_all(bind=engine)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/schema.py:5928: in create_all
    bind._run_ddl_visitor(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:3268: in _run_ddl_visitor
    conn._run_ddl_visitor(visitorcallable, element, **kwargs)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:2467: in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:984: in visit_metadata
    self.traverse_single(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:1022: in visit_table
    )._invoke_with(self.connection)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:321: in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1419: in execute
    return meth(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:187: in _execute_on_connection
    return connection._execute_ddl(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1527: in _execute_ddl
    compiled = ddl.compile(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/elements.py:312: in compile
    return self._compiler(dialect, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:76: in _compiler
    return dialect.ddl_compiler(dialect, self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:901: in __init__
    self.string = self.process(self.statement, **compile_kwargs)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6848: in visit_create_table
    raise exc.CompileError(
E   sqlalchemy.exc.CompileError: (in table 'audit_log', column 'vanhat_arvot'): Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB
_______________ ERROR at setup of test_check_out_after_check_in ________________
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:134: in _compiler_dispatch
    meth = getter(visitor)
           ^^^^^^^^^^^^^^^
E   AttributeError: 'SQLiteTypeCompiler' object has no attribute 'visit_JSONB'. Did you mean: 'visit_JSON'?

The above exception was the direct cause of the following exception:
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6838: in visit_create_table
    processed = self.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6869: in visit_create_column
    text = self.get_column_specification(column, first_pk=first_pk)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/dialects/sqlite/base.py:1703: in get_column_specification
    coltype = self.dialect.type_compiler_instance.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:992: in process
    return type_._compiler_dispatch(self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:136: in _compiler_dispatch
    return visitor.visit_unsupported_compilation(self, err, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:997: in visit_unsupported_compilation
    raise exc.UnsupportedCompilationError(self, element) from err
E   sqlalchemy.exc.UnsupportedCompilationError: Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB (Background on this error at: https://sqlalche.me/e/20/l7de)

The above exception was the direct cause of the following exception:
tests/integration/test_kirjautuminen_api.py:30: in client
    Base.metadata.create_all(bind=engine)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/schema.py:5928: in create_all
    bind._run_ddl_visitor(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:3268: in _run_ddl_visitor
    conn._run_ddl_visitor(visitorcallable, element, **kwargs)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:2467: in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:984: in visit_metadata
    self.traverse_single(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:1022: in visit_table
    )._invoke_with(self.connection)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:321: in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1419: in execute
    return meth(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:187: in _execute_on_connection
    return connection._execute_ddl(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1527: in _execute_ddl
    compiled = ddl.compile(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/elements.py:312: in compile
    return self._compiler(dialect, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:76: in _compiler
    return dialect.ddl_compiler(dialect, self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:901: in __init__
    self.string = self.process(self.statement, **compile_kwargs)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6848: in visit_create_table
    raise exc.CompileError(
E   sqlalchemy.exc.CompileError: (in table 'audit_log', column 'vanhat_arvot'): Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB
________________ ERROR at setup of test_get_attendance_by_date _________________
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:134: in _compiler_dispatch
    meth = getter(visitor)
           ^^^^^^^^^^^^^^^
E   AttributeError: 'SQLiteTypeCompiler' object has no attribute 'visit_JSONB'. Did you mean: 'visit_JSON'?

The above exception was the direct cause of the following exception:
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6838: in visit_create_table
    processed = self.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6869: in visit_create_column
    text = self.get_column_specification(column, first_pk=first_pk)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/dialects/sqlite/base.py:1703: in get_column_specification
    coltype = self.dialect.type_compiler_instance.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:992: in process
    return type_._compiler_dispatch(self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:136: in _compiler_dispatch
    return visitor.visit_unsupported_compilation(self, err, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:997: in visit_unsupported_compilation
    raise exc.UnsupportedCompilationError(self, element) from err
E   sqlalchemy.exc.UnsupportedCompilationError: Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB (Background on this error at: https://sqlalche.me/e/20/l7de)

The above exception was the direct cause of the following exception:
tests/integration/test_kirjautuminen_api.py:30: in client
    Base.metadata.create_all(bind=engine)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/schema.py:5928: in create_all
    bind._run_ddl_visitor(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:3268: in _run_ddl_visitor
    conn._run_ddl_visitor(visitorcallable, element, **kwargs)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:2467: in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:984: in visit_metadata
    self.traverse_single(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:1022: in visit_table
    )._invoke_with(self.connection)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:321: in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1419: in execute
    return meth(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:187: in _execute_on_connection
    return connection._execute_ddl(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1527: in _execute_ddl
    compiled = ddl.compile(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/elements.py:312: in compile
    return self._compiler(dialect, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:76: in _compiler
    return dialect.ddl_compiler(dialect, self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:901: in __init__
    self.string = self.process(self.statement, **compile_kwargs)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6848: in visit_create_table
    raise exc.CompileError(
E   sqlalchemy.exc.CompileError: (in table 'audit_log', column 'vanhat_arvot'): Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB
_____________ ERROR at setup of test_get_child_attendance_history ______________
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:134: in _compiler_dispatch
    meth = getter(visitor)
           ^^^^^^^^^^^^^^^
E   AttributeError: 'SQLiteTypeCompiler' object has no attribute 'visit_JSONB'. Did you mean: 'visit_JSON'?

The above exception was the direct cause of the following exception:
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6838: in visit_create_table
    processed = self.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6869: in visit_create_column
    text = self.get_column_specification(column, first_pk=first_pk)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/dialects/sqlite/base.py:1703: in get_column_specification
    coltype = self.dialect.type_compiler_instance.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:992: in process
    return type_._compiler_dispatch(self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:136: in _compiler_dispatch
    return visitor.visit_unsupported_compilation(self, err, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:997: in visit_unsupported_compilation
    raise exc.UnsupportedCompilationError(self, element) from err
E   sqlalchemy.exc.UnsupportedCompilationError: Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB (Background on this error at: https://sqlalche.me/e/20/l7de)

The above exception was the direct cause of the following exception:
tests/integration/test_kirjautuminen_api.py:30: in client
    Base.metadata.create_all(bind=engine)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/schema.py:5928: in create_all
    bind._run_ddl_visitor(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:3268: in _run_ddl_visitor
    conn._run_ddl_visitor(visitorcallable, element, **kwargs)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:2467: in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:984: in visit_metadata
    self.traverse_single(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:1022: in visit_table
    )._invoke_with(self.connection)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:321: in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1419: in execute
    return meth(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:187: in _execute_on_connection
    return connection._execute_ddl(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1527: in _execute_ddl
    compiled = ddl.compile(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/elements.py:312: in compile
    return self._compiler(dialect, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:76: in _compiler
    return dialect.ddl_compiler(dialect, self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:901: in __init__
    self.string = self.process(self.statement, **compile_kwargs)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6848: in visit_create_table
    raise exc.CompileError(
E   sqlalchemy.exc.CompileError: (in table 'audit_log', column 'vanhat_arvot'): Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB
________________ ERROR at setup of test_get_group_ratio_status _________________
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:134: in _compiler_dispatch
    meth = getter(visitor)
           ^^^^^^^^^^^^^^^
E   AttributeError: 'SQLiteTypeCompiler' object has no attribute 'visit_JSONB'. Did you mean: 'visit_JSON'?

The above exception was the direct cause of the following exception:
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6838: in visit_create_table
    processed = self.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6869: in visit_create_column
    text = self.get_column_specification(column, first_pk=first_pk)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/dialects/sqlite/base.py:1703: in get_column_specification
    coltype = self.dialect.type_compiler_instance.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:992: in process
    return type_._compiler_dispatch(self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:136: in _compiler_dispatch
    return visitor.visit_unsupported_compilation(self, err, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:997: in visit_unsupported_compilation
    raise exc.UnsupportedCompilationError(self, element) from err
E   sqlalchemy.exc.UnsupportedCompilationError: Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB (Background on this error at: https://sqlalche.me/e/20/l7de)

The above exception was the direct cause of the following exception:
tests/integration/test_kirjautuminen_api.py:30: in client
    Base.metadata.create_all(bind=engine)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/schema.py:5928: in create_all
    bind._run_ddl_visitor(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:3268: in _run_ddl_visitor
    conn._run_ddl_visitor(visitorcallable, element, **kwargs)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:2467: in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:984: in visit_metadata
    self.traverse_single(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:1022: in visit_table
    )._invoke_with(self.connection)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:321: in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1419: in execute
    return meth(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:187: in _execute_on_connection
    return connection._execute_ddl(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1527: in _execute_ddl
    compiled = ddl.compile(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/elements.py:312: in compile
    return self._compiler(dialect, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:76: in _compiler
    return dialect.ddl_compiler(dialect, self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:901: in __init__
    self.string = self.process(self.statement, **compile_kwargs)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6848: in visit_create_table
    raise exc.CompileError(
E   sqlalchemy.exc.CompileError: (in table 'audit_log', column 'vanhat_arvot'): Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB
______________ ERROR at setup of test_get_all_groups_ratio_status ______________
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:134: in _compiler_dispatch
    meth = getter(visitor)
           ^^^^^^^^^^^^^^^
E   AttributeError: 'SQLiteTypeCompiler' object has no attribute 'visit_JSONB'. Did you mean: 'visit_JSON'?

The above exception was the direct cause of the following exception:
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6838: in visit_create_table
    processed = self.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6869: in visit_create_column
    text = self.get_column_specification(column, first_pk=first_pk)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/dialects/sqlite/base.py:1703: in get_column_specification
    coltype = self.dialect.type_compiler_instance.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:992: in process
    return type_._compiler_dispatch(self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:136: in _compiler_dispatch
    return visitor.visit_unsupported_compilation(self, err, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:997: in visit_unsupported_compilation
    raise exc.UnsupportedCompilationError(self, element) from err
E   sqlalchemy.exc.UnsupportedCompilationError: Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB (Background on this error at: https://sqlalche.me/e/20/l7de)

The above exception was the direct cause of the following exception:
tests/integration/test_kirjautuminen_api.py:30: in client
    Base.metadata.create_all(bind=engine)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/schema.py:5928: in create_all
    bind._run_ddl_visitor(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:3268: in _run_ddl_visitor
    conn._run_ddl_visitor(visitorcallable, element, **kwargs)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:2467: in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:984: in visit_metadata
    self.traverse_single(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:1022: in visit_table
    )._invoke_with(self.connection)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:321: in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1419: in execute
    return meth(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:187: in _execute_on_connection
    return connection._execute_ddl(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1527: in _execute_ddl
    compiled = ddl.compile(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/elements.py:312: in compile
    return self._compiler(dialect, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:76: in _compiler
    return dialect.ddl_compiler(dialect, self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:901: in __init__
    self.string = self.process(self.statement, **compile_kwargs)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6848: in visit_create_table
    raise exc.CompileError(
E   sqlalchemy.exc.CompileError: (in table 'audit_log', column 'vanhat_arvot'): Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB
__________________ ERROR at setup of test_unauthorized_access __________________
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:134: in _compiler_dispatch
    meth = getter(visitor)
           ^^^^^^^^^^^^^^^
E   AttributeError: 'SQLiteTypeCompiler' object has no attribute 'visit_JSONB'. Did you mean: 'visit_JSON'?

The above exception was the direct cause of the following exception:
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6838: in visit_create_table
    processed = self.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6869: in visit_create_column
    text = self.get_column_specification(column, first_pk=first_pk)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/dialects/sqlite/base.py:1703: in get_column_specification
    coltype = self.dialect.type_compiler_instance.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:992: in process
    return type_._compiler_dispatch(self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:136: in _compiler_dispatch
    return visitor.visit_unsupported_compilation(self, err, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:997: in visit_unsupported_compilation
    raise exc.UnsupportedCompilationError(self, element) from err
E   sqlalchemy.exc.UnsupportedCompilationError: Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB (Background on this error at: https://sqlalche.me/e/20/l7de)

The above exception was the direct cause of the following exception:
tests/integration/test_kirjautuminen_api.py:30: in client
    Base.metadata.create_all(bind=engine)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/schema.py:5928: in create_all
    bind._run_ddl_visitor(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:3268: in _run_ddl_visitor
    conn._run_ddl_visitor(visitorcallable, element, **kwargs)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:2467: in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:984: in visit_metadata
    self.traverse_single(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:1022: in visit_table
    )._invoke_with(self.connection)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:321: in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1419: in execute
    return meth(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:187: in _execute_on_connection
    return connection._execute_ddl(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1527: in _execute_ddl
    compiled = ddl.compile(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/elements.py:312: in compile
    return self._compiler(dialect, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:76: in _compiler
    return dialect.ddl_compiler(dialect, self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:901: in __init__
    self.string = self.process(self.statement, **compile_kwargs)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6848: in visit_create_table
    raise exc.CompileError(
E   sqlalchemy.exc.CompileError: (in table 'audit_log', column 'vanhat_arvot'): Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB
______________ ERROR at setup of test_check_in_nonexistent_child _______________
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:134: in _compiler_dispatch
    meth = getter(visitor)
           ^^^^^^^^^^^^^^^
E   AttributeError: 'SQLiteTypeCompiler' object has no attribute 'visit_JSONB'. Did you mean: 'visit_JSON'?

The above exception was the direct cause of the following exception:
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6838: in visit_create_table
    processed = self.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6869: in visit_create_column
    text = self.get_column_specification(column, first_pk=first_pk)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/dialects/sqlite/base.py:1703: in get_column_specification
    coltype = self.dialect.type_compiler_instance.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:992: in process
    return type_._compiler_dispatch(self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:136: in _compiler_dispatch
    return visitor.visit_unsupported_compilation(self, err, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:997: in visit_unsupported_compilation
    raise exc.UnsupportedCompilationError(self, element) from err
E   sqlalchemy.exc.UnsupportedCompilationError: Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB (Background on this error at: https://sqlalche.me/e/20/l7de)

The above exception was the direct cause of the following exception:
tests/integration/test_kirjautuminen_api.py:30: in client
    Base.metadata.create_all(bind=engine)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/schema.py:5928: in create_all
    bind._run_ddl_visitor(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:3268: in _run_ddl_visitor
    conn._run_ddl_visitor(visitorcallable, element, **kwargs)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:2467: in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:984: in visit_metadata
    self.traverse_single(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:1022: in visit_table
    )._invoke_with(self.connection)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:321: in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1419: in execute
    return meth(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:187: in _execute_on_connection
    return connection._execute_ddl(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1527: in _execute_ddl
    compiled = ddl.compile(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/elements.py:312: in compile
    return self._compiler(dialect, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:76: in _compiler
    return dialect.ddl_compiler(dialect, self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:901: in __init__
    self.string = self.process(self.statement, **compile_kwargs)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6848: in visit_create_table
    raise exc.CompileError(
E   sqlalchemy.exc.CompileError: (in table 'audit_log', column 'vanhat_arvot'): Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae358d7c0> can't render element of type JSONB
________________ ERROR at setup of test_create_lapsi_valid_data ________________
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:134: in _compiler_dispatch
    meth = getter(visitor)
           ^^^^^^^^^^^^^^^
E   AttributeError: 'SQLiteTypeCompiler' object has no attribute 'visit_JSONB'. Did you mean: 'visit_JSON'?

The above exception was the direct cause of the following exception:
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6838: in visit_create_table
    processed = self.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6869: in visit_create_column
    text = self.get_column_specification(column, first_pk=first_pk)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/dialects/sqlite/base.py:1703: in get_column_specification
    coltype = self.dialect.type_compiler_instance.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:992: in process
    return type_._compiler_dispatch(self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:136: in _compiler_dispatch
    return visitor.visit_unsupported_compilation(self, err, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:997: in visit_unsupported_compilation
    raise exc.UnsupportedCompilationError(self, element) from err
E   sqlalchemy.exc.UnsupportedCompilationError: Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae35d6ea0> can't render element of type JSONB (Background on this error at: https://sqlalche.me/e/20/l7de)

The above exception was the direct cause of the following exception:
tests/integration/test_lapsi_api.py:31: in client
    Base.metadata.create_all(bind=engine)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/schema.py:5928: in create_all
    bind._run_ddl_visitor(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:3268: in _run_ddl_visitor
    conn._run_ddl_visitor(visitorcallable, element, **kwargs)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:2467: in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:984: in visit_metadata
    self.traverse_single(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:1022: in visit_table
    )._invoke_with(self.connection)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:321: in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1419: in execute
    return meth(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:187: in _execute_on_connection
    return connection._execute_ddl(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1527: in _execute_ddl
    compiled = ddl.compile(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/elements.py:312: in compile
    return self._compiler(dialect, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:76: in _compiler
    return dialect.ddl_compiler(dialect, self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:901: in __init__
    self.string = self.process(self.statement, **compile_kwargs)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6848: in visit_create_table
    raise exc.CompileError(
E   sqlalchemy.exc.CompileError: (in table 'audit_log', column 'vanhat_arvot'): Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae35d6ea0> can't render element of type JSONB
______________ ERROR at setup of test_create_lapsi_missing_fields ______________
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:134: in _compiler_dispatch
    meth = getter(visitor)
           ^^^^^^^^^^^^^^^
E   AttributeError: 'SQLiteTypeCompiler' object has no attribute 'visit_JSONB'. Did you mean: 'visit_JSON'?

The above exception was the direct cause of the following exception:
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6838: in visit_create_table
    processed = self.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6869: in visit_create_column
    text = self.get_column_specification(column, first_pk=first_pk)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/dialects/sqlite/base.py:1703: in get_column_specification
    coltype = self.dialect.type_compiler_instance.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:992: in process
    return type_._compiler_dispatch(self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:136: in _compiler_dispatch
    return visitor.visit_unsupported_compilation(self, err, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:997: in visit_unsupported_compilation
    raise exc.UnsupportedCompilationError(self, element) from err
E   sqlalchemy.exc.UnsupportedCompilationError: Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae35d6ea0> can't render element of type JSONB (Background on this error at: https://sqlalche.me/e/20/l7de)

The above exception was the direct cause of the following exception:
tests/integration/test_lapsi_api.py:31: in client
    Base.metadata.create_all(bind=engine)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/schema.py:5928: in create_all
    bind._run_ddl_visitor(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:3268: in _run_ddl_visitor
    conn._run_ddl_visitor(visitorcallable, element, **kwargs)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:2467: in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:984: in visit_metadata
    self.traverse_single(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:1022: in visit_table
    )._invoke_with(self.connection)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:321: in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1419: in execute
    return meth(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:187: in _execute_on_connection
    return connection._execute_ddl(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1527: in _execute_ddl
    compiled = ddl.compile(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/elements.py:312: in compile
    return self._compiler(dialect, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:76: in _compiler
    return dialect.ddl_compiler(dialect, self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:901: in __init__
    self.string = self.process(self.statement, **compile_kwargs)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6848: in visit_create_table
    raise exc.CompileError(
E   sqlalchemy.exc.CompileError: (in table 'audit_log', column 'vanhat_arvot'): Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae35d6ea0> can't render element of type JSONB
_______________ ERROR at setup of test_get_lapset_without_token ________________
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:134: in _compiler_dispatch
    meth = getter(visitor)
           ^^^^^^^^^^^^^^^
E   AttributeError: 'SQLiteTypeCompiler' object has no attribute 'visit_JSONB'. Did you mean: 'visit_JSON'?

The above exception was the direct cause of the following exception:
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6838: in visit_create_table
    processed = self.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6869: in visit_create_column
    text = self.get_column_specification(column, first_pk=first_pk)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/dialects/sqlite/base.py:1703: in get_column_specification
    coltype = self.dialect.type_compiler_instance.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:992: in process
    return type_._compiler_dispatch(self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:136: in _compiler_dispatch
    return visitor.visit_unsupported_compilation(self, err, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:997: in visit_unsupported_compilation
    raise exc.UnsupportedCompilationError(self, element) from err
E   sqlalchemy.exc.UnsupportedCompilationError: Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae35d6ea0> can't render element of type JSONB (Background on this error at: https://sqlalche.me/e/20/l7de)

The above exception was the direct cause of the following exception:
tests/integration/test_lapsi_api.py:31: in client
    Base.metadata.create_all(bind=engine)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/schema.py:5928: in create_all
    bind._run_ddl_visitor(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:3268: in _run_ddl_visitor
    conn._run_ddl_visitor(visitorcallable, element, **kwargs)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:2467: in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:984: in visit_metadata
    self.traverse_single(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:1022: in visit_table
    )._invoke_with(self.connection)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:321: in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1419: in execute
    return meth(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:187: in _execute_on_connection
    return connection._execute_ddl(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1527: in _execute_ddl
    compiled = ddl.compile(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/elements.py:312: in compile
    return self._compiler(dialect, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:76: in _compiler
    return dialect.ddl_compiler(dialect, self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:901: in __init__
    self.string = self.process(self.statement, **compile_kwargs)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6848: in visit_create_table
    raise exc.CompileError(
E   sqlalchemy.exc.CompileError: (in table 'audit_log', column 'vanhat_arvot'): Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae35d6ea0> can't render element of type JSONB
_________________ ERROR at setup of test_get_lapset_with_token _________________
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:134: in _compiler_dispatch
    meth = getter(visitor)
           ^^^^^^^^^^^^^^^
E   AttributeError: 'SQLiteTypeCompiler' object has no attribute 'visit_JSONB'. Did you mean: 'visit_JSON'?

The above exception was the direct cause of the following exception:
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6838: in visit_create_table
    processed = self.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6869: in visit_create_column
    text = self.get_column_specification(column, first_pk=first_pk)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/dialects/sqlite/base.py:1703: in get_column_specification
    coltype = self.dialect.type_compiler_instance.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:992: in process
    return type_._compiler_dispatch(self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:136: in _compiler_dispatch
    return visitor.visit_unsupported_compilation(self, err, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:997: in visit_unsupported_compilation
    raise exc.UnsupportedCompilationError(self, element) from err
E   sqlalchemy.exc.UnsupportedCompilationError: Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae35d6ea0> can't render element of type JSONB (Background on this error at: https://sqlalche.me/e/20/l7de)

The above exception was the direct cause of the following exception:
tests/integration/test_lapsi_api.py:31: in client
    Base.metadata.create_all(bind=engine)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/schema.py:5928: in create_all
    bind._run_ddl_visitor(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:3268: in _run_ddl_visitor
    conn._run_ddl_visitor(visitorcallable, element, **kwargs)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:2467: in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:984: in visit_metadata
    self.traverse_single(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:1022: in visit_table
    )._invoke_with(self.connection)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:321: in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1419: in execute
    return meth(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:187: in _execute_on_connection
    return connection._execute_ddl(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1527: in _execute_ddl
    compiled = ddl.compile(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/elements.py:312: in compile
    return self._compiler(dialect, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:76: in _compiler
    return dialect.ddl_compiler(dialect, self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:901: in __init__
    self.string = self.process(self.statement, **compile_kwargs)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6848: in visit_create_table
    raise exc.CompileError(
E   sqlalchemy.exc.CompileError: (in table 'audit_log', column 'vanhat_arvot'): Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae35d6ea0> can't render element of type JSONB
___________________ ERROR at setup of test_gdpr_delete_lapsi ___________________
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:134: in _compiler_dispatch
    meth = getter(visitor)
           ^^^^^^^^^^^^^^^
E   AttributeError: 'SQLiteTypeCompiler' object has no attribute 'visit_JSONB'. Did you mean: 'visit_JSON'?

The above exception was the direct cause of the following exception:
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6838: in visit_create_table
    processed = self.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6869: in visit_create_column
    text = self.get_column_specification(column, first_pk=first_pk)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/dialects/sqlite/base.py:1703: in get_column_specification
    coltype = self.dialect.type_compiler_instance.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:992: in process
    return type_._compiler_dispatch(self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:136: in _compiler_dispatch
    return visitor.visit_unsupported_compilation(self, err, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:997: in visit_unsupported_compilation
    raise exc.UnsupportedCompilationError(self, element) from err
E   sqlalchemy.exc.UnsupportedCompilationError: Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae35d6ea0> can't render element of type JSONB (Background on this error at: https://sqlalche.me/e/20/l7de)

The above exception was the direct cause of the following exception:
tests/integration/test_lapsi_api.py:31: in client
    Base.metadata.create_all(bind=engine)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/schema.py:5928: in create_all
    bind._run_ddl_visitor(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:3268: in _run_ddl_visitor
    conn._run_ddl_visitor(visitorcallable, element, **kwargs)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:2467: in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:984: in visit_metadata
    self.traverse_single(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:1022: in visit_table
    )._invoke_with(self.connection)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:321: in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1419: in execute
    return meth(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:187: in _execute_on_connection
    return connection._execute_ddl(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1527: in _execute_ddl
    compiled = ddl.compile(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/elements.py:312: in compile
    return self._compiler(dialect, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:76: in _compiler
    return dialect.ddl_compiler(dialect, self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:901: in __init__
    self.string = self.process(self.statement, **compile_kwargs)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6848: in visit_create_table
    raise exc.CompileError(
E   sqlalchemy.exc.CompileError: (in table 'audit_log', column 'vanhat_arvot'): Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae35d6ea0> can't render element of type JSONB
_______________ ERROR at setup of test_unauthorized_gdpr_delete ________________
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:134: in _compiler_dispatch
    meth = getter(visitor)
           ^^^^^^^^^^^^^^^
E   AttributeError: 'SQLiteTypeCompiler' object has no attribute 'visit_JSONB'. Did you mean: 'visit_JSON'?

The above exception was the direct cause of the following exception:
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6838: in visit_create_table
    processed = self.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6869: in visit_create_column
    text = self.get_column_specification(column, first_pk=first_pk)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/dialects/sqlite/base.py:1703: in get_column_specification
    coltype = self.dialect.type_compiler_instance.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:992: in process
    return type_._compiler_dispatch(self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:136: in _compiler_dispatch
    return visitor.visit_unsupported_compilation(self, err, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:997: in visit_unsupported_compilation
    raise exc.UnsupportedCompilationError(self, element) from err
E   sqlalchemy.exc.UnsupportedCompilationError: Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae35d6ea0> can't render element of type JSONB (Background on this error at: https://sqlalche.me/e/20/l7de)

The above exception was the direct cause of the following exception:
tests/integration/test_lapsi_api.py:31: in client
    Base.metadata.create_all(bind=engine)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/schema.py:5928: in create_all
    bind._run_ddl_visitor(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:3268: in _run_ddl_visitor
    conn._run_ddl_visitor(visitorcallable, element, **kwargs)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:2467: in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:984: in visit_metadata
    self.traverse_single(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:1022: in visit_table
    )._invoke_with(self.connection)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:321: in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1419: in execute
    return meth(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:187: in _execute_on_connection
    return connection._execute_ddl(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1527: in _execute_ddl
    compiled = ddl.compile(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/elements.py:312: in compile
    return self._compiler(dialect, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:76: in _compiler
    return dialect.ddl_compiler(dialect, self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:901: in __init__
    self.string = self.process(self.statement, **compile_kwargs)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6848: in visit_create_table
    raise exc.CompileError(
E   sqlalchemy.exc.CompileError: (in table 'audit_log', column 'vanhat_arvot'): Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae35d6ea0> can't render element of type JSONB
_____________________ ERROR at setup of test_search_lapset _____________________
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:134: in _compiler_dispatch
    meth = getter(visitor)
           ^^^^^^^^^^^^^^^
E   AttributeError: 'SQLiteTypeCompiler' object has no attribute 'visit_JSONB'. Did you mean: 'visit_JSON'?

The above exception was the direct cause of the following exception:
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6838: in visit_create_table
    processed = self.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6869: in visit_create_column
    text = self.get_column_specification(column, first_pk=first_pk)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/dialects/sqlite/base.py:1703: in get_column_specification
    coltype = self.dialect.type_compiler_instance.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:992: in process
    return type_._compiler_dispatch(self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:136: in _compiler_dispatch
    return visitor.visit_unsupported_compilation(self, err, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:997: in visit_unsupported_compilation
    raise exc.UnsupportedCompilationError(self, element) from err
E   sqlalchemy.exc.UnsupportedCompilationError: Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae35d6ea0> can't render element of type JSONB (Background on this error at: https://sqlalche.me/e/20/l7de)

The above exception was the direct cause of the following exception:
tests/integration/test_lapsi_api.py:31: in client
    Base.metadata.create_all(bind=engine)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/schema.py:5928: in create_all
    bind._run_ddl_visitor(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:3268: in _run_ddl_visitor
    conn._run_ddl_visitor(visitorcallable, element, **kwargs)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:2467: in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:984: in visit_metadata
    self.traverse_single(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:1022: in visit_table
    )._invoke_with(self.connection)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:321: in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1419: in execute
    return meth(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:187: in _execute_on_connection
    return connection._execute_ddl(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1527: in _execute_ddl
    compiled = ddl.compile(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/elements.py:312: in compile
    return self._compiler(dialect, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:76: in _compiler
    return dialect.ddl_compiler(dialect, self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:901: in __init__
    self.string = self.process(self.statement, **compile_kwargs)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6848: in visit_create_table
    raise exc.CompileError(
E   sqlalchemy.exc.CompileError: (in table 'audit_log', column 'vanhat_arvot'): Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae35d6ea0> can't render element of type JSONB
_____________________ ERROR at setup of test_update_lapsi ______________________
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:134: in _compiler_dispatch
    meth = getter(visitor)
           ^^^^^^^^^^^^^^^
E   AttributeError: 'SQLiteTypeCompiler' object has no attribute 'visit_JSONB'. Did you mean: 'visit_JSON'?

The above exception was the direct cause of the following exception:
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6838: in visit_create_table
    processed = self.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6869: in visit_create_column
    text = self.get_column_specification(column, first_pk=first_pk)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/dialects/sqlite/base.py:1703: in get_column_specification
    coltype = self.dialect.type_compiler_instance.process(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:992: in process
    return type_._compiler_dispatch(self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:136: in _compiler_dispatch
    return visitor.visit_unsupported_compilation(self, err, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:997: in visit_unsupported_compilation
    raise exc.UnsupportedCompilationError(self, element) from err
E   sqlalchemy.exc.UnsupportedCompilationError: Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae35d6ea0> can't render element of type JSONB (Background on this error at: https://sqlalche.me/e/20/l7de)

The above exception was the direct cause of the following exception:
tests/integration/test_lapsi_api.py:31: in client
    Base.metadata.create_all(bind=engine)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/schema.py:5928: in create_all
    bind._run_ddl_visitor(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:3268: in _run_ddl_visitor
    conn._run_ddl_visitor(visitorcallable, element, **kwargs)
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:2467: in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:984: in visit_metadata
    self.traverse_single(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:661: in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:1022: in visit_table
    )._invoke_with(self.connection)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:321: in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1419: in execute
    return meth(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:187: in _execute_on_connection
    return connection._execute_ddl(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/engine/base.py:1527: in _execute_ddl
    compiled = ddl.compile(
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/elements.py:312: in compile
    return self._compiler(dialect, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py:76: in _compiler
    return dialect.ddl_compiler(dialect, self, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:901: in __init__
    self.string = self.process(self.statement, **compile_kwargs)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:947: in process
    return obj._compiler_dispatch(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py:138: in _compiler_dispatch
    return meth(self, **kw)  # type: ignore  # noqa: E501
           ^^^^^^^^^^^^^^^^
/home/openhands/.local/lib/python3.12/site-packages/sqlalchemy/sql/compiler.py:6848: in visit_create_table
    raise exc.CompileError(
E   sqlalchemy.exc.CompileError: (in table 'audit_log', column 'vanhat_arvot'): Compiler <sqlalchemy.dialects.sqlite.base.SQLiteTypeCompiler object at 0x71dae35d6ea0> can't render element of type JSONB
=================================== FAILURES ===================================
_____________________ test_ratio_calculation_within_limits _____________________
tests/unit/test_ratio_calculator.py:192: in test_ratio_calculation_within_limits
    assert tilanne.raja_ylittynyt == False
E   AssertionError: assert True == False
E    +  where True = RyhmanTilanne(ryhma='TestGroup', lapsi_maara=9, henkilosto_maara=2, suhde=4.5, raja_ylittynyt=True, alle_3v_maara=9, yli_3v_maara=0).raja_ylittynyt
=============================== warnings summary ===============================
src/core/config.py:8
  /workspace/project/workspace/src/core/config.py:8: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.12/migration/
    class Settings(BaseSettings):

src/core/database.py:9
  /workspace/project/workspace/src/core/database.py:9: MovedIn20Warning: The ``declarative_base()`` function is now available as sqlalchemy.orm.declarative_base(). (deprecated since: 2.0) (Background on SQLAlchemy 2.0 at: https://sqlalche.me/e/b8d9)
    Base = declarative_base()

../../../home/openhands/.local/lib/python3.12/site-packages/passlib/utils/__init__.py:854
  /home/openhands/.local/lib/python3.12/site-packages/passlib/utils/__init__.py:854: DeprecationWarning: 'crypt' is deprecated and slated for removal in Python 3.13
    from crypt import crypt as _crypt

src/schemas/henkilo.py:12
  /workspace/project/workspace/src/schemas/henkilo.py:12: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.12/migration/
    class HenkilostoRyhma(HenkilostoRyhmaBase):

src/schemas/henkilo.py:36
  /workspace/project/workspace/src/schemas/henkilo.py:36: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.12/migration/
    class Henkilo(HenkilostoBase):

src/schemas/henkilo.py:46
  /workspace/project/workspace/src/schemas/henkilo.py:46: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.12/migration/
    class HenkilostoList(BaseModel):

src/schemas/henkilo.py:65
  /workspace/project/workspace/src/schemas/henkilo.py:65: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.12/migration/
    class CurrentUser(BaseModel):

src/schemas/lapsi.py:14
  /workspace/project/workspace/src/schemas/lapsi.py:14: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.12/migration/
    class Vanhempi(VanhempiBase):

src/schemas/lapsi.py:42
  /workspace/project/workspace/src/schemas/lapsi.py:42: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.12/migration/
    class Lapsi(LapsiBase):

src/schemas/lapsi.py:53
  /workspace/project/workspace/src/schemas/lapsi.py:53: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.12/migration/
    class LapsiList(BaseModel):

src/schemas/kirjautuminen.py:14
  /workspace/project/workspace/src/schemas/kirjautuminen.py:14: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.12/migration/
    class Kirjautuminen(KirjautuminenBase):

src/schemas/kirjautuminen.py:22
  /workspace/project/workspace/src/schemas/kirjautuminen.py:22: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.12/migration/
    class KirjautuminenWithDetails(Kirjautuminen):

src/schemas/kirjautuminen.py:29
  /workspace/project/workspace/src/schemas/kirjautuminen.py:29: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.12/migration/
    class PaikallaOleva(BaseModel):

src/schemas/vasu.py:16
  /workspace/project/workspace/src/schemas/vasu.py:16: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.12/migration/
    class VasuSuunnitelma(VasuSuunnitelmaBase):

src/schemas/vasu.py:27
  /workspace/project/workspace/src/schemas/vasu.py:27: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.12/migration/
    class VasuSuunnitelmaWithDetails(VasuSuunnitelma):

src/main.py:29
  /workspace/project/workspace/src/main.py:29: DeprecationWarning: 
          on_event is deprecated, use lifespan event handlers instead.
  
          Read more about it in the
          [FastAPI docs for Lifespan Events](https://fastapi.tiangolo.com/advanced/events/).
          
    @app.on_event("startup")

../../../home/openhands/.local/lib/python3.12/site-packages/fastapi/applications.py:4599
  /home/openhands/.local/lib/python3.12/site-packages/fastapi/applications.py:4599: DeprecationWarning: 
          on_event is deprecated, use lifespan event handlers instead.
  
          Read more about it in the
          [FastAPI docs for Lifespan Events](https://fastapi.tiangolo.com/advanced/events/).
          
    return self.router.on_event(event_type)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/unit/test_ratio_calculator.py::test_ratio_calculation_within_limits
ERROR tests/integration/test_kirjautuminen_api.py::test_check_in_child - sqla...
ERROR tests/integration/test_kirjautuminen_api.py::test_duplicate_check_in_prevention
ERROR tests/integration/test_kirjautuminen_api.py::test_check_out_after_check_in
ERROR tests/integration/test_kirjautuminen_api.py::test_get_attendance_by_date
ERROR tests/integration/test_kirjautuminen_api.py::test_get_child_attendance_history
ERROR tests/integration/test_kirjautuminen_api.py::test_get_group_ratio_status
ERROR tests/integration/test_kirjautuminen_api.py::test_get_all_groups_ratio_status
ERROR tests/integration/test_kirjautuminen_api.py::test_unauthorized_access
ERROR tests/integration/test_kirjautuminen_api.py::test_check_in_nonexistent_child
ERROR tests/integration/test_lapsi_api.py::test_create_lapsi_valid_data - sql...
ERROR tests/integration/test_lapsi_api.py::test_create_lapsi_missing_fields
ERROR tests/integration/test_lapsi_api.py::test_get_lapset_without_token - sq...
ERROR tests/integration/test_lapsi_api.py::test_get_lapset_with_token - sqlal...
ERROR tests/integration/test_lapsi_api.py::test_gdpr_delete_lapsi - sqlalchem...
ERROR tests/integration/test_lapsi_api.py::test_unauthorized_gdpr_delete - sq...
ERROR tests/integration/test_lapsi_api.py::test_search_lapset - sqlalchemy.ex...
ERROR tests/integration/test_lapsi_api.py::test_update_lapsi - sqlalchemy.exc...
============= 1 failed, 3 passed, 17 warnings, 17 errors in 10.90s =============
