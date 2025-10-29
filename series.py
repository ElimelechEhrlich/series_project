

def beleting_spaces(list:list):
    series = []
    for i in range(len(list)):
        if list[i] != ' ':
            if list[i+1] == '.': 
                if i <= (len(list)) >= i+2 and list[i+2] != ' ':
                    list[i], list[i+1], list[i+2] = list[i]+list[i+1]+list[i+2], ' ', ' '
            series.append(list[i])
    return series

def series_input():
    series = beleting_spaces(list(input('your series:')))
    return series

def is_valid_series(series:list):
    for i in series:
        try:
            series == float(series)
        except TypeError:
            return 'the type of series-value is invalid'
    return series
print (is_valid_series(series_input()))




    #         counter += 1
    # print (counter)
    # for j in range(counter):
    #     series.remove(' ')
    # for i in range(len(series)):
    #     try:
#     #         series[i] = int(series[i])
#     #     except:
#     #         return 'typeerror'
#     print (a)
#     print (series)
#     print (series[1], type(series[1]))
#     print (series[0], type(series[0]))
# series_input()