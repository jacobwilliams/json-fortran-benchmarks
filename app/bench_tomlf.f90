program bench_tomlf
    !! toml-f (using the JSON lexer from the toml-f test suite)

    use bench_utils
    use tomlf_test_module
    use tomlf_type, only: toml_table
    use tomlf_error, only: toml_error

    implicit none

    logical :: ok
    character(len=:),allocatable :: msg

    call bench_init()
    do while (bench_continue())
        block
            type(toml_table),allocatable :: table
            type(toml_error),allocatable :: error
            call bench_start()
            call json_load_file(table, bench_file, error=error)
            call bench_stop()
            ok = allocated(table) .and. .not. allocated(error)
            if (allocated(error)) msg = error%message
        end block
        if (.not. ok) then
            if (.not. allocated(msg)) msg = 'error parsing JSON file'
            call bench_fail('tomlf', msg)
        end if
    end do
    call bench_report('tomlf')

end program bench_tomlf
