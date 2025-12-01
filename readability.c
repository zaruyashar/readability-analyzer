#include <ctype.h>
#include <math.h>
#include <string.h>

// no main() function as this is a library

int calculate_grade_level(const char* text)
{
    int len = strlen(text);

    // 1. Count Letters
    int letter_count = 0;
    for (int i = 0; i < len; i++)
    {
        if (isalpha(text[i]))
        {
            letter_count++;
        }
    }

    // 2. Count Words
    int spaces = 0;
    for (int i = 0; i < len; i++)
    {
        if (isblank(text[i]))
        {
            spaces++;
        }
    }
    int word_count = spaces + 1;


    // 3. Count Sentences
    int sentence_count = 0;
    for (int i = 0; i < len; i++)
    {
        if (text[i] == '.' || text[i] == '?' || text[i] == '!')
        {
            sentence_count++;
        }
    }


    if (word_count == 0) return 0;

    // 4. Compute Coleman-Liau
    double L = (double)letter_count * 100 / word_count;
    double S = (double)sentence_count * 100 / word_count;

    double index = (0.0588 * L) - (0.296 * S) - 15.8;

    return (int)round(index);
}