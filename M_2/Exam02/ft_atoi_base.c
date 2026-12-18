static int	ft_is_base(const char c)
{
	if (c >= '0' && c <= '9')
		return (c - '0');
	if (c >= 'A' && c <= 'F')
		return (c - 'A' + 10);
	if (c >= 'a' && c <= 'f')
		return (c - 'a' + 10);
	return (-1);
}

int	ft_atoi_base(const char *str, int str_base)
{
	int	sign;
	int	result;
	int	value;

	if (!str || str_base < 2 || str_base > 16)
		return (0);
	sign = 1;
	result = 0;
	while (*str == ' ' || (*str >= 9 && *str <= 13))
		str++;
	if (*str == '-' || *str == '+')
	{
		if (*str == '-')
			sign = -1;
		str++;
	}
	value = ft_is_base(*str);
	while (value >= 0 && value < str_base)
	{
		result = result * str_base + value;
		str++;
		value = ft_is_base(*str);
	}
	return (result * sign);
}

#include <stdio.h>

static void	run_test(const char *label, const char *str, int base, int expected)
{
	int	got;

	got = ft_atoi_base(str, base);
	printf("%-36s | obtido: %6d | esperado: %6d | %s\n",
		label, got, expected, (got == expected) ? "OK" : "FALHOU");
}

int	main(void)
{
	printf("TESTE                              | OBTIDO | ESPERADO | STATUS\n");
	printf("-----------------------------------+--------+----------+-------\n");

	/* Bases comuns */
	run_test("Binario \"1010\" (base 2)", "1010", 2, 10);
	run_test("Octal \"77\" (base 8)", "77", 8, 63);
	run_test("Decimal \"42\" (base 10)", "42", 10, 42);
	run_test("Hex maiusculo \"FF\" (base 16)", "FF", 16, 255);
	run_test("Hex minusculo \"ff\" (base 16)", "ff", 16, 255);
	run_test("Hex misto \"1a2B\" (base 16)", "1a2B", 16, 6699);

	/* Espacos e sinais */
	run_test("Espacos e negativo \"  -1f\"", "  -1f", 16, -31);
	run_test("Tab e positivo \"\\t+101\"", "\t+101", 2, 5);
	run_test("Zero \"0\"", "0", 10, 0);

	/* Parada em caractere invalido ou fora da base */
	run_test("Para em letra \"12a3\" (base 10)", "12a3", 10, 12);
	run_test("Para em '2' \"1021\" (base 2)", "1021", 2, 2);
	run_test("Apenas sinal \"-\"", "-", 10, 0);

	/* Entradas invalidas */
	run_test("String vazia \"\"", "", 10, 0);
	run_test("NULL string", NULL, 10, 0);
	run_test("Base menor que 2 (base 1)", "10", 1, 0);
	run_test("Base maior que 16 (base 17)", "10", 17, 0);

	return (0);
}
