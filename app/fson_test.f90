! fson test program. The fson library itself (commit 16731d9, v1.0.5) is in src/fson.f90

program fson_test

    use fson
    use iso_fortran_env, only: int64,real64

    type(fson_value), pointer :: value
    integer(int64) :: start, finish, count_rate

    call system_clock(start, count_rate)
    value => fson_parse('canada.json')
    call system_clock(finish)

    write(*,'(A30,1X,F7.4,1X,A)') 'fson : ', (finish-start)/real(count_rate,real64), ' seconds'

end program fson_test
