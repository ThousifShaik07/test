def search(list,n):
	list.sort()
	l = 0
	u = len(list) - 1
	while l <= u:
		mid = (l + u) // 2
		if list[mid] == n:
			return mid
		elif list[mid] < n:
			l = mid + 1
		else:
			u = mid - 1
	return -1

list = [5,8,4,6,9,2]
n = 9
result = search(list,n)
if result != -1:
	print(f"Found at {result}")
else:
	print("Not Found")
