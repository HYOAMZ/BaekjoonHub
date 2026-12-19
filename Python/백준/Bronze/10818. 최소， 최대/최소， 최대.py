n = int(input())
int_list = list(map(int, input().split()))
int_list.sort()
print(int_list[0],int_list[-1])