program bench_jonquil

    use bench_utils
    use jonquil, only: json_value, json_error, json_load

    implicit none

    logical :: ok
    character(len=:),allocatable :: msg

    call bench_init()
    do while (bench_continue())
        block
            class(json_value),allocatable :: data
            type(json_error),allocatable :: error
            call bench_start()
            call json_load(data, bench_file, error=error)
            call bench_stop()
            ok = allocated(data) .and. .not. allocated(error)
            if (allocated(error)) msg = error%message
        end block
        if (.not. ok) then
            if (.not. allocated(msg)) msg = 'error parsing JSON file'
            call bench_fail('jonquil', msg)
        end if
    end do
    call bench_report('jonquil')

end program bench_jonquil
