program bench_rojff

    use bench_utils
    use rojff, only: fallible_json_value_t, parse_json_from_file

    implicit none

    logical :: ok

    call bench_init()
    do while (bench_continue())
        block
            type(fallible_json_value_t) :: parsed_json
            call bench_start()
            parsed_json = parse_json_from_file(bench_file)
            call bench_stop()
            ok = .not. parsed_json%failed()
        end block
        if (.not. ok) call bench_fail('rojff', 'error parsing JSON file')
    end do
    call bench_report('rojff')

end program bench_rojff
