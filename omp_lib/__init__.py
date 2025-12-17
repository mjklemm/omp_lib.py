####################################################################
# Copyright (c) 1997-2025 OpenMP Architecture Review Board.        #
#                                                                  #
# Permission to copy without fee all or part of this material is   #
# granted, provided the OpenMP Architecture Review Board copyright #
# notice appears. Notice is given that copying is by permission of #
# the OpenMP Architecture Review Board.                            #
####################################################################

"""
This module provides stub implementations for OpenMP runtime library functions,
mirroring the behavior of the C stubs in stubs.c from the OpenMP sources.

These stubs simulate a single-threaded environment, consistent with an
application compiled without OpenMP support.
"""

from typing import Any


def _warn(message: str) -> None:
    from sys import stderr
    print(f'omp: warning: {message}', file=stderr)


def _error(message: str) -> None:
    from sys import stderr
    print(f'omp: error: {message}', file=stderr)
    exit(1)


class openmp:
    """
    A "do nothing" OpenMP context manager for 'with' statements that
    ignores the passed directives to emulate OpenMP behavior with just
    one thread and with a serial stub library.
    """

    def __init__(self, directive: str):
        """
        Initialize the no-op OpenMP block
        """
        _warn(f"Ignoring directive '{directive}'")

    def __enter__(self):
        """
        
        :return: 
        """
        return self

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        """
        Exit the OpenMP 'with' block.
        :param exc_type:
        :param exc_val:
        :param exc_tb:
        :return:
        """
        pass


class omp_lock_t:
    """
    A stub class to represent an OpenMP simple lock (omp_lock_t).
    In this single-threaded stub, it just holds a boolean locked state.
    """

    def __init__(self):
        self.locked = False


class omp_nest_lock_t:
    """
    A stub class to represent an OpenMP nestable lock (omp_nest_lock_t).
    It holds the lock owner and nesting count. Since this is a single-threaded
    stub, the owner is always the same "thread" (ID 0).
    """

    def __init__(self):
        self.owner = -1  # -1 for no owner, 0 for the single thread
        self.count = 0


def omp_set_num_threads(num_threads: int) -> None:
    """
    In a real OpenMP context, this sets the number of threads to use for
    subsequent parallel regions.
    This stub implementation does nothing.
    """
    pass


def omp_get_num_threads() -> int:
    """
    In a real OpenMP context, this returns the number of threads in the
    current team.
    This stub always returns 1, simulating a single-threaded environment.
    """
    return 1


def omp_get_max_threads() -> int:
    """
    In a real OpenMP context, this returns an upper bound on the number of
    threads that could be used to form a new team.
    This stub always returns 1.
    """
    return 1


def omp_get_thread_num() -> int:
    """
    In a real OpenMP context, this returns the thread number, within the
    current team, of the calling thread.
    This stub always returns 0, as it's the only thread.
    """
    return 0


def omp_get_num_procs() -> int:
    """
    In a real OpenMP context, this returns the number of available processors.
    This stub always returns 1.
    """
    return 1


def omp_in_parallel() -> bool:
    """
    In a real OpenMP context, this returns True if the calling thread is in a
    parallel region, and False otherwise.
    This stub always returns False.
    """
    return False


def omp_set_dynamic(dynamic_threads: int) -> None:
    """
    In a real OpenMP context, this enables or disables dynamic adjustment of
    the number of threads.
    This stub implementation does nothing.
    """
    pass


def omp_get_dynamic() -> bool:
    """
    In a real OpenMP context, this returns whether dynamic thread adjustment
    is enabled.
    This stub always returns False.
    """
    return False


def omp_set_nested(nested: int) -> None:
    """
    In a real OpenMP context, this enables or disables nested parallelism.
    This stub implementation does nothing.
    """
    pass


def omp_get_nested() -> bool:
    """
    In a real OpenMP context, this returns whether nested parallelism is enabled.
    This stub always returns False.
    """
    return False


def omp_init_lock(lock: omp_lock_t) -> None:
    """
    Initializes a simple lock.
    """
    if isinstance(lock, omp_lock_t):
        lock.locked = False


def omp_destroy_lock(lock: omp_lock_t) -> None:
    """
    Destroys a simple lock. This stub just re-initializes it.
    """
    if isinstance(lock, omp_lock_t):
        lock.locked = False


def omp_set_lock(lock: omp_lock_t) -> None:
    """
    Waits until a simple lock is available and then sets it.
    In this stub, it just sets the lock.
    """
    if isinstance(lock, omp_lock_t):
        lock.locked = True


def omp_unset_lock(lock: omp_lock_t) -> None:
    """
    Unsets a simple lock.
    """
    if isinstance(lock, omp_lock_t):
        lock.locked = False


def omp_test_lock(lock: omp_lock_t) -> bool:
    """
    Tests a simple lock. Returns True if the lock was set, False otherwise.
    """
    if not isinstance(lock, omp_lock_t):
        return False
    if lock.locked:
        return False
    lock.locked = True
    return True


# --- Nestable lock functions ---

def omp_init_nest_lock(lock: omp_nest_lock_t) -> None:
    """
    Initializes a nestable lock.
    """
    if isinstance(lock, omp_nest_lock_t):
        lock.owner = -1
        lock.count = 0


def omp_destroy_nest_lock(lock: omp_nest_lock_t) -> None:
    """
    Destroys a nestable lock. This stub just re-initializes it.
    """
    if isinstance(lock, omp_nest_lock_t):
        lock.owner = -1
        lock.count = 0


def omp_set_nest_lock(lock: omp_nest_lock_t) -> None:
    """
    Waits until a nestable lock is available and then sets it.
    """
    if isinstance(lock, omp_nest_lock_t):
        # Since this is single-threaded, we are always the owner.
        lock.owner = 0
        lock.count += 1


def omp_unset_nest_lock(lock: omp_nest_lock_t) -> None:
    """
    Unsets a nestable lock.
    """
    if isinstance(lock, omp_nest_lock_t):
        lock.count -= 1
        if lock.count == 0:
            lock.owner = -1


def omp_test_nest_lock(lock: omp_nest_lock_t) -> int:
    """
    Tests a nestable lock. Returns the new nesting count if the lock was
    acquired, and 0 otherwise.
    """
    if not isinstance(lock, omp_nest_lock_t):
        return 0

    # If not owned, acquire it.
    if lock.owner == -1:
        lock.owner = 0
        lock.count = 1
        return 1

    # If owned by us (always true in this stub), increment count.
    if lock.owner == 0:
        lock.count += 1
        return lock.count

    return 0  # Should not be reached in this stub


# --- Timing functions ---

def omp_get_wtime() -> float:
    """
    Returns a wall-clock time in seconds.
    """
    import time
    return time.time()


def omp_get_wtick() -> float:
    """
    Returns the precision of the timer used by omp_get_wtime().
    This stub returns 1.0e-6 for microsecond precision, similar to gettimeofday.
    """
    return 1.0e-6


# --- Schedule functions ---

def omp_set_schedule(kind: Any, chunk_size: int) -> None:
    """
    Sets the schedule for `omp for` and `omp parallel for` directives.
    This stub implementation does nothing.
    """
    pass


def omp_get_schedule(kind: Any, chunk_size: int) -> None:
    """
    Gets the schedule for `omp for` and `omp parallel for` directives.
    This stub implementation does nothing, as there is no schedule to get.
    """
    pass


# --- Thread and Level functions ---

def omp_get_thread_limit() -> int:
    """
    Returns the maximum number of threads available to the program.
    This stub always returns 1.
    """
    return 1


def omp_set_max_active_levels(max_levels: int) -> None:
    """
    Sets the maximum number of nested active parallel regions.
    This stub implementation does nothing.
    """
    pass


def omp_get_max_active_levels() -> int:
    """
    Returns the maximum number of nested active parallel regions.
    This stub always returns 1.
    """
    return 1


def omp_get_level() -> int:
    """
    Returns the number of nested parallel regions enclosing the current task.
    This stub always returns 0.
    """
    return 0


def omp_get_ancestor_thread_num(level: int) -> int:
    """
    Returns the thread number of the ancestor at a given level.
    This stub always returns 0.
    """
    return 0


def omp_get_team_size(level: int) -> int:
    """
    Returns the size of the thread team at a given level.
    This stub always returns 1.
    """
    return 1


def omp_get_active_level() -> int:
    """
    Returns the number of active, nested parallel regions.
    This stub always returns 0.
    """
    return 0


def omp_in_final() -> bool:
    """
    Returns True if the current task is in a final task region.
    This stub always returns False.
    """
    return False


# --- Device and Memory functions ---

def omp_set_default_device(device_num: int) -> None:
    """
    Sets the default device for target regions.
    This stub implementation does nothing.
    """
    pass


def omp_get_default_device() -> int:
    """
    Returns the default device number.
    This stub always returns 0.
    """
    return 0


def omp_get_num_devices() -> int:
    """
    Returns the number of available target devices.
    This stub always returns 0.
    """
    return 0


def omp_get_num_teams() -> int:
    """
    Returns the number of teams in the current teams region.
    This stub always returns 1.
    """
    return 1


def omp_get_team_num() -> int:
    """
    Returns the team number of the calling thread.
    This stub always returns 0.
    """
    return 0


def omp_is_initial_device() -> bool:
    """
    Returns True if the current task is executing on the initial device.
    This stub always returns True.
    """
    return True


def omp_get_initial_device() -> int:
    """
    Returns the device number of the initial device.
    This stub always returns 0.
    """
    return 0


def omp_get_max_task_priority() -> int:
    """
    Returns the maximum task priority value.
    This stub always returns 0.
    """
    return 0


def omp_alloc(size: int, allocator: Any = None) -> Any:
    """
    Requests memory from an OpenMP memory allocator.
    This stub returns None, as if allocation failed.
    """
    return None


def omp_free(ptr: Any, allocator: Any = None) -> None:
    """
    Frees memory allocated by omp_alloc.
    This stub implementation does nothing.
    """
    pass


def omp_get_cancellation() -> bool:
    """
    Returns whether cancellation is activated.
    This stub always returns False.
    """
    return False


def omp_display_env(verbose: bool) -> None:
    """
    Prints the OpenMP version and environment variables.
    This stub implementation does nothing.
    """
    pass
