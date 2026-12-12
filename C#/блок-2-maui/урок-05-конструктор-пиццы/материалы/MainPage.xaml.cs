using System;
using Microsoft.Maui.Controls;

namespace PizzaApp;

public partial class MainPage : ContentPage
{
    private string[] baseNames = { "Тонкая", "Пышная" };
    private int[] sizePrices = { 300, 400, 500 };

    public MainPage()
    {
        InitializeComponent();

        foreach (string baseName in baseNames)
            BasePicker.Items.Add(baseName);

        SmallRadio.Content = "Маленькая — " + sizePrices[0] + " ₽";
        MediumRadio.Content = "Средняя — " + sizePrices[1] + " ₽";
        LargeRadio.Content = "Большая — " + sizePrices[2] + " ₽";
    }

    private void OnChoiceChanged(object? sender, CheckedChangedEventArgs e)
    {
        OrderLabel.Text = "Изменения не оформлены";
        UpdatePrice();
    }

    private void OnBaseChanged(object? sender, EventArgs e)
    {
        OrderLabel.Text = "Изменения не оформлены";
        UpdatePrice();
    }

    private void UpdatePrice()
    {
        int sizeIndex = -1;
        if (SmallRadio.IsChecked)
            sizeIndex = 0;
        else if (MediumRadio.IsChecked)
            sizeIndex = 1;
        else if (LargeRadio.IsChecked)
            sizeIndex = 2;

        if (sizeIndex == -1)
        {
            PriceLabel.Text = "Сначала выбери размер";
            return;
        }

        int price = sizePrices[sizeIndex];
        if (CheeseCheck.IsChecked)
            price += 50;
        if (MushroomCheck.IsChecked)
            price += 40;

        PriceLabel.Text = "Цена: " + price + " ₽";
    }

    private void OnOrderClicked(object? sender, EventArgs e)
    {
        OrderLabel.Text = "Заказ пока не оформлен";

        string size = "";
        if (SmallRadio.IsChecked)
            size = "маленькая";
        else if (MediumRadio.IsChecked)
            size = "средняя";
        else if (LargeRadio.IsChecked)
            size = "большая";

        if (size == "")
        {
            OrderLabel.Text = "Выбери размер пиццы";
            return;
        }

        int index = BasePicker.SelectedIndex;
        if (index < 0)
        {
            OrderLabel.Text = "Выбери основу пиццы";
            return;
        }

        string crust = baseNames[index];
        string extras = "без добавок";
        if (CheeseCheck.IsChecked)
            extras = "сыр";
        if (MushroomCheck.IsChecked)
        {
            if (CheeseCheck.IsChecked)
                extras += ", грибы";
            else
                extras = "грибы";
        }

        OrderLabel.Text = "Заказ: " + size + " пицца, " + crust.ToLower()
                        + " основа, " + extras + ". " + PriceLabel.Text;
    }
}
