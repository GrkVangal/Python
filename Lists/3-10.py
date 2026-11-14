#Every Function
languages = ['Python','Java','C++','Go','Rust']
languages.append('Swift')
languages.insert(0,'C')
removed = languages.pop()
languages.remove('Go')
del languages[1]
print(sorted(languages))
languages.sort()
languages.reverse()
print(languages)
print(len(languages))