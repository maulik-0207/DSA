
def reverse_string(string):
    
    str_list = []
    for ch in string:
        str_list.append(ch)
    left = 0
    right = len(str_list) - 1
    
    while left < right:
        str_list[left], str_list[right] = str_list[right], str_list[left]
        left += 1
        right -= 1
    
    return "".join(str_list)


def reverse_string_1(string):
    return string[::-1]

def palindrome_check(string):
    return string.lower() == string.lower()[::-1]

def anagram_check(str1, str2):
    
    if len(str1) != len(str2):
        return False
    
    hashmap = {}
    
    for ch in range(len(str1)):
        if hashmap.get(str1[ch]):
            hashmap[str1[ch]] += 1
        else:
            hashmap[str1[ch]] = 1
            
        if hashmap.get(str2[ch]):
            hashmap[str2[ch]] -= 1
        else:
            hashmap[str2[ch]] = -1
    
    for count in hashmap.values():
        if count != 0:
            return False
        
    return True
    

if __name__ == "__main__":
    assert reverse_string("Maulik") == "kiluaM"
    assert reverse_string_1("Maulik") == "kiluaM"
    assert reverse_string("ABCDEF") == "FEDCBA"
    assert reverse_string_1("ABCDEF") == "FEDCBA"
    
    assert palindrome_check("Maulik") == False
    assert palindrome_check("madam") == True
    assert palindrome_check("abba") == True
    assert palindrome_check("racecar") == True
    
    
    assert anagram_check("anagram", "nagaram") == True
    assert anagram_check("listen", "silent") == True
    