using System;
using System.Globalization;
using Microsoft.Maui.Controls;

namespace CalculatorApp;

public partial class MainPage : ContentPage
{
    // Первое число и знак должны сохраниться до нажатия «=».
    private double firstNumber = 0;
    private string operation = "";
    // После результата или ошибки следующая цифра заменит экран.
    private bool newNumber = true;

    public MainPage()
    {
        InitializeComponent(); // Создаём элементы из XAML.
    }

    private void OnDigitClicked(object? sender, EventArgs e)
    {
        // Получаем именно ту кнопку, которую нажали.
        if (sender is not Button)
        {
            return;
        }
        Button button = (Button)sender;

        // Ограничиваем длину ввода, чтобы число помещалось на экране.
        if (!newNumber && DisplayLabel.Text.Length >= 12)
        {
            return;
        }

        // Начинаем число заново или дописываем цифру справа.
        if (newNumber || DisplayLabel.Text == "0")
        {
            DisplayLabel.Text = button.Text;
        }
        else
        {
            DisplayLabel.Text += button.Text;
        }
        newNumber = false;
        if (operation == "")
        {
            OperationLabel.Text = "Ввод числа";
        }
    }

    private void OnOperationClicked(object? sender, EventArgs e)
    {
        if (sender is not Button)
        {
            return;
        }
        Button button = (Button)sender;

        // Если второе число ещё не начали вводить, можно сменить знак.
        if (operation != "")
        {
            if (DisplayLabel.Text == "")
            {
                operation = button.Text;
                OperationLabel.Text = firstNumber + " " + operation;
            }
            // Цепочки действий пока не считаем: сначала нажми «=».
            return;
        }

        // Label хранит текст. Превращаем его в число.
        if (!double.TryParse(DisplayLabel.Text, out double number))
        {
            return;
        }
        firstNumber = number;
        operation = button.Text;
        OperationLabel.Text = firstNumber + " " + operation;
        DisplayLabel.Text = ""; // Пустой экран ждёт второго числа.
        newNumber = true;
    }

    private void OnEqualsClicked(object? sender, EventArgs e)
    {
        // Без знака или второго числа считать нечего.
        if (operation == "")
        {
            return;
        }
        if (!double.TryParse(DisplayLabel.Text, out double secondNumber))
        {
            return;
        }

        // Проверяем делитель до выполнения деления.
        if (operation == "÷" && secondNumber == 0)
        {
            DisplayLabel.Text = "Ошибка";
            OperationLabel.Text = "На ноль делить нельзя";
        }
        else
        {
            double result = 0;
            // Выбираем одно из четырёх знакомых действий.
            if (operation == "+")
            {
                result = firstNumber + secondNumber;
            }
            else if (operation == "−")
            {
                result = firstNumber - secondNumber;
            }
            else if (operation == "×")
            {
                result = firstNumber * secondNumber;
            }
            else if (operation == "÷")
            {
                result = firstNumber / secondNumber;
            }
            DisplayLabel.Text = Math.Round(result, 8).ToString();
            OperationLabel.Text = "Готово";
        }

        // Вычисление закончено. Старый знак больше не нужен.
        firstNumber = 0;
        operation = "";
        newNumber = true;
    }

    private void OnClearClicked(object? sender, EventArgs e)
    {
        // Возвращаем и экран, и память к начальному состоянию.
        firstNumber = 0;
        operation = "";
        newNumber = true;
        DisplayLabel.Text = "0";
        OperationLabel.Text = "Готов к работе";
    }

    private void OnDecimalClicked(object? sender, EventArgs e)
    {
        // Дополнение: на разных компьютерах разделитель бывает разным.
        string separator = CultureInfo.CurrentCulture.NumberFormat.NumberDecimalSeparator;
        if (newNumber)
        {
            DisplayLabel.Text = "0" + separator;
        }
        else if (!DisplayLabel.Text.Contains(separator))
        {
            // Второй разделитель в одном числе не добавляем.
            DisplayLabel.Text += separator;
        }
        newNumber = false;
        if (operation == "")
        {
            OperationLabel.Text = "Ввод числа";
        }
    }
}
