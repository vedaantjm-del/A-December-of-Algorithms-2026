#include <stdio.h>

int main()
{
    int n, m, k;
    scanf("%d %d %d", &n, &m, &k);
    int arr1[n], arr2[m];
    for(int i = 0; i < n; i++)
    {
        scanf("%d", &arr1[i]);
    }
    for(int i = 0; i < m; i++)
    {
        scanf("%d", &arr2[i]);
    }
    int p = 0, count = 0, h = n + m, i = 0, j = 0;
    int arr3[h];
    while(count < k)
    {
        if(i == n)
        {
            arr3[p] = arr2[j];
            p++;
            j++;
        }
        else if(j == m)
        {
            arr3[p] = arr1[i];
            p++;
            i++;
        }
        else
        {
            if(arr1[i] > arr2[j])
            {
                arr3[p] = arr2[j];
                p++;
                j++;
                
            }
            else
            {
                arr3[p] = arr1[i];
                p++;
                i++;
            }
        }
        count++;
    }
    printf("%d", arr3[p - 1]);
    return 0;
}
