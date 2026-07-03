def digit_root(num):
        if num > 0 and num < 10**7:
            sum_1 = sum(map(int, str(num)))
        if len(str(sum_1)) < 2:
             return sum_1
        else:
              return digit_root(sum_1)
             

root_num = digit_root(4851)
print(root_num)
