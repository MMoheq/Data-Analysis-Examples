# Checking for changes in search bar uses on two different user interfaces. 
# We use two statistical tests, Chi^2 and Mann-Whitney U test. 
# users with given the new interface have odd user ID.
# Data given by GG baker

import sys
import pandas as pd
from scipy import stats

def split(data):
    '''
    want to split the data into odd and even, or new and old UID
    also want to record whether they've searched or not, 1 for yes, 0 for no
    '''

    data['new'] =  data['uid'] % 2
    data['searched'] = (data['search_count'] != 0).apply(int)

    data_new = data[data['new'] == 1]
    data_old = data[data['new'] == 0]

    return data_new.reset_index(), data_old.reset_index()
    
def tests(data_new, data_old):
    '''
    Performing chi2 test and Mannwhitneyu Test on data
    '''

    # get counts of searches
    new_searches = data_new['searched'].sum()
    old_searches = data_old['searched'].sum()

    # we need counts of those who didn't search, that is the purpose of the subtraction
    contingency = [[new_searches, len(data_new) - new_searches],
                   [old_searches, len(data_old) - old_searches]]
    chi2 = stats.chi2_contingency(contingency)

    Mannu = stats.mannwhitneyu(x = data_new['searched'], y = data_old['searched'], alternative = 'two-sided')

    return chi2.pvalue, Mannu.pvalue

OUTPUT_TEMPLATE = (
    '"Did more/less users use the search feature?" p-value:  {more_users_p:.3g}\n'
    '"Did users search more/less?" p-value:  {more_searches_p:.3g} \n'
    '"Did more/less instructors use the search feature?" p-value:  {more_instr_p:.3g}\n'
    '"Did instructors search more/less?" p-value:  {more_instr_searches_p:.3g}'
)

def main():
    searchdata_file = sys.argv[1]

    data = pd.read_json(searchdata_file, orient = 'records', lines = True)

    # don't want to change the original data since I'll be using it again later
    data_all = data.copy()
    data_new, data_old = split(data)
    chi2_1, Mannu_1 = tests(data_new, data_old)

    # instructors only
    inst_data = data[data['is_instructor']]
    inst_data_new, inst_data_old = split(inst_data)
    chi2_2, Mannu_2 = tests(inst_data_new, inst_data_old)

    print(OUTPUT_TEMPLATE.format(
        more_users_p= chi2_1,
        more_searches_p= Mannu_1,
        more_instr_p= chi2_2,
        more_instr_searches_p= Mannu_2,
    ))

if __name__ == '__main__':
    main()