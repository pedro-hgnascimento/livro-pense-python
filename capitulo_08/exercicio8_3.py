p1 = 'ovo'
p2 = 'radar'
p3 = 'casa'
p4 = 'reviver'


def is_palindrome(palavra: str) -> bool:
    return palavra == palavra[::-1]

print(is_palindrome(p1))
print(is_palindrome(p2))
print(is_palindrome(p3))
print(is_palindrome(p4))