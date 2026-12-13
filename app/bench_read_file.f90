program bench_read_file
    !! baseline: time to read the entire file into a `character(len=:),allocatable` string.

    use bench_utils

    implicit none

    character(len=:),allocatable :: str
    integer :: iunit, istat, filesize

    call bench_init()
    do while (bench_continue())
        call bench_start()
        open(newunit=iunit, file=bench_file, status='OLD', form='UNFORMATTED', &
             access='STREAM', iostat=istat)
        if (istat==0) then
            inquire(file=bench_file, size=filesize)
            allocate(character(len=filesize) :: str)
            read(iunit, pos=1, iostat=istat) str
            close(iunit)
        end if
        call bench_stop()
        if (istat/=0) call bench_fail('read_file', 'error reading file')
        deallocate(str)
    end do
    call bench_report('read_file')

end program bench_read_file
