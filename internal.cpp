#include <stdio.h>
#include <stdlib.h>

struct node
{
    int data;
    struct node *prev, *next;
};

struct node *head = NULL;

// Display
void display()
{
    struct node *temp = head;

    printf("Linked List: ");

    while(temp != NULL)
    {
        printf("%d ", temp->data);
        temp = temp->next;
    }

    printf("\n");
}

// Insert at position
void insert(int value, int pos)
{
    struct node *newnode, *temp;
    int i;

    newnode
