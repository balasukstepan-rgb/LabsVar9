import sys
if len(sys.argv) == 1:
    sys.argv = ['f1.py', 'one', 'two', '3', 'four', '5', '6']

print("Name/path of the script:", sys.argv[0])
print("Number of arguments:", len(sys.argv))
print("Arguments list:", sys.argv)
