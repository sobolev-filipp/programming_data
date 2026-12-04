using System;
using Microsoft.Maui.Controls;

namespace CinemaApp;

public partial class MainPage : ContentPage
{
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
        int price = 300;
        if (filmIndex == 1)
        {
            price = 350;
        }
        else if (filmIndex == 2)
        {
            price = 400;
        }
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
