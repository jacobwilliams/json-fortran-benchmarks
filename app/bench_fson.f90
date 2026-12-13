program bench_fson
    !! fson (note: fson calls `exit(1)` on a parse error)

    use bench_utils
    use fson

    implicit none

    type(fson_value),pointer :: value

    call bench_init()
    do while (bench_continue())
        call bench_start()
        value => fson_parse(bench_file)
        call bench_stop()
        if (.not. associated(value)) call bench_fail('fson', 'error parsing JSON file')
        call fson_destroy(value)
    end do
    call bench_report('fson')

end program bench_fson
