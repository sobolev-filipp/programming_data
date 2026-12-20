using System;
using Microsoft.Maui.Controls;

namespace SmartHomeApp;

public partial class MainPage : ContentPage
{
    private bool ready;

    public MainPage()
    {
        InitializeComponent();
        if (Application.Current != null)
            Application.Current.UserAppTheme = AppTheme.Light;
        ready = true;
        UpdateHome();
    }

    private void OnLightToggled(object? sender, ToggledEventArgs e)
    {
        if (!ready) return;
        if (Application.Current != null)
        {
            if (e.Value)
                Application.Current.UserAppTheme = AppTheme.Light;
            else
                Application.Current.UserAppTheme = AppTheme.Dark;
        }
        UpdateHome();
    }

    private void OnBrightnessChanged(object? sender, ValueChangedEventArgs e)
    {
        if (!ready) return;
        UpdateHome();
    }

    private void OnTempChanged(object? sender, ValueChangedEventArgs e)
    {
        if (!ready) return;
        UpdateHome();
    }

    private void UpdateHome()
    {
        int brightness = (int)Math.Round(BrightnessSlider.Value);
        int temperature = (int)TempStepper.Value;

        TempLabel.Text = temperature + " °C";
        if (LightSwitch.IsToggled)
        {
            LightLabel.Text = "Свет включён";
            BrightnessLabel.Text = "Яркость: " + brightness + " %";
            BrightnessSlider.IsEnabled = true;
            BrightnessBar.Progress = brightness / 100.0;
            SummaryLabel.Text = "Свет включён, температура " + temperature + " °C";
        }
        else
        {
            LightLabel.Text = "Свет выключен";
            BrightnessLabel.Text = "Свет выключен (сохранено " + brightness + " %)";
            BrightnessSlider.IsEnabled = false;
            BrightnessBar.Progress = 0;
            SummaryLabel.Text = "Свет выключен, температура " + temperature + " °C";
        }
    }

    private void OnResetClicked(object? sender, EventArgs e)
    {
        LightSwitch.IsToggled = true;
        BrightnessSlider.Value = 60;
        TempStepper.Value = 22;
        UpdateHome();
    }
}
