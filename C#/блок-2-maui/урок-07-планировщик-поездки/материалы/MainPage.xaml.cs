using System;
using Microsoft.Maui.Controls;

namespace TravelPlannerApp;

public partial class MainPage : ContentPage
{
    public MainPage()
    {
        InitializeComponent();
    }

    private void OnCalculateClicked(object? sender, EventArgs e)
    {
        string from = (FromEntry.Text ?? "").Trim();
        string to = (ToEntry.Text ?? "").Trim();
        if (from == "" || to == "")
        {
            ResultLabel.Text = "Введи оба города.";
            return;
        }

        if (!int.TryParse(FlightMinutesEntry.Text, out int minutes)
            || minutes < 30 || minutes > 720)
        {
            ResultLabel.Text = "Время полёта: целое число от 30 до 720 минут.";
            return;
        }

        // В MAUI 10 свойства допускают null; эта запись подходит и для MAUI 8/9.
        DateTime? chosenDate = DepartureDatePicker.Date;
        TimeSpan? chosenTime = DepartureTimePicker.Time;
        if (chosenDate == null || chosenTime == null)
        {
            ResultLabel.Text = "Выбери дату и время вылета.";
            return;
        }

        DateTime departure = chosenDate.Value.Date + chosenTime.Value;
        TimeSpan flight = TimeSpan.FromMinutes(minutes);
        DateTime arrival = departure + flight;
        TimeSpan untilDeparture = departure - DateTime.Now;

        if (untilDeparture <= TimeSpan.Zero)
        {
            ResultLabel.Text = "Время вылета уже прошло. Выбери будущий рейс.";
            return;
        }

        ResultLabel.Text = "Маршрут: " + from + " → " + to + "\n"
            + "До вылета: " + untilDeparture.Days + " д "
            + untilDeparture.Hours + " ч " + untilDeparture.Minutes + " мин\n"
            + "Вылет: " + departure.ToString("dd.MM.yyyy HH:mm") + "\n"
            + "В пути: " + flight.Hours + " ч " + flight.Minutes + " мин\n"
            + "Прибытие: " + arrival.ToString("dd.MM.yyyy HH:mm");
    }
}
