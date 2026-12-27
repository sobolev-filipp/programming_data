using System;
using System.Collections.ObjectModel;
using System.Linq;
using Microsoft.Maui.Controls;

namespace MovieCatalogApp;

public class Movie
{
    public string Title { get; set; }
    public string Genre { get; set; }
    public string Poster { get; set; }

    public Movie(string title, string genre, string poster)
    {
        Title = title;
        Genre = genre;
        Poster = poster;
    }
}

public partial class MainPage : ContentPage
{
    private readonly ObservableCollection<Movie> movies = new();

    public MainPage()
    {
        InitializeComponent();
        MoviesView.ItemsSource = movies;
        movies.Add(new Movie("Тайна маяка", "Приключения", "poster_lighthouse.png"));
        movies.Add(new Movie("Звёздный маршрут", "Фантастика", "poster_space.png"));
    }

    private void OnAddClicked(object? sender, EventArgs e)
    {
        string title = (TitleEntry.Text ?? "").Trim();
        string genre = (GenreEntry.Text ?? "").Trim();
        if (title == "" || genre == "")
        {
            StatusLabel.Text = "Введи название и жанр.";
            return;
        }

        movies.Add(new Movie(title, genre, "poster_default.png"));
        TitleEntry.Text = "";
        GenreEntry.Text = "";
        StatusLabel.Text = "Фильм добавлен. Всего: " + movies.Count;
    }

    private void OnRemoveClicked(object? sender, EventArgs e)
    {
        if (MoviesView.SelectedItem is not Movie selected)
        {
            StatusLabel.Text = "Сначала выбери фильм в списке.";
            return;
        }

        MoviesView.SelectedItem = null;
        movies.Remove(selected);
        StatusLabel.Text = "Фильм удалён. Осталось: " + movies.Count;
    }

    private void OnSelectionChanged(object? sender, SelectionChangedEventArgs e)
    {
        if (e.CurrentSelection.FirstOrDefault() is Movie selected)
        {
            StatusLabel.Text = "Выбран фильм: " + selected.Title;
        }
    }

    private void OnMoviesViewSizeChanged(object? sender, EventArgs e)
    {
        if (sender is not CollectionView view ||
            view.ItemsLayout is not GridItemsLayout grid)
            return;

        double width = view.Width;
        if (width <= 0) return;

        int columns = width >= 900 ? 3 : width >= 560 ? 2 : 1;
        if (grid.Span != columns)
            grid.Span = columns;
    }
}
