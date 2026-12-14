program bench_fyajl
    !! fyajl: a streaming (SAX-style) parser. The callbacks only count the
    !! events, so unlike the other libraries no JSON tree is built.

    use bench_utils
    use fyajl_parser_type, only: fyajl_parser, FYAJL_STATUS_OK
    use fyajl_callbacks_module, only: counting_callbacks

    implicit none

    logical :: ok
    integer :: iunit, istat
    character(len=:),allocatable :: msg

    call bench_init()
    do while (bench_continue())
        block
            type(fyajl_parser) :: parser
            type(counting_callbacks),target :: callbacks
            call bench_start()
            call parser%init(callbacks)
            open(newunit=iunit, file=bench_file, status='OLD', action='READ', &
                 form='UNFORMATTED', access='STREAM', iostat=istat)
            if (istat == 0) then
                call parser%parse_unit(iunit, istat)
                close(iunit)
            end if
            call bench_stop()
            ok = istat == FYAJL_STATUS_OK .and. callbacks%n_events > 0
            if (.not. ok) msg = parser%get_error()
        end block
        if (.not. ok) then
            if (.not. allocated(msg)) msg = 'error parsing JSON file'
            call bench_fail('fyajl', msg)
        end if
    end do
    call bench_report('fyajl')

end program bench_fyajl
