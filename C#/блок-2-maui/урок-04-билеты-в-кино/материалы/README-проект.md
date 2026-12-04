# Проект CinemaApp

Создай стандартный проект **.NET MAUI App** с именем `CinemaApp`. Замени только `MainPage.xaml` и `MainPage.xaml.cs` файлами из этой папки. `AppShell`, `Platforms` и `.csproj` остаются от шаблона. Если твоё имя проекта отличается, одновременно исправь `x:Class` и `namespace`. При выборе фильма под списком сразу появляется цена одного билета; названия в `Picker.Items` и числа в `filmPrices` должны идти в одинаковом порядке.

На Windows выбери **Windows Machine** и нажми F5. На Mac из папки с `.csproj` выполни `dotnet build -t:Run -f net10.0-maccatalyst` для проекта .NET 10. Для другой версии используй TFM из `.csproj`. Отдельных картинок или NuGet-пакетов приложение не требует.
