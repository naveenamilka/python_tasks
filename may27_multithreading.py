#mutli threading

# def sqr(numbers):
#     print(f" square of numbers")
#     for i in numbers:
#         print(f" square of {i}: {i**2}")
# list_1 = [1,2,3,4,5]
# sqr(list_1)

# def cb(numbers):
#     print(f" cube of numbers")
#     for i in numbers:
#         print(f" cube of {i}: {i**3}")
# list_2 = [1,2,3,4,5]
# cb(list_2)

# import time
# def sqr(numbers):
#     print(f" square of numbers")
#     for i in numbers:
#         print(f" square of {i}: {i**2}")
#         time.sleep(0.2)
# initial_time = time.time()
# list_1 = [1,2,3,4,5]
# sqr(list_1)
# print(f"time taken {time.time()-initial_time}")

# def cb(numbers):
#     print(f" cube of numbers")
#     for i in numbers:
#         print(f" cube of {i}: {i**3}")
#         time.sleep(0.2)
# initial_time = time.time()
# list_2 = [1,2,3,4,5]
# cb(list_2)
# print(f"time taken {time.time()-initial_time}")

import threading
import time
def sqr(numbers):
    print(f" square of numbers")
    for i in numbers:
        print(f" square of {i}: {i**2}")
        time.sleep(0.2)


def cb(numbers):
    print(f" cube of numbers")
    for i in numbers:
        print(f" cube of {i}: {i**3}")
        time.sleep(0.2)
initial_time = time.time()
list_1 = [1,2,3,4,5]
t1 = threading.Thread(target=sqr,args=(list_1,))
t2 = threading.Thread(target=cb,args=(list_1,))
t1.start()
t2.start()
t1.join()
t2.join()
print(f"time taken {time.time()-initial_time}")

