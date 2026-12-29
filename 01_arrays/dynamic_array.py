class Array:
    
    def __init__(self, capacity):
        self._array = [0] * capacity
        self.capacity = capacity
        self._length = -1
    
    def _resize(self):
        self.capacity = max(1, self.capacity * 2)
        # print(f"Resized to {self.capacity}")
        new_array = [0] * self.capacity
        for index in range(self._length + 1):
            new_array[index] = self._array[index]
        
        self._array = new_array
    
    def append(self, num):
        if self.capacity <= self._length + 1:
            self._resize()
        
        self._length += 1
        self._array[self._length] = num
    
    def insert(self, index, num):
        if index < 0 or index > self._length + 1:
            raise IndexError("Out of Index")
        
        if self._length + 1 >= self.capacity:
            self._resize()
        
        for i in range(self._length + 1, index, -1):
            self._array[i] = self._array[i - 1]
        
        self._length += 1
            
        self._array[index] = num
        
    
    def delete(self, index):
        
        if index < 0 or index > self._length:
            raise IndexError("Out of Index")
        
        for i in range(index, self._length):
            self._array[i] = self._array[i + 1]
        
        self._array[self._length] = 0
        self._length -= 1
    
    def reverse(self):
        left = 0
        right = self._length
        
        while left < right:
            self._array[left], self._array[right] = self._array[right], self._array[left]
            left += 1
            right -= 1  
    
    def get(self, index):
        if index < 0 or index > self._length:
            raise IndexError("Out of Index")
        return self._array[index]
    
    def set(self, index, num):
        if index < 0 or index > self._length:
            raise IndexError("Out of Index")
        self._array[index] = num
        
    def display(self):
        print(self._array)
        
    
if __name__ == '__main__':
    array = Array(0)
    array.append(10)
    print(array.get(0))
    array.append(20)
    print(array.get(1))
    array.append(30)
    print(array.get(2))
    array.append(40)
    print(array.get(3))
    array.append(50)
    print(array.get(4))
    
    array.display()
    array.insert(2, 25)
    array.display()
    
    array.delete(2)
    array.display()
    array.reverse()
    array.display()
    array.reverse()
    array.display()
