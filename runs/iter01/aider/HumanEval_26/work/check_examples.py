import doctest

def check(file_path):
    with open(file_path, 'r') as file:
        doctest.testmod(file)

if __name__ == '__main__':
    check(r'C:\Users\loren\Desktop\pilota-tesi\check_examples.py')
