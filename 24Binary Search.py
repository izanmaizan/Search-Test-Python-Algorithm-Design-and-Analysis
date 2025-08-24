import time

# This program gives an example of binary search algorithm
def binarySearch(target, List):
    '''This function performs a binary search on a sorted list and returns the position if successful else returns -1'''
    left = 0 # First position of the list
    right = len(List) - 1 # Last position of the list
    global iterations
    iterations = 0

    while left <= right: # You can also write while True condition
        iterations += 1
        mid = (left + right) // 2
        if target == List[mid]:
            return mid
        elif target < List[mid]:
            right = mid - 1
        else:
            left = mid + 1
    return -1

if __name__ == '__main__':
    # Sorted list with 350 manually defined unique random integers
    List = [
        2, 5, 8, 12, 15, 18, 22, 25, 28, 31, 35, 38, 42, 45, 48, 52, 55, 58, 62, 65,
        68, 72, 75, 78, 82, 85, 88, 92, 95, 98, 102, 105, 108, 112, 115, 118, 122, 125, 128, 132,
        135, 138, 142, 145, 148, 152, 155, 158, 162, 165, 168, 172, 175, 178, 182, 185, 188, 192, 195, 198,
        202, 205, 208, 212, 215, 218, 222, 225, 228, 232, 235, 238, 242, 245, 248, 252, 255, 258, 262,
        265, 268, 272, 275, 278, 282, 285, 288, 292, 295, 298, 302, 305, 308, 312, 315, 318, 322,
        325, 328, 332, 335, 338, 342, 345, 348, 352, 355, 358, 362, 365, 368, 372, 375, 378, 382,
        385, 388, 392, 395, 398, 402, 405, 408, 412, 415, 418, 422, 425, 428, 432, 435, 438, 442,
        445, 448, 452, 455, 458, 462, 465, 468, 472, 475, 478, 482, 485, 488, 492, 495, 498, 502,
        505, 508, 512, 515, 518, 522, 525, 528, 532, 535, 538, 542, 545, 548, 552, 555, 558, 562,
        565, 568, 572, 575, 578, 582, 585, 588, 592, 595, 598, 602, 605, 608, 612, 615, 618, 622,
        625, 628, 632, 635, 638, 642, 645, 648, 652, 655, 658, 662, 665, 668, 672, 675, 678, 682,
        685, 688, 692, 695, 698, 702, 705, 708, 712, 715, 718, 722, 725, 728, 732, 735, 738, 742,
        745, 748, 752, 755, 758, 762, 765, 768, 772, 775, 778, 782, 785, 788, 792, 795, 798, 802,
        805, 808, 812, 815, 818, 822, 825, 828, 832, 835, 838, 842, 845, 848, 852, 855, 858, 862,
        865, 868, 872, 875, 878, 882, 885, 888, 892, 895, 898, 902, 905, 908, 912, 915, 918, 922,
        925, 928, 932, 935, 938, 942, 945, 948, 952, 955, 958, 962, 965, 968, 972, 975, 978, 982,
        985, 988, 992, 995, 998
    ]
    target = 2
    
    # Measure execution time
    start_time = time.time()
    ans = binarySearch(target, List)
    end_time = time.time()
    
    # Print results
    if ans != -1:
        print('Target found at position:', ans, 'in', iterations, 'iterations')
    else:
        print('Target not found')
    
    # Print execution time
    print(f"Execution time: {end_time - start_time:.6f} seconds")