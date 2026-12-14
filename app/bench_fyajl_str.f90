program bench_fyajl_str
    !! fyajl: a streaming (SAX-style) parser. The callbacks only count the
    !! events, so unlike the other libraries no JSON tree is built.
    !! The entire file is read into a string, which is then parsed with
    !! `parse_string` (both steps are timed).

    use bench_utils
    use fyajl_parser_type, only: fyajl_parser, FYAJL_STATUS_OK
    use fyajl_callbacks_module, only: counting_callbacks

    implicit none

    logical :: ok
    integer :: istat
    character(len=:),allocatable :: msg, str

    call bench_init()
    do while (bench_continue())
        block
            type(fyajl_parser) :: parser
            type(counting_callbacks),target :: callbacks
            call bench_start()
            call parser%init(callbacks)
            call bench_read_whole_file(bench_file, str, istat)
            if (istat == 0) call parser%parse_string(str, istat)
            call bench_stop()
            ok = istat == FYAJL_STATUS_OK .and. callbacks%n_events > 0
            if (.not. ok) msg = parser%get_error()
        end block
        if (allocated(str)) deallocate(str)
        if (.not. ok) then
            if (.not. allocated(msg)) msg = 'error parsing JSON file'
            call bench_fail('fyajl_str', msg)
        end if
    end do
    call bench_report('fyajl_str')

end program bench_fyajl_str
