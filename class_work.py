
scores = ( )
print(type(scores))

a = (1)
print(a, type(a))
b = (1,)
print(b, type(b))
c = 1,
print(c, type(c))
noise_makers1 = "dorcas","bethel","yusuf"
print(noise_makers1, type(noise_makers1))
print(noise_makers1[0])

noise_makers1 = list(noise_makers1) 
print(noise_makers1)
#noise_makers1[0] = "tg"
noise_makers1 = tuple(noise_makers1)
print(noise_makers1)

a,b,*c = noise_makers1
print(a)
print(b)
print(c)
kingpin, *others = noise_makers1
print(kingpin)
print(others)
*kingpin, others = noise_makers1
print(kingpin)
print(others)
