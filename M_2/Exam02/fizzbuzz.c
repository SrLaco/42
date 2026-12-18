#include <unistd.h>

static void ft_putchar(char c)
{
	write(1, &c, 1);
	return ;
}

static void ft_putstr(char *s)
{
	while(*s != '\0')
		ft_putchar(*s++);
	return ;
}

static void	ft_putnbr(int n)
{
	char	c;

	c = 'a';
	if (n <= 9)
	{
		c = 48 + n;
		ft_putchar(c);
	}
	if (n >= 10)
	{
		ft_putnbr(n / 10);
		c = (n % 10) + 48;
		ft_putchar(c);
	}
}

int	main(void)
{
	int	i;

	i = 1;
	while(i <= 100)
	{
		if(i % 3 == 0 || i % 5 == 0)
		{
			if(i % 3 == 0)
				ft_putstr("fizz");
			if(i % 5 == 0)
				ft_putstr("buzz");
		}
		else
			ft_putnbr(i);
		ft_putchar('\n');
		i++;
	}
	return (0);
}
