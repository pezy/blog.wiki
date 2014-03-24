
```c
char* deblank(char* input)                                         
{
    char *output=input;
    int j = 0;
    for (int i = 0; i<strlen(input); i++,j++)          
    {
        if (input[i]!=' ')                           
            output[j]=input[i];                     
        els
            j--;                                     
    }
    output[j]=0;
    return output;
}
```