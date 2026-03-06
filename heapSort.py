# heapsort program in python

def heapSort(a):
    buildMaxHeap(a)
    for i in range(len(a)-1,-1,-1):
        a[0],a[i] = a[i],a[0]
        heapify(a,i,0)


def buildMaxHeap(a):
    n = len(a)
    for i in range(n//2-1,-1,-1):
        heapify(a,n,i)

def heapify(a,n,i):
    left = 2*i+1
    right = 2*i+2
    daMax = i

    if left < n and a[left] > a[daMax]:
        daMax = left
    else:
        daMax = i

    if right < n and a[right] > a[daMax]:
        daMax = right

    if daMax != i:
        a[i],a[daMax] = a[daMax],a[i] # da Swap
        heapify(a,n,daMax)


def main():
    array = [5,3,17,10,84,19,6,22,9]
    print("Original array: ",array)
    heapSort(array)
    print("heap sorted: ",array)

main()