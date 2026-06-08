
s = "Hello World"
count = sum(c in 'aeiouAEIOU' for c in s)
no_vowels = ''.join(c for c in s if c.lower() not in 'aeiou')

print(count)