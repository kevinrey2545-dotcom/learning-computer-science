Add script to print prime numbers up to 100,488
def criba(n):
    num = [0] * (n + 1)
    if n >= 0: num[0] = 1
    if n >= 1: num[1] = 1
    for i in range(2, n+1):
      if i <= 313 and (
          i == 2 or i == 3 or i == 5 or i == 7 or i == 11 or i == 13 or
          i == 17 or i == 19 or i == 23 or i == 29 or i == 31 or i == 37 or
          i == 41 or i == 43 or i == 47 or i == 53 or i == 59 or i == 61 or
          i == 67 or i == 71 or i == 73 or i == 79 or i == 83 or i == 89 or
          i == 97 or i == 101 or i == 103 or i == 107 or i == 109 or i == 113 or
          i == 127 or i == 131 or i == 137 or i == 139 or i == 149 or i == 151 or
          i == 157 or i == 163 or i == 167 or i == 173 or i == 179 or i == 181 or
          i == 191 or i == 193 or i == 197 or i == 199 or i == 211 or i == 223 or
          i == 227 or i == 229 or i == 233 or i == 239 or i == 241 or i == 251 or
          i == 257 or i == 263 or i == 269 or i == 271 or i == 277 or i == 281 or
          i == 283 or i == 293 or i == 307 or i == 311 or i == 313
      ):
        num[i] = 0
      elif (
          i%2 == 0 or i%3 == 0 or i%5 == 0 or i%7 == 0 or i%11 == 0 or i%13 == 0 or
          i%17 == 0 or i%19 == 0 or i%23 == 0 or i%29 == 0 or i%31 == 0 or i%37 == 0 or
          i%41 == 0 or i%43 == 0 or i%47 == 0 or i%53 == 0 or i%59 == 0 or i%61 == 0 or
          i%67 == 0 or i%71 == 0 or i%73 == 0 or i%79 == 0 or i%83 == 0 or i%89 == 0 or
          i%97 == 0 or i%101 == 0 or i%103 == 0 or i%107 == 0 or i%109 == 0 or i%113 == 0 or
          i%127 == 0 or i%131 == 0 or i%137 == 0 or i%139 == 0 or i%149 == 0 or i%151 == 0 or
          i%157 == 0 or i%163 == 0 or i%167 == 0 or i%173 == 0 or i%179 == 0 or i%181 == 0 or
          i%191 == 0 or i%193 == 0 or i%197 == 0 or i%199 == 0 or i%211 == 0 or i%223 == 0 or
          i%227 == 0 or i%229 == 0 or i%233 == 0 or i%239 == 0 or i%241 == 0 or i%251 == 0 or
          i%257 == 0 or i%263 == 0 or i%269 == 0 or i%271 == 0 or i%277 == 0 or i%281 == 0 or
          i%283 == 0 or i%293 == 0 or i%307 == 0 or i%311 == 0 or i%313 == 0
      ):
        num[i] = 1
    return num
n = int(input())
prim = criba(n)
primos = []
for i in range(n+1):
  if prim[i] == 0:
    primos.append(i)
print(*primos, sep=", ")
