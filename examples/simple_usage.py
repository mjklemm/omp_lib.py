####################################################################
# Copyright (c) 1997-2025 OpenMP Architecture Review Board.        #
#                                                                  #
# Permission to copy without fee all or part of this material is   #
# granted, provided the OpenMP Architecture Review Board copyright #
# notice appears. Notice is given that copying is by permission of #
# the OpenMP Architecture Review Board.                            #
####################################################################


from omp_lib import openmp, omp_get_thread_num, omp_get_num_threads


def main():
    """
    Main function to demonstrate omp_lib usage.
    """
    print("--- OpenMP Stub Library Example ---")

    with openmp('parallel'):
        print(f'Hello from thread {omp_get_thread_num()} of {omp_get_num_threads()}')

if __name__ == "__main__":
    main()
