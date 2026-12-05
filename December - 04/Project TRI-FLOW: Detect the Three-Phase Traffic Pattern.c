#include <stdio.h>

int main()
{
    int n;
    scanf("%d", &n);
    int arr[n];
    for(int i = 0; i < n; i++)
    {
        scanf("%d", &arr[i]);
    }
    int peak = 0, low = 0, i = 0, flag = 0;
    while((i < n-1) && (arr[i] < arr[i+1]))
    {
        i++;
    }
    if(i > 0)
    {
        peak = i;
        flag+=1;
    }
    while((i < n-1) && (arr[i] > arr[i+1]))
    {
        i++;
    }
    if(i > peak)
    {
        low = i;
        flag+=1;
    }
    while((i < n-1) && (arr[i] < arr[i+1]))
    {
        i++;
    }
    if(i > low && i == n-1 && flag == 2)
    {
        printf("true");
    }
    else
    {
        printf("false");
    }
    return 0;
}
