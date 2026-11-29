using System;
using System.Globalization;
using Microsoft.Maui.Controls;

namespace CalculatorApp;

public partial class MainPage : ContentPage
{
    private double? firstNumber;
    private string? pendingOperation;
    private bool startNewNumber = true;
    private bool hasSecondNumber;
    private bool afterResult;
    private bool hasError;

    public MainPage()
    {
        InitializeComponent();
    }

    private void OnDigitClicked(object? sender, EventArgs e)
    {
        if (sender is not Button)
            return;

        Button button = (Button)sender;
        string digit = button.Text;

        if (hasError || afterResult)
            Clear();

        if (startNewNumber || DisplayLabel.Text == "0")
            DisplayLabel.Text = digit;
        else
            DisplayLabel.Text += digit;

        startNewNumber = false;
        if (pendingOperation is not null)
            hasSecondNumber = true;
    }

    private void OnDecimalClicked(object? sender, EventArgs e)
    {
        if (hasError || afterResult)
            Clear();

        string separator = CultureInfo.CurrentCulture.NumberFormat.NumberDecimalSeparator;
        if (startNewNumber)
            DisplayLabel.Text = "0" + separator;
        else if (!DisplayLabel.Text.Contains(separator))
            DisplayLabel.Text += separator;

        startNewNumber = false;
        if (pendingOperation is not null)
            hasSecondNumber = true;
    }

    private void OnOperationClicked(object? sender, EventArgs e)
    {
        if (sender is not Button button || hasError)
            return;

        if (!double.TryParse(DisplayLabel.Text, NumberStyles.Float,
                             CultureInfo.CurrentCulture, out double number))
            return;

        if (pendingOperation is not null && hasSecondNumber && firstNumber.HasValue)
        {
            if (pendingOperation == "÷" && number == 0)
            {
                ShowDivisionError();
                return;
            }
            number = Calculate(firstNumber.Value, number, pendingOperation);
            DisplayLabel.Text = Format(number);
        }

        firstNumber = number;
        pendingOperation = button.Text;
        OperationLabel.Text = Format(number) + " " + pendingOperation;
        startNewNumber = true;
        hasSecondNumber = false;
        afterResult = false;
    }

    private void OnEqualsClicked(object? sender, EventArgs e)
    {
        if (hasError || pendingOperation is null || !firstNumber.HasValue || !hasSecondNumber)
            return;

        if (!double.TryParse(DisplayLabel.Text, NumberStyles.Float,
                             CultureInfo.CurrentCulture, out double secondNumber))
            return;

        if (pendingOperation == "÷" && secondNumber == 0)
        {
            ShowDivisionError();
            return;
        }

        double result = Calculate(firstNumber.Value, secondNumber, pendingOperation);
        DisplayLabel.Text = Format(result);
        OperationLabel.Text = "Готово";
        firstNumber = null;
        pendingOperation = null;
        startNewNumber = true;
        hasSecondNumber = false;
        afterResult = true;
    }

    private double Calculate(double left, double right, string operation)
    {
        double result = operation switch
        {
            "+" => left + right,
            "−" => left - right,
            "×" => left * right,
            "÷" => left / right,
            _ => left
        };
        return Math.Round(result, 8);
    }

    private string Format(double number)
    {
        return number.ToString("G", CultureInfo.CurrentCulture);
    }

    private void ShowDivisionError()
    {
        DisplayLabel.Text = "Ошибка";
        OperationLabel.Text = "На ноль делить нельзя";
        firstNumber = null;
        pendingOperation = null;
        startNewNumber = true;
        hasSecondNumber = false;
        hasError = true;
    }

    private void OnClearClicked(object? sender, EventArgs e)
    {
        Clear();
    }

    private void Clear()
    {
        DisplayLabel.Text = "0";
        OperationLabel.Text = "Готов к работе";
        firstNumber = null;
        pendingOperation = null;
        startNewNumber = true;
        hasSecondNumber = false;
        afterResult = false;
        hasError = false;
    }
}
