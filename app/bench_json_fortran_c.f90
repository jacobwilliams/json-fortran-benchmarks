program bench_json_fortran_c
    !! json-fortran, using string_to_real_mode=2 (C strtod for string to real conversion).

    use bench_utils
    use json_module, only: json_file

    implicit none

    logical :: ok

    call bench_init()
    do while (bench_continue())
        block
            type(json_file) :: f
            call f%initialize(string_to_real_mode=2)
            call bench_start()
            call f%load(bench_file)
            call bench_stop()
            ok = .not. f%failed()
            call f%destroy()
        end block
        if (.not. ok) call bench_fail('json_fortran_c', 'error parsing JSON file')
    end do
    call bench_report('json_fortran_c')

end program bench_json_fortran_c
