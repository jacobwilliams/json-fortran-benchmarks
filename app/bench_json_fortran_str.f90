program bench_json_fortran_str
    !! json-fortran, using string_to_real_mode=1 (Fortran routines for string to real conversion).
    !! The entire file is read into a string, which is then parsed with `deserialize`
    !! (both steps are timed).

    use bench_utils
    use json_module, only: json_file

    implicit none

    logical :: ok
    integer :: istat
    character(len=:),allocatable :: str

    call bench_init()
    do while (bench_continue())
        block
            type(json_file) :: f
            call f%initialize(string_to_real_mode=1)
            call bench_start()
            call bench_read_whole_file(bench_file, str, istat)
            if (istat == 0) call f%deserialize(str)
            call bench_stop()
            ok = istat == 0 .and. .not. f%failed()
            call f%destroy()
        end block
        if (allocated(str)) deallocate(str)
        if (.not. ok) call bench_fail('json_fortran_str', 'error parsing JSON file')
    end do
    call bench_report('json_fortran_str')

end program bench_json_fortran_str
