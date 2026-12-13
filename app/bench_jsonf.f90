program bench_jsonf
    !! jsonf. Note: needs to be compiled with `-fno-tree-pta` when optimizations
    !! are enabled with gfortran (see README).

    use bench_utils
    use jsonf, only: json_t

    implicit none

    logical :: ok

    call bench_init()
    do while (bench_continue())
        block
            type(json_t) :: json
            call bench_start()
            call json%read_file(bench_file)
            call bench_stop()
            ok = json%is_ok
        end block
        if (.not. ok) call bench_fail('jsonf', 'error parsing JSON file')
    end do
    call bench_report('jsonf')

end program bench_jsonf
