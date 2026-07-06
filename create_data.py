# Creating data for comparing the algorithms in implementations.py

import time
import numpy as np
import pandas as pd
from implementations import all_implementations

def main():

    # creating random arrays
    num_of_arrays = 50
    array_size = 1000
    random_matrix = np.random.randint(low = 0, high = 1000, size = (num_of_arrays, array_size))

    # for record times, index i contains a list of the avg time it takes algorithm i to sort array j
    times = []

    array_repeat = 25
    # we loop through each algorithm
    for sort in all_implementations:
        
        array_time = []

        # then for each algorithm, we loop through each array
        for random_array in random_matrix: 
            
            array_avg_time = 0

            # for each array, we want to repeat it a few times
            for i in range(array_repeat):

                st = time.time()
                res = sort(random_array)
                en = time.time()

                array_avg_time = array_avg_time + (en - st)

            array_avg_time = array_avg_time/array_repeat
            # record average time for that array
            array_time.append(array_avg_time)

        # record the average times per array for this algorithm
        times.append(array_time)

    times_np = np.array(times).T
    data = pd.DataFrame(times_np)
    data.columns = ['qs1', 'qs2', 'qs3', 'qs4', 'qs5', 'merge1', 'partition_sort']
    
    data.to_csv('data.csv', index=False)

if __name__ == '__main__':
    main()