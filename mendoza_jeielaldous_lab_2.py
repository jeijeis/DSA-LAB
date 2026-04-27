class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


node1 = Node('Buksan Mo by Willie Revillame')
head = node1


def insertNodeAtTheBeginning(data):
    global head
    newNode = Node(data)

    if (head == None):
        head = newNode
    else:
        newNode.next = head
        head = newNode


def traverseLinkedList():
    current = head
    while (current):
        print(current.data, end=" -> ")
        current = current.next


def insertNodeAtTheEnd(data):
    global head
    newNode = Node(data)

    if (head == None):
        head = newNode
    else:
        current = head
        while (current.next != None):
            current = current.next
        current.next = newNode


def insertNodeAfterGivenNode(data, node):
    global head
    newNode = Node(data)

    if (head == None):
        head = newNode

    else:
        current = head.next
        prev = head

        while (prev.data != node):
            prev = current
            current = current.next

            if (prev == None):
                print("The node does not exist")
                return

        newNode.next = current
        prev.next = newNode


insertNodeAtTheBeginning('Ale by The Bloomfields')
insertNodeAtTheBeginning('From The Start by Laufey')
insertNodeAtTheEnd('Leaves by Ben&Ben')
insertNodeAtTheEnd('214 by Rivermaya')
insertNodeAfterGivenNode('Tadhana by UDD', 'Ale by The Bloomfields')
insertNodeAfterGivenNode('Kathang Isip by Ben&Ben', 'From The Start by Laufey')

traverseLinkedList()
