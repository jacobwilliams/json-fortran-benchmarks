!*****************************************************************************************
!>
!  Shared timing harness for the `bench_*` programs.
!
!  Each benchmark program is called as:
!
!     bench_<lib> <file> [min_time] [min_reps] [max_reps]
!
!  The parse is repeated until it has been run at least `min_reps` times *and*
!  the accumulated parse time is at least `min_time` seconds (or `max_reps` is hit).
!  Only the parse itself is timed (setup/cleanup is outside the timed region).
!
!  The result is written as a single machine readable line:
!
!     RESULT <lib> <nreps> <median_sec> <min_sec>
!
!  If the parse fails, a line `FAIL <lib> <message>` is written and the
!  program stops with a nonzero exit code.

module bench_utils

    use iso_fortran_env, only: int64, real64, output_unit

    implicit none

    private

    public :: bench_init, bench_continue, bench_start, bench_stop, bench_report, bench_fail
    public :: bench_read_whole_file

    character(len=:),allocatable,public :: bench_file  !! the JSON file to parse

    real(real64) :: min_time = 1.0_real64  !! minimum total time to spend [sec]
    integer :: min_reps = 3                !! minimum number of repetitions
    integer :: max_reps = 10000            !! maximum number of repetitions

    integer :: n = 0                       !! number of timed repetitions so far
    real(real64),dimension(:),allocatable :: times  !! time of each repetition [sec]
    real(real64) :: total = 0.0_real64     !! accumulated time [sec]
    integer(int64) :: t0 = 0, rate = 1

contains

    subroutine bench_init()
        !! read the command line arguments.

        integer :: nargs, ilen, istat
        character(len=64) :: arg

        nargs = command_argument_count()
        if (nargs < 1) error stop 'usage: bench_<lib> <file> [min_time] [min_reps] [max_reps]'

        call get_command_argument(1, length=ilen)
        allocate(character(len=ilen) :: bench_file)
        call get_command_argument(1, bench_file)

        if (nargs >= 2) then
            call get_command_argument(2, arg); read(arg,*,iostat=istat) min_time
        end if
        if (nargs >= 3) then
            call get_command_argument(3, arg); read(arg,*,iostat=istat) min_reps
        end if
        if (nargs >= 4) then
            call get_command_argument(4, arg); read(arg,*,iostat=istat) max_reps
        end if

        n = 0
        total = 0.0_real64
        allocate(times(64))

    end subroutine bench_init

    logical function bench_continue()
        !! true if another repetition should be run.
        bench_continue = n < max_reps .and. (n < min_reps .or. total < min_time)
    end function bench_continue

    subroutine bench_start()
        !! start the timer
        call system_clock(t0, rate)
    end subroutine bench_start

    subroutine bench_stop()
        !! stop the timer and record the time.
        integer(int64) :: t1
        real(real64) :: dt
        real(real64),dimension(:),allocatable :: tmp

        call system_clock(t1)
        dt = real(t1-t0, real64) / real(rate, real64)

        n = n + 1
        if (n > size(times)) then
            allocate(tmp(2*size(times)))
            tmp(1:size(times)) = times
            call move_alloc(tmp, times)
        end if
        times(n) = dt
        total = total + dt

    end subroutine bench_stop

    subroutine bench_report(lib)
        !! write the results line.
        character(len=*),intent(in) :: lib
        real(real64),dimension(:),allocatable :: t
        real(real64) :: med

        if (n < 1) error stop 'no repetitions were run'
        t = times(1:n)
        call sort(t)
        if (mod(n,2) == 1) then
            med = t(n/2+1)
        else
            med = 0.5_real64 * (t(n/2) + t(n/2+1))
        end if
        write(output_unit,'(A,1X,A,1X,I0,1X,ES14.6,1X,ES14.6)') 'RESULT', lib, n, med, t(1)

    end subroutine bench_report

    subroutine bench_fail(lib, msg)
        !! report a parse failure and stop.
        character(len=*),intent(in) :: lib, msg
        write(output_unit,'(A,1X,A,1X,A)') 'FAIL', lib, msg
        error stop 1
    end subroutine bench_fail

    subroutine bench_read_whole_file(filename, str, istat)
        !! read the entire file into a string (unformatted stream, one `read`).
        character(len=*),intent(in) :: filename
        character(len=:),allocatable,intent(out) :: str
        integer,intent(out) :: istat
        integer :: iunit, filesize

        open(newunit=iunit, file=filename, status='OLD', action='READ', &
             form='UNFORMATTED', access='STREAM', iostat=istat)
        if (istat /= 0) return
        inquire(unit=iunit, size=filesize, iostat=istat)
        if (istat == 0) then
            allocate(character(len=filesize) :: str)
            read(iunit, pos=1, iostat=istat) str
        end if
        close(iunit)

    end subroutine bench_read_whole_file

    pure subroutine sort(a)
        !! simple insertion sort (n is small).
        real(real64),dimension(:),intent(inout) :: a
        integer :: i, j
        real(real64) :: x
        do i = 2, size(a)
            x = a(i)
            j = i - 1
            do while (j >= 1)
                if (a(j) <= x) exit
                a(j+1) = a(j)
                j = j - 1
            end do
            a(j+1) = x
        end do
    end subroutine sort

end module bench_utils
!*****************************************************************************************
