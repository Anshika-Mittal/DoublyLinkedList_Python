class Node:
    def __init__(self, data=None, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def print_forward(self):
    # This method prints list in forward direction. Use node.next
        if self.head is None:
            print("Linked list is empty")
            return
        itr = self.head
        dummy = self.head
        llstr = ''
        while itr:
            if itr==dummy and llstr!='':
                break
            llstr += str(itr.data)+' --> ' if itr.next else str(itr.data)
            itr = itr.next
        print(llstr)

    def print_backward(self):
    # Print linked list in reverse direction. Use node.prev for this.
        if self.head is None:
            print("Linked list is empty")
            return
        itr = self.head
        dummy = self.head
        llstr = ''
        while itr:
            if itr==dummy and llstr!='':
                break
            llstr += str(itr.data)+' --> ' if itr.prev else str(itr.data)
            itr = itr.prev
        print(llstr)

    def get_length(self):
        count = 1
        itr = self.head
        dummy = self.head
        while itr:
            itr = itr.prev
            if itr==dummy:
                break
            count+=1

        return count

    def insert_at_begining(self, data):
        itr = self.head
        node = Node(data, self.head, itr.prev)
        itr.prev = node
        node.prev.next = node
        self.head = node

    def insert_at_end(self, data):
        if self.head is None:
            self.head = Node(data, None, None)
            return

        itr = self.head
        if itr.next is None:
            newNode = Node(data, None, itr)
            itr.next = newNode
            itr.prev = newNode
            return
        newNode = Node(data, None, None)
        itr.prev.next = newNode
        newNode.prev = itr.prev
        itr.prev = newNode
        newNode.next = itr

    def insert_at(self, index, data):
        if index<0 or index>self.get_length():
            raise Exception("Invalid Index")

        if index==0:
            self.insert_at_begining(data)
            return

        count = 0
        itr = self.head
        while itr:
            if count == index - 1:
                node = Node(data, itr.next, itr.prev)
                node.next = itr.next
                itr.next = node
                node.next.prev = node
                node.prev = itr
                break

            itr = itr.next
            count += 1

    def remove_at(self, index):
        if index<0 or index>=self.get_length():
            raise Exception("Invalid Index")

        if index==0:
            self.head = self.head.next
            return

        count = 0
        itr = self.head
        while itr:
            if count == index - 1:
                itr.next = itr.next.next
                itr.next.prev = itr
                break

            itr = itr.next
            count+=1

    def insert_values(self, data_list):
        for data in data_list:
            self.insert_at_end(data)
    

    def insert_after_value(self, data_after, data_to_insert):
    # Search for first occurance of data_after value in linked list
    # Now insert data_to_insert after data_after node
        itr = self.head
        c = 0
        dummy = self.head
        while itr!=dummy or c==0:
            if itr.data == data_after:
                self.insert_at(c+1, data_to_insert)
                return
            itr = itr.next
            # print(itr.data)
            c+=1


    def remove_by_value(self, data):
        # Remove first node that contains data
        itr = self.head
        c = 0
        while itr:
            if itr.data == data:
                self.remove_at(c)
                return
            itr = itr.next
            c+=1



if __name__ == '__main__':
    ll = DoublyLinkedList()
    ll.insert_values(["banana","mango","grapes","orange"])
    print(ll.get_length())

    ll.print_forward()
    ll.print_backward()

    ll.insert_at(1,"blueberry")
    ll.print_forward()
    ll.print_backward()

    ll.remove_at(2)
    ll.print_forward()
    ll.print_backward()

    ll.insert_at_begining("figs")
    ll.print_forward()
    ll.print_backward()

    ll.insert_values([45,7,12,567,99])
    ll.print_forward()
    ll.print_backward()

    ll.insert_at_end(67)
    ll.print_forward()
    ll.print_backward()

    ll.insert_after_value(45,"apple") # insert apple after 45
    ll.print_forward()
    ll.print_backward()

    ll.remove_by_value("orange") # remove orange from linked list
    ll.print_forward()
    ll.print_backward()
    