program fyajl_test

    use fyajl_parser_type, only: fyajl_parser, FYAJL_STATUS_OK
    use fyajl_callbacks_module, only: counting_callbacks
    use iso_fortran_env, only: int64,real64

    implicit none

    type(fyajl_parser) :: parser
    type(counting_callbacks),target :: callbacks
    integer :: iunit, istat
    integer(int64) :: start, finish, count_rate

    call system_clock(start, count_rate)
    call parser%init(callbacks)
    open(newunit=iunit, file='canada.json', status='OLD', action='READ', &
         form='UNFORMATTED', access='STREAM')
    call parser%parse_unit(iunit, istat)
    close(iunit)
    call system_clock(finish)

    write(*,'(A30,1X,F7.4,1X,A)') 'fyajl : ', (finish-start)/real(count_rate,real64), ' seconds'

    if (istat /= FYAJL_STATUS_OK) then
        write(*,*) parser%get_error()
        error stop 'error parsing JSON file'
    end if

end program fyajl_test
