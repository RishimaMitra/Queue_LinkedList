class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
class Queue:
    def __init__(self):
        self.rear = self.front = None

    def isEmpty(self):
        return self.rear==None
    
    def Enqueue(self,item):
        temp = Node(item)
        if(self.rear==None):
            self.rear = self.front = temp
        self.rear.next = temp
        self.rear = temp

    def Dequeue(self):
        if(self.rear==None):
            return
        temp = self.front
        self.front = temp.next
        if(self.front ==None):
            self.rear = None

obj = Queue()
obj.Enqueue(10)
obj.Enqueue(20)
obj.Dequeue()
obj.Dequeue()
obj.Enqueue(30)
obj.Enqueue(40)
obj.Enqueue(50)
print("Front : ", str(obj.front.data))
print("Rear : ", str(obj.rear.data))
      



    
