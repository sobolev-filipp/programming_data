# Исходники MovieCatalogApp

Создай обычный **.NET MAUI App** с именем `MovieCatalogApp`. Замени содержимое `MainPage.xaml` и `MainPage.xaml.cs` файлами из этой папки. В `.csproj` менять ничего не требуется. На Windows выбери `Windows Machine` и F5; на Mac используй команды из [справочника среды](../../../справочники/среда-VisualStudio-и-VSCode.md). Если приложение показывает прежний экран, останови его, сохрани файлы и пересобери проект.

В проекте намеренно один экран и два изменённых файла. Класс `Movie` находится внизу/начале `MainPage.xaml.cs`, чтобы не добавлять отдельный файл до освоения `CollectionView`. В XAML `xmlns:local="clr-namespace:MovieCatalogApp"` позволяет указать тип `local:Movie` у шаблона.
