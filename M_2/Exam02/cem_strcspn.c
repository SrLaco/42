# include <stddef.h>


//Eu fazendo o mais difícil de novo, achei que a funcção strcspn retornava o
//tamanho da string sem os caracteres em reject, mas não é isso 
size_t	ft_strcspn(const char *s, const char *reject)
{
	size_t	i;
	size_t	j;
	size_t	l;

	if (s[0] == '\0')
		return (0);
	l = 0;
	while (s[l] != '\0')
		l++;
	i = 0;
	while (reject[i] != '\0')
	{
		j = 0;
		while (s[j] != '\0')
		{
			if (s[j] == reject[i])
				l--;
			j++;
		}
		i++;
	}
	return l;
}

#include <string.h>
#include <stdio.h>
int	main(void)
{
	printf("Og:%lli \n", strcspn("Banana","A"));
	printf("Ft:%lli \n", ft_strcspn("Banana","A"));
	printf("Og:%lli \n", strcspn("Banana","Ana"));
	printf("Ft:%lli \n", ft_strcspn("Banana","Ana"));
	printf("Og:%lli \n", strcspn("Banana","na"));
	printf("Ft:%lli \n", ft_strcspn("Banana","na"));
	printf("Og:%lli \n", strcspn("Banana","NAna"));
	printf("Ft:%lli \n", ft_strcspn("Banana","NAna"));
	printf("Og:%lli \n", strcspn("Banana","NAn"));
	printf("Ft:%lli \n", ft_strcspn("Banana","NAn"));
	printf("Og:%lli \n", strcspn("Banana","An"));
	printf("Ft:%lli \n", ft_strcspn("Banana","An"));
	printf("Og:%lli \n", strcspn("Banana","Anb"));
	printf("Ft:%lli \n", ft_strcspn("Banana","Anb"));
	printf("Og:%lli \n", strcspn("Banana","Bna"));
	printf("Ft:%lli \n", ft_strcspn("Banana","Bna"));
	printf("Og:%lli \n", strcspn("Banana",""));
	printf("Ft:%lli \n", ft_strcspn("Banana",""));
}
