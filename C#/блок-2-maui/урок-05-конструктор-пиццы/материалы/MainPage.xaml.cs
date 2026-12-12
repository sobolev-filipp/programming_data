using System;
using Microsoft.Maui.Controls;

namespace PizzaApp;

public partial class MainPage : ContentPage
{
    public MainPage()
    {
        InitializeComponent();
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
        int price = 0;
        if (SmallRadio.IsChecked)
            price = 300;
        else if (MediumRadio.IsChecked)
            price = 400;
        else if (LargeRadio.IsChecked)
            price = 500;

        if (price == 0)
        {
            PriceLabel.Text = "Сначала выбери размер";
            return;
        }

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

        string crust = BasePicker.Items[index];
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
