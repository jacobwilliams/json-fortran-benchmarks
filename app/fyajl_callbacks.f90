module fyajl_callbacks_module
    !! Minimal SAX callbacks for fyajl: just count the events.
    !! (fyajl is a streaming parser and does not build a JSON tree)

    use fyajl_parser_type, only: fyajl_callbacks
    use iso_fortran_env, only: int64, real64

    implicit none

    private

    type, extends(fyajl_callbacks), public :: counting_callbacks
        integer(int64) :: n_events = 0
    contains
        procedure :: start_object => count_no_args
        procedure :: end_object   => count_no_args
        procedure :: null_value   => count_no_args
        procedure :: start_array  => count_no_args
        procedure :: end_array    => count_no_args
        procedure :: member_name  => count_string
        procedure :: string_value => count_string
        procedure :: logical_value => count_logical
        procedure :: integer_value => count_integer
        procedure :: real_value   => count_real
    end type counting_callbacks

contains

    subroutine count_no_args(this, message)
        class(counting_callbacks), intent(inout) :: this
        character(:), allocatable, intent(out) :: message
        this%n_events = this%n_events + 1
    end subroutine count_no_args

    subroutine count_string(this, value, message)
        class(counting_callbacks), intent(inout) :: this
        character(*), intent(in) :: value
        character(:), allocatable, intent(out) :: message
        this%n_events = this%n_events + 1
    end subroutine count_string

    subroutine count_logical(this, value, message)
        class(counting_callbacks), intent(inout) :: this
        logical, intent(in) :: value
        character(:), allocatable, intent(out) :: message
        this%n_events = this%n_events + 1
    end subroutine count_logical

    subroutine count_integer(this, value, message)
        class(counting_callbacks), intent(inout) :: this
        integer(int64), intent(in) :: value
        character(:), allocatable, intent(out) :: message
        this%n_events = this%n_events + 1
    end subroutine count_integer

    subroutine count_real(this, value, message)
        class(counting_callbacks), intent(inout) :: this
        real(real64), intent(in) :: value
        character(:), allocatable, intent(out) :: message
        this%n_events = this%n_events + 1
    end subroutine count_real

end module fyajl_callbacks_module
