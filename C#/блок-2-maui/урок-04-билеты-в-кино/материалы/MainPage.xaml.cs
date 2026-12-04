using System;
using System.Collections.Generic;
using Microsoft.Maui.Controls;

namespace CinemaApp;

public partial class MainPage : ContentPage
{
    private List<int> filmPrices = new List<int> { 300, 350, 400 };

    public MainPage()
    {
        InitializeComponent();
    }

    private void OnNameCompleted(object? sender, EventArgs e)
    {
        string name = (NameEntry.Text ?? "").Trim();
        if (name == "")
        {
            GreetingLabel.Text = "Имя пока не введено";
        }
        else
        {
            GreetingLabel.Text = "Привет, " + name + "!";
        }
    }

    private void OnWishChanged(object? sender, TextChangedEventArgs e)
    {
        string newText = e.NewTextValue ?? "";
        LengthLabel.Text = "Символов: " + newText.Length + " из 80";
    }

    private void OnFilmChanged(object? sender, EventArgs e)
    {
        int index = FilmPicker.SelectedIndex;
        if (index < 0)
        {
            PriceLabel.Text = "Выбери фильм, чтобы увидеть цену";
            return;
        }
        PriceLabel.Text = "Цена одного билета: " + filmPrices[index] + " ₽";
    }

    private void OnCreateClicked(object? sender, EventArgs e)
    {
        TicketCard.IsVisible = false;

        string name = (NameEntry.Text ?? "").Trim();
        if (name == "")
        {
            StatusLabel.Text = "Сначала введи имя.";
            return;
        }

        int filmIndex = FilmPicker.SelectedIndex;
        if (filmIndex < 0)
        {
            StatusLabel.Text = "Выбери фильм из списка.";
            return;
        }

        if (!int.TryParse(CountEntry.Text, out int count))
        {
            StatusLabel.Text = "Количество билетов запиши целым числом.";
            return;
        }
        if (count < 1 || count > 5)
        {
            StatusLabel.Text = "Можно выбрать от 1 до 5 билетов.";
            return;
        }

        string film = FilmPicker.Items[filmIndex];
        int price = filmPrices[filmIndex];
        int total = price * count;

        string wish = (WishEditor.Text ?? "").Trim();
        string ticket = "Зритель: " + name + "\n"
                      + "Фильм: " + film + "\n"
                      + "Билетов: " + count + "\n"
                      + "Итого: " + total + " ₽";
        if (wish != "")
        {
            ticket += "\nПожелание: " + wish;
        }

        TicketLabel.Text = ticket;
        TicketCard.IsVisible = true;
        StatusLabel.Text = "Билет готов.";
    }
}
