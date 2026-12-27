# MAUI: справочник по урокам 1–8

> Постоянный адрес этого файла: `C#/Справочник-MAUI.md`. Ссылка есть в [главном README](README.md) и [README блока 2](блок-2-maui/README.md). Название файла не меняется при добавлении новых уроков.

> Этот справочник помогает **самостоятельно повторить второй блок по урок 8 включительно**. Здесь есть запуск проекта, объяснение XAML и C#, свойства изученных элементов, события с точными параметрами обработчиков и несколько готовых маленьких примеров. Если забыл `if`, массивы или методы C#, открой [общий справочник](Справочник.md).

**Как пользоваться:** сначала найди задачу в [быстром указателе](#быстрый-указатель), затем посмотри таблицу элемента и пример. XAML-фрагменты вставляют **внутрь страницы или контейнера**, C#-обработчики — **внутрь класса `MainPage`** в `MainPage.xaml.cs`. Примеры независимы: одинаковые имена в разных фрагментах не означают, что их нужно все вставить в один файл.

## Быстрый указатель

| Мне нужно… | Где искать | В каком уроке впервые встретилось |
|---|---|---|
| создать и запустить проект | [Windows и Mac](#создание-и-запуск-проекта) | 1 |
| понять XAML и `x:Name` | [Страница и связь файлов](#страница-xaml-и-файл-c) | 1 |
| показать текст, кнопку, картинку | [Базовые элементы](#этап-1-текст-кнопка-и-картинка) | 1 |
| расположить элементы в колонке или строке | [Контейнеры](#этап-2-контейнеры-и-оформление) | 2 |
| разместить кнопки по ячейкам | [Grid](#этап-3-grid-и-калькулятор) | 3 |
| получить текст и проверить число | [Entry и Editor](#этап-4-текстовые-поля-и-проверка-ввода) | 2, 4 |
| выбрать один или несколько вариантов | [Picker, CheckBox, RadioButton](#этап-5-выбор-вариантов) | 2, 5 |
| изменить яркость или температуру | [Switch, Slider, Stepper, ProgressBar](#этап-6-панель-умного-дома) | 6 |
| выбрать дату и время поездки | [DatePicker и TimePicker](#этап-7-дата-время-и-поездка) | 7 |
| показать каталог объектов | [Класс, коллекция и CollectionView](#этап-8-класс-коллекция-и-collectionview) | 8 |
| разложить карточки по колонкам | [Изображения, сетка и перенос](#изображения-сетка-и-перенос) | 8 |
| разобраться с `sender` и `e` | [События](#события-и-параметры-обработчика) | 1–6 |
| взять несколько случаев вместе | [Готовый пример](#полный-небольшой-пример-анкета-кружка) | повторение |

---

## Создание и запуск проекта

> **MAUI** позволяет написать приложение с окном на C# и XAML. В наших занятиях ученики работают на **Windows в Visual Studio**, преподаватель — на **Mac в VS Code**. Проекты собираются для выбранной платформы; одно и то же окно может немного отличаться на Windows и Mac.

### Windows: Visual Studio

1. Установи Visual Studio с нагрузкой **.NET Multi-platform App UI development**. Для курса на **.NET 10** нужна подходящая версия Visual Studio; если в классе стоит VS 2022 с .NET 8/9, выбирай установленный совместимый шаблон. Сверь версии в [справочнике среды](справочники/среда-VisualStudio-и-VSCode.md).
2. Открой Visual Studio → **Create a new project** → найди **.NET MAUI App** (не MAUI Blazor) → **Next**.
3. Дай проекту имя, например `ClubApp`. Сохрани его в локальной папке, где есть права на запись.
4. В Solution Explorer найди `MainPage.xaml` и вложенный `MainPage.xaml.cs`. Сначала поменяй только эти два файла.
5. Рядом с кнопкой запуска выбери **Windows Machine**. Нажми **F5**. Первый запуск может быть дольше обычного.
6. После правок сохрани файлы, останови отладку (**Shift+F5**) и снова нажми **F5**. Если видишь старую версию, выбери **Build → Rebuild Solution**.

### Mac: VS Code и терминал

Нужны .NET SDK, MAUI workload и **полный Xcode** для Mac Catalyst. Установку, выбор совместимой версии Xcode и устранение ошибок после обновлений macOS/iOS смотри в [подробной инструкции среды](справочники/среда-VisualStudio-и-VSCode.md#-maui-блоки-23--подробно). Команды ниже выполняются в терминале **из папки с `.csproj`**:

```bash
dotnet --version
dotnet workload list
dotnet new maui -n ClubApp
cd ClubApp
code .
dotnet build -f net10.0-maccatalyst
dotnet build -t:Run -f net10.0-maccatalyst
```

- `dotnet new maui` создаёт проект, а не только файл страницы.
- `-f net10.0-maccatalyst` выбирает платформу Mac Catalyst. Если `.csproj` рассчитан на .NET 8/9, подставь его фактическую версию.
- После изменения кода сохрани XAML и C#, закрой старое окно, заново выполни `dotnet build -t:Run -f ...`. Если сборка успешна, но окно старое — сделай `dotnet build -t:Rebuild -f ...`.
- Не меняй `.csproj` наугад ради одной ошибки: сначала прочти **первое** сообщение сборки.

| Симптом | С чего начать |
|---|---|
| шаблона MAUI нет | проверить нагрузку MAUI в Visual Studio Installer или `dotnet workload list` |
| C# не видит `x:Name` | проверить `x:Class`, namespace, совпадение имён; пересобрать проект |
| XAML не открывается | найти первую ошибку разметки: закрывающий тег, кавычки, свойство |
| старое окно после правок | сохранить оба файла, остановить запуск и пересобрать |
| Mac сообщает о Xcode/SDK/signing | проверить совместимость Xcode и MAUI; подробный [разбор ошибок](справочники/среда-VisualStudio-и-VSCode.md#5а--главное-правило-xcode-и-maui-workload-должны-совпадать-по-версии) |
| Windows сообщает о развёртывании | проверить Windows Machine, режим разработчика и локальную папку; см. [диагностику](справочники/среда-VisualStudio-и-VSCode.md#4а-windows-стандартный-maui-проект-не-запускается-инструкция-для-преподавателя) |

### Какие файлы в проекте

| Файл или папка | Зачем нужен | Когда меняем в уроках 1–6 |
|---|---|---|
| `MainPage.xaml` | внешний вид страницы | почти на каждом уроке |
| `MainPage.xaml.cs` | логика, обработчики событий | почти на каждом уроке |
| `App.xaml`, `App.xaml.cs` | запуск приложения и общие ресурсы | обычно оставляем из шаблона |
| `AppShell.xaml` | оболочка и стартовая страница | обычно оставляем из шаблона |
| `Resources/Images` | изображения приложения | когда добавляем картинку |
| `ИмяПроекта.csproj` | платформы, версия .NET, параметры сборки | только если понимаем, что меняем |

**Новая страница:** в Visual Studio добавляют **.NET MAUI ContentPage (XAML)** через **Add → New Item**. На Mac страницу можно создать двумя согласованными файлами `SecondPage.xaml` и `SecondPage.xaml.cs` с одинаковым `x:Class` и namespace; точные шаги и пример файлов есть в [справочнике среды](справочники/среда-VisualStudio-и-VSCode.md#8-как-создать-новую-страницу-экран). **Переходы между страницами изучаются позже**, поэтому в уроках 1–6 все итоговые проекты остаются на одной странице.

---

## Страница XAML и файл C#

> **XAML** описывает, *что находится на экране*. **Code-behind** (`.xaml.cs`) описывает, *что происходит после действия пользователя*. Оба файла образуют один класс страницы.

```xml
<ContentPage xmlns="http://schemas.microsoft.com/dotnet/2021/maui"
             xmlns:x="http://schemas.microsoft.com/winfx/2009/xaml"
             x:Class="ClubApp.MainPage">
    <VerticalStackLayout Padding="20" Spacing="12">
        <Label x:Name="MessageLabel" Text="Привет!" />
        <Button Text="Нажми" Clicked="OnHelloClicked" />
    </VerticalStackLayout>
</ContentPage>
```

```csharp
using System;
using Microsoft.Maui.Controls;

namespace ClubApp;

public partial class MainPage : ContentPage
{
    public MainPage()
    {
        InitializeComponent(); // создаёт элементы из XAML
    }

    private void OnHelloClicked(object? sender, EventArgs e)
    {
        MessageLabel.Text = "Кнопка нажата";
    }
}
```

**Что обязательно совпадает:**

- `x:Class="ClubApp.MainPage"` ↔ `namespace ClubApp;` и `class MainPage`;
- `Clicked="OnHelloClicked"` ↔ имя метода `OnHelloClicked`;
- `x:Name="MessageLabel"` ↔ обращение `MessageLabel.Text` **после** `InitializeComponent()`.

`ContentPage` содержит **одно** прямое содержимое. Если нужно несколько элементов, помести внутрь контейнер (`VerticalStackLayout` или `Grid`). `x:Name` нужен, когда ты хочешь обратиться к конкретному элементу из C#; у каждого такого элемента на странице имя должно быть уникальным.

### Общие свойства элементов

Эти свойства встречаются у многих элементов; специальная таблица ниже показывает **дополнительные** свойства каждого контрола.

| Свойство | Тип, значения | Для чего | XAML ↔ C# |
|---|---|---|---|
| `x:Name` | имя латиницей | доступ из кода | `x:Name="TitleLabel"` ↔ `TitleLabel` |
| `IsVisible` | `True` / `False` | показать или скрыть | `IsVisible="False"` ↔ `TitleLabel.IsVisible = false;` |
| `IsEnabled` | `True` / `False` | разрешить действие | `IsEnabled="False"` ↔ `SaveButton.IsEnabled = false;` |
| `BackgroundColor` | цвет, например `#22364B` | фон элемента | `BackgroundColor="Blue"` ↔ `Colors.Blue` |
| `WidthRequest`, `HeightRequest` | число больше 0 | желаемый размер | `HeightRequest="100"` ↔ `HeightRequest = 100` |
| `HorizontalOptions`, `VerticalOptions` | `Start`, `Center`, `End`, `Fill` | место внутри контейнера | `HorizontalOptions="Center"` ↔ `LayoutOptions.Center` |
| `Margin` | одно число либо 2/4 числа | отступ **вокруг** элемента | `Margin="8"` ↔ `new Thickness(8)` |

**Цвета:** в XAML можно написать `Blue`, `White`, `#FF00FF`; в C# — `Colors.Blue`, `Color.FromArgb("#FF00FF")`, `Color.FromRgb(255, 0, 255)`. `Colors.Red` и `Color.FromArgb(...)` — значения типа `Color`. Если фон тёмный, проверь читаемость текста.

---

## События и параметры обработчика

> **Событие** — сигнал «что-то произошло». **Обработчик** — метод, который MAUI вызывает по этому сигналу. Первая часть параметров у всех наших обработчиков — `object? sender`: элемент, пославший сигнал. Вторая часть — `e`: данные события, и её **тип зависит от события**.

| Элемент | Событие | Полная сигнатура метода | Что читать внутри |
|---|---|---|---|
| Button | `Clicked` | `OnClick(object? sender, EventArgs e)` | `sender` как Button; у `e` нет данных о тексте |
| Entry / Editor | `TextChanged` | `OnText(object? sender, TextChangedEventArgs e)` | `e.OldTextValue`, `e.NewTextValue` (`string?`) |
| Entry | `Completed` | `OnDone(object? sender, EventArgs e)` | `((Entry)sender).Text` после проверки типа |
| Picker | `SelectedIndexChanged` | `OnPick(object? sender, EventArgs e)` | `Picker.SelectedIndex` или `SelectedItem`; не `e.Value` |
| CheckBox / RadioButton | `CheckedChanged` | `OnCheck(object? sender, CheckedChangedEventArgs e)` | `e.Value` (`bool`) |
| Switch | `Toggled` | `OnToggle(object? sender, ToggledEventArgs e)` | `e.Value` (`bool`) |
| Slider / Stepper | `ValueChanged` | `OnValue(object? sender, ValueChangedEventArgs e)` | `e.OldValue`, `e.NewValue` (`double`) |
| DatePicker | `DateSelected` | `OnDate(object? sender, DateChangedEventArgs e)` | `e.OldDate`, `e.NewDate` |
| TimePicker | `TimeSelected` (MAUI 9+) | `OnTime(object? sender, TimeChangedEventArgs e)` | `e.OldTime`, `e.NewTime` |
| CollectionView | `SelectionChanged` | `OnPickMovie(object? sender, SelectionChangedEventArgs e)` | `e.CurrentSelection`, `e.PreviousSelection` |
| CollectionView | `SizeChanged` | `OnResize(object? sender, EventArgs e)` | `((CollectionView)sender).Width` после проверки типа |

`object?` означает: значение может быть `null`. **Не пиши `(Button)sender` без проверки**, если не уверен в источнике. Проверка типа одновременно даёт переменную нужного типа:

```csharp
private void OnAnyButtonClicked(object? sender, EventArgs e)
{
    if (sender is not Button button) return;
    MessageLabel.Text = "Нажали: " + button.Text;
}
```

Так один метод можно назначить нескольким кнопкам. В XAML у каждой пишут `Clicked="OnAnyButtonClicked"`. Если элемент уже имеет `x:Name`, проще обратиться прямо к нему: `NameEntry.Text`, `FilmPicker.SelectedIndex`. Если одинаковый обработчик обслуживает **несколько** элементов, `sender` помогает узнать, какой именно изменился.

**Важно:** `TextChanged`, `Toggled`, `CheckedChanged` и `ValueChanged` могут сработать и тогда, когда значение изменил **код**, а не ученик. При создании страницы начальные значения тоже могут вызвать события. Если обработчик обращается к ещё не созданному элементу, используй приём `ready` из [урока 6](блок-2-maui/урок-06-умный-дом/урок.md#6-события-и-порядок-запуска-страницы).

---

## Этап 1. Текст, кнопка и картинка

### Label — текст на экране

> **Label** показывает текст, но пользователь не редактирует его напрямую. Сюда выводят заголовок, цену, ошибку или результат.

| Свойство | Допустимые значения | Что меняет |
|---|---|---|
| `Text` | любая строка | надпись |
| `TextColor` | цвет (`White`, `#22364B`) | цвет букв |
| `FontSize` | положительное число | размер букв |
| `FontAttributes` | `None`, `Bold`, `Italic`, `Bold, Italic` | начертание |
| `HorizontalTextAlignment`, `VerticalTextAlignment` | `Start`, `Center`, `End` | выравнивание текста |
| `LineBreakMode` | например, `WordWrap`, `TailTruncation` | перенос или обрезка |
| `MaxLines` | целое число больше 0 | сколько строк показать |

XAML: `<Label x:Name="ResultLabel" Text="Ожидаем..." FontSize="20" TextColor="Blue" />`

C#: `Label label = new Label { Text = "Готово", FontSize = 20, TextColor = Colors.Blue };`. Это **новый** элемент; если Label уже есть в XAML, меняй его так: `ResultLabel.Text = "Готово";`.

У Label в этих уроках нет своего изучаемого события ввода. Он **показывает** результат других событий.

### Button — действие по нажатию

> **Button** запускает обработчик при нажатии. Удобен для «Показать», «Сбросить», «Оформить».

| Свойство | Допустимые значения | Что меняет |
|---|---|---|
| `Text` | строка | подпись на кнопке |
| `TextColor`, `BackgroundColor` | цвет | буквы и фон |
| `FontSize` | положительное число | размер подписи |
| `CornerRadius` | неотрицательное целое | скругление углов |
| `IsEnabled` | `True` / `False` | можно ли нажать |

XAML: `<Button Text="Сбросить" Clicked="OnResetClicked" />`

C#: `Button reset = new Button { Text = "Сбросить" }; reset.Clicked += OnResetClicked;` — если создаёшь кнопку программно. Сам метод: `private void OnResetClicked(object? sender, EventArgs e) { ResultLabel.Text = "Сброшено"; }`. В `EventArgs e` нет текста кнопки; прочти `sender` после проверки `sender is Button button`.

### Image — картинка из ресурсов

> **Image** показывает файл картинки. Положи файл, например `mood.png`, в `Resources/Images` проекта.

| Свойство | Допустимые значения | Что меняет |
|---|---|---|
| `Source` | имя ресурса, например `mood.png` | какую картинку показать |
| `Aspect` | `AspectFit`, `AspectFill`, `Fill`, `Center` | как поместить картинку в область |
| `WidthRequest`, `HeightRequest` | положительное число | желаемый размер |
| `IsVisible` | `True` / `False` | показать или скрыть |

XAML: `<Image x:Name="MoodImage" Source="mood.png" Aspect="AspectFit" HeightRequest="120" />`

C#: `Image image = new Image { Source = "mood.png", Aspect = Aspect.AspectFit };`. Для готового из XAML: `MoodImage.Source = "happy.png";`. Здесь изображение меняется в **обработчике кнопки**, отдельное событие Image мы не изучали.

**Проверь:** имя файла в `Resources/Images` и в `Source` должно совпадать. Не используй Windows-путь `C:\...` как имя ресурса приложения.

---

## Этап 2. Контейнеры и оформление

> **Контейнер** раскладывает другие элементы по экрану. Он не заменяет кнопку или надпись: внутрь контейнера кладут кнопки, надписи и даже другие контейнеры.

### VerticalStackLayout и HorizontalStackLayout

- `VerticalStackLayout` размещает детей **сверху вниз**.
- `HorizontalStackLayout` размещает детей **слева направо**.
- Если строка должна находиться внутри колонки, помести HorizontalStackLayout **внутрь** VerticalStackLayout.

| Свойство | Тип и значения | Эффект |
|---|---|---|
| `Spacing` | `double`, число от 0 | промежуток **между** соседними детьми |
| `Padding` | число, два или четыре числа | отступ **внутри** контейнера от краёв |
| `HorizontalOptions`, `VerticalOptions` | `Start`, `Center`, `End`, `Fill` | место контейнера в родителе |
| `MaximumWidthRequest` | положительное число | ограничить ширину большого экрана |

```xml
<VerticalStackLayout Padding="20" Spacing="12">
    <Label Text="Выбор фильма" />
    <HorizontalStackLayout Spacing="8">
        <Button Text="Назад" />
        <Button Text="Далее" />
    </HorizontalStackLayout>
</VerticalStackLayout>
```

```csharp
VerticalStackLayout column = new VerticalStackLayout { Padding = new Thickness(20), Spacing = 12 };
HorizontalStackLayout row = new HorizontalStackLayout { Spacing = 8 };
row.Children.Add(new Button { Text = "Назад" });
row.Children.Add(new Button { Text = "Далее" });
column.Children.Add(new Label { Text = "Выбор фильма" });
column.Children.Add(row);
```

Событий выбора у контейнеров в наших уроках нет: они **располагают**, а не собирают ответ пользователя. `Spacing` — между детьми, `Padding` — внутри контейнера, `Margin` — снаружи отдельного элемента. Если кнопки должны занять точные ячейки, используй Grid.

### Border и RoundRectangle

> **Border** создаёт карточку с рамкой и фоном. Прямо внутри Border может быть **один** элемент; для нескольких положи внутрь стек. **RoundRectangle** описывает скруглённую форму рамки.

| Свойство | Значения | Что меняет |
|---|---|---|
| `Stroke` | цвет или кисть | цвет границы |
| `StrokeThickness` | число от 0 | толщина границы |
| `StrokeShape` | `RoundRectangle 16`, `Rectangle` или объект формы | форма края |
| `BackgroundColor` | цвет | фон карточки |
| `Padding` | отступ | место между рамкой и содержимым |
| `CornerRadius` у RoundRectangle | одно число либо четыре числа | скругление углов |

```xml
<Border Stroke="Blue" StrokeThickness="2" StrokeShape="RoundRectangle 16"
        BackgroundColor="#EDF4FC" Padding="12">
    <Label Text="Карточка готова" />
</Border>
```

```csharp
Border card = new Border
{
    Stroke = Colors.Blue,
    StrokeThickness = 2,
    StrokeShape = new Microsoft.Maui.Controls.Shapes.RoundRectangle
    {
        CornerRadius = new CornerRadius(16)
    },
    Padding = new Thickness(12),
    Content = new Label { Text = "Карточка готова" }
};
```

У Border и RoundRectangle мы не изучали событий выбора. Пример «показать билет после проверки»: `TicketCard.IsVisible = true;` — меняем уже созданный Border.

### ScrollView и BoxView

> **ScrollView** даёт прокрутку длинной странице. Как и Border, он получает **один** прямой дочерний элемент; обычно это стек с несколькими контролами. **BoxView** — простая цветная фигура, удобная для линии или цветного блока.

| Элемент и свойство | Значения | Пример |
|---|---|---|
| `ScrollView.Orientation` | `Vertical`, `Horizontal`, `Both` | `Orientation="Vertical"` |
| `ScrollView.Content` | один элемент | стек со всеми полями |
| `BoxView.Color` | цвет | `Color="Gray"` |
| `BoxView.HeightRequest`, `.WidthRequest` | число | `HeightRequest="2"` |

```xml
<ScrollView>
    <VerticalStackLayout Spacing="10">
        <Label Text="Анкета" />
        <BoxView Color="Gray" HeightRequest="2" />
        <Entry Placeholder="Имя" />
    </VerticalStackLayout>
</ScrollView>
```

C#: `ScrollView scroll = new ScrollView { Content = new VerticalStackLayout() };` и `BoxView line = new BoxView { Color = Colors.Gray, HeightRequest = 2 };`. У этих элементов в наших уроках нет собственных обработчиков ввода: они помогают показать форму.

---

## Этап 3. Grid и калькулятор

> **Grid** раскладывает элементы по **строкам и столбцам**. Их пересечение — ячейка. Нумерация начинается с **0**: верхняя строка `Grid.Row="0"`, левый столбец `Grid.Column="0"`.

| Свойство | Значения | Как понимать |
|---|---|---|
| `RowDefinitions` | список высот `Auto`, `100`, `*`, `2*` | сколько строк и как делят высоту |
| `ColumnDefinitions` | список ширин `Auto`, `100`, `*`, `2*` | сколько столбцов и как делят ширину |
| `RowSpacing`, `ColumnSpacing` | неотрицательное число | промежутки между полосами |
| `Padding` | число или несколько чисел | внутренний край сетки |
| `Grid.Row`, `Grid.Column` | индекс от 0 | ячейка ребёнка |
| `Grid.RowSpan`, `Grid.ColumnSpan` | целое число от 1 | сколько строк/столбцов занять |

`RowDefinition.Height` и `ColumnDefinition.Width` подчиняются тем же правилам размеров. **`Auto`** берёт размер по содержимому; **число** задаёт фиксированный размер в единицах MAUI; **`*`** делит свободное место, **`2*`** берёт две доли. При изменении размера окна звёздочные строки и столбцы меняются, а фиксированные остаются.

```xml
<Grid RowDefinitions="Auto,*,*" ColumnDefinitions="*,*"
      RowSpacing="8" ColumnSpacing="8" Padding="12">
    <Label Text="Экран" Grid.Row="0" Grid.Column="0"
           Grid.ColumnSpan="2" />
    <Button Text="1" Grid.Row="1" Grid.Column="0" />
    <Button Text="2" Grid.Row="1" Grid.Column="1" />
    <Button Text="=" Grid.Row="2" Grid.Column="0"
            Grid.ColumnSpan="2" />
</Grid>
```

**Почему `Grid.Column` написано у Button?** Это **присоединённое свойство**: кнопка сообщает своему родителю Grid, в какой ячейке её расположить. В коде можно сделать то же самое:

```csharp
Grid grid = new Grid { RowSpacing = 8, ColumnSpacing = 8 };
grid.RowDefinitions.Add(new RowDefinition { Height = GridLength.Auto });
grid.RowDefinitions.Add(new RowDefinition { Height = new GridLength(1, GridUnitType.Star) });
grid.ColumnDefinitions.Add(new ColumnDefinition { Width = new GridLength(1, GridUnitType.Star) });
Button one = new Button { Text = "1" };
Grid.SetRow(one, 1);
Grid.SetColumn(one, 0);
grid.Add(one);
```

Grid сам **не** вычисляет результат калькулятора. Кнопки вызывают `Clicked`, а поля класса хранят первое число и выбранную операцию **между нажатиями**. Локальная переменная внутри обработчика исчезнет после его завершения. [Разбор калькулятора по шагам](блок-2-maui/урок-03-grid-калькулятор/урок.md).

**Частые ошибки:** использовать индекс 1 для первой строки; забыть `ColumnDefinitions` и ожидать два столбца; путать `ColumnSpan="2"` с `Column="2"`; класть ProgressBar или Slider в слишком узкий столбец `Auto`.

---

## Этап 4. Текстовые поля и проверка ввода

### Entry — одна строка

> **Entry** принимает одну строку текста. Даже при `Keyboard="Numeric"` свойство `Text` остаётся текстом; число нужно отдельно прочитать и проверить.

| Свойство | Тип, значения | Для чего |
|---|---|---|
| `Text` | `string?`, ввод пользователя | что написано в поле |
| `Placeholder` | строка | подсказка, пока поле пустое; **не** значение `Text` |
| `Keyboard` | `Default`, `Numeric`, `Email`, `Telephone` и др. | подходящая клавиатура на устройстве |
| `MaxLength` | целое число от 0 | ограничить число символов; 0 запрещает ввод |
| `IsPassword` | `True` / `False` | скрыть набираемые символы |
| `IsReadOnly` | `True` / `False` | разрешить только чтение |

XAML:

```xml
<Entry x:Name="AgeEntry" Placeholder="Возраст" Keyboard="Numeric"
       MaxLength="3" TextChanged="OnAgeChanged" Completed="OnAgeCompleted" />
```

C#: `Entry entry = new Entry { Placeholder = "Возраст", Keyboard = Keyboard.Numeric, MaxLength = 3 };`. Чтобы прочитать **готовый** элемент, обращайся к `AgeEntry.Text`.

| Событие | Параметры метода | Что прочитать |
|---|---|---|
| `TextChanged` | `object? sender, TextChangedEventArgs e` | `e.OldTextValue`, `e.NewTextValue` |
| `Completed` | `object? sender, EventArgs e` | текст в `Entry.Text`; в `e` его нет |

```csharp
private void OnAgeChanged(object? sender, TextChangedEventArgs e)
{
    if (sender is not Entry entry) return;
    CountLabel.Text = "Символов: " + (e.NewTextValue ?? "").Length;
    // entry.Text — текущее содержимое именно этого поля.
}

private void OnAgeCompleted(object? sender, EventArgs e)
{
    if (sender is not Entry entry) return;
    if (int.TryParse(entry.Text, out int age) && age >= 0)
        ResultLabel.Text = "Возраст: " + age;
    else
        ResultLabel.Text = "Введи целый неотрицательный возраст";
}
```

`Completed` обычно связан с действием Enter/Return; на Windows он может возникнуть и при переходе Tab. **Не используй `Convert.ToInt32` для непроверенного ввода**: ученик может оставить поле пустым.

### Editor — несколько строк

> **Editor** предназначен для заметки или пожелания в несколько строк. `Text` также может быть пустым или `null`.

| Свойство | Тип, значения | Для чего |
|---|---|---|
| `Text`, `Placeholder` | `string?`, строка | введённый текст и подсказка |
| `MaxLength` | целое число | ограничить длину |
| `HeightRequest` | положительное число | задать высоту вручную |
| `AutoSize` | `Disabled` или `TextChanges` | расширять поле по тексту |
| `IsReadOnly` | `True` / `False` | запретить изменение |

XAML: `<Editor x:Name="WishEditor" Placeholder="Пожелание" MaxLength="80" HeightRequest="100" TextChanged="OnWishChanged" />`

C#: `Editor editor = new Editor { Placeholder = "Пожелание", HeightRequest = 100 };`. Если нужно читать существующее поле: `string wish = WishEditor.Text ?? "";`.

`TextChanged` имеет **те же** аргументы, что у Entry:

```csharp
private void OnWishChanged(object? sender, TextChangedEventArgs e)
{
    if (sender is not Editor) return;
    string text = e.NewTextValue ?? "";
    LengthLabel.Text = "Символов: " + text.Length + " из 80";
}
```

`HeightRequest` и `AutoSize="TextChanges"` — два разных способа управлять высотой. Не задавай оба без нужды. В наших уроках результат ввода Editor получаем через `TextChanged` или читаем `WishEditor.Text` по кнопке. У Editor есть и `Completed`, но его поведение зависит от платформы; для сохранения формы в курсе используем отдельную кнопку.

---

## Этап 5. Выбор вариантов

### Picker — один пункт из списка

> **Picker** раскрывает список и даёт выбрать **один** пункт. Пока выбора нет, `SelectedIndex` равен **`-1`**. После выбора первого пункта индекс равен **`0`**.

| Свойство | Тип, значения | Для чего |
|---|---|---|
| `Title` | строка | подсказка до выбора |
| `Items` | коллекция строк | пункты простого списка |
| `SelectedIndex` | `int`: `-1`, `0`, `1`… | позиция выбранного пункта |
| `SelectedItem` | объект или `null` | выбранное значение |
| `IsEnabled` | `True` / `False` | можно ли открыть список |

Вариант XAML с готовыми пунктами:

```xml
<Picker x:Name="FilmPicker" Title="Выбери фильм"
        SelectedIndexChanged="OnFilmChanged">
    <Picker.Items>
        <x:String>Комета</x:String>
        <x:String>Океан</x:String>
    </Picker.Items>
</Picker>
```

Вариант C# из **уже знакомого массива**: оставь `<Picker x:Name="BasePicker" Title="Выбери основу" />` без пунктов и **после `InitializeComponent()`** добавь их:

```csharp
string[] baseNames = { "Тонкая", "Пышная" };
foreach (string name in baseNames)
    BasePicker.Items.Add(name);
```

Создание нового элемента целиком: `Picker picker = new Picker { Title = "Выбери основу" }; picker.Items.Add("Тонкая");`. Не заполняй один и тот же список одновременно в XAML и C#: получишь дубликаты.

`SelectedIndexChanged` передаёт `object? sender, EventArgs e`. В `e` **нет** выбранной строки, поэтому читаем Picker:

```csharp
private void OnFilmChanged(object? sender, EventArgs e)
{
    if (sender is not Picker picker) return;
    int index = picker.SelectedIndex;
    if (index < 0) return; // ещё ничего не выбрано
    PriceLabel.Text = "Фильм: " + picker.Items[index];
}
```

**Связать фильм и цену:** `string[] films = { "Комета", "Океан" }; int[] prices = { 300, 400 };`. Оба массива должны иметь одинаковый порядок. После проверки индекса `prices[index]` — цена выбранного фильма. [Рабочий пример из урока 4](блок-2-maui/урок-04-билеты-в-кино/урок.md).

### CheckBox — независимый флажок

> **CheckBox** хранит `bool`: отмечен (`true`) или нет (`false`). Два флажка независимы, поэтому можно выбрать **оба**.

| Свойство | Значения | Для чего |
|---|---|---|
| `IsChecked` | `True` / `False` | состояние флажка |
| `Color` | цвет, например `OrangeRed` | цвет отметки |
| `IsEnabled` | `True` / `False` | доступность |

XAML: `<CheckBox x:Name="CheeseCheck" Color="OrangeRed" CheckedChanged="OnExtraChanged" />` и рядом `<Label Text="Сыр +50 ₽" />`.

C#: `CheckBox check = new CheckBox { IsChecked = true, Color = Colors.OrangeRed };`. Для элемента из XAML: `CheeseCheck.IsChecked`.

```csharp
private void OnExtraChanged(object? sender, CheckedChangedEventArgs e)
{
    if (sender is not CheckBox) return;
    ExtraLabel.Text = e.Value ? "Добавка выбрана" : "Без добавки";
}
```

`e.Value` — **новое** значение того CheckBox, от которого пришло событие. Если нужно посчитать сразу **все** добавки, удобнее перечитать по `x:Name` состояния всех флажков в общем методе.

### RadioButton — ровно один вариант группы

> **RadioButton** выбирает **один** пункт среди кнопок с одинаковым `GroupName`. Для размера пиццы это подходит лучше CheckBox: маленькая и большая одновременно невозможны.

| Свойство | Значения | Для чего |
|---|---|---|
| `Content` | строка или элемент интерфейса | подпись рядом с кружком |
| `GroupName` | одна и та же строка у группы | сделать варианты взаимно исключающими |
| `IsChecked` | `True` / `False` | выбран ли этот вариант |
| `IsEnabled` | `True` / `False` | доступность |

```xml
<RadioButton x:Name="SmallRadio" Content="Маленькая" GroupName="PizzaSize"
             CheckedChanged="OnSizeChanged" />
<RadioButton x:Name="LargeRadio" Content="Большая" GroupName="PizzaSize"
             CheckedChanged="OnSizeChanged" />
```

C#: `RadioButton radio = new RadioButton { Content = "Маленькая", GroupName = "PizzaSize" };`. Можно изменить подпись **готовой** кнопки: `SmallRadio.Content = "Маленькая — 300 ₽";`.

```csharp
private void OnSizeChanged(object? sender, CheckedChangedEventArgs e)
{
    if (sender is not RadioButton radio) return;
    if (!e.Value) return; // прежний вариант снялся
    ChoiceLabel.Text = "Выбрано: " + radio.Content;
}
```

При переходе на другой размер событие может прийти **дважды**: прежняя кнопка станет `false`, новая — `true`. Если общий метод пересчитывает цену, ему удобно читать `SmallRadio.IsChecked`, `MediumRadio.IsChecked`, `LargeRadio.IsChecked` и начинать расчёт заново. [Проект пиццы](блок-2-maui/урок-05-конструктор-пиццы/урок.md).

---

## Этап 6. Панель умного дома

### Switch — тумблер

> **Switch** показывает включено/выключено. В уроке 6 он одновременно управляет светом и переключает тему страницы.

| Свойство | Тип, значения | Для чего |
|---|---|---|
| `IsToggled` | `bool`: `True` / `False` | состояние; исходно `False`, если не указать |
| `OnColor` | цвет | дорожка при включении |
| `OffColor` | цвет; в MAUI 10, в MAUI 8 его нет | дорожка при выключении; внешний вид зависит от ОС |
| `ThumbColor` | цвет | круглый бегунок |
| `IsEnabled` | `True` / `False` | можно ли переключать |

XAML: `<Switch x:Name="LightSwitch" IsToggled="True" OnColor="Blue" Toggled="OnLightToggled" />`

`Toggled` слева — имя **события MAUI**. `OnLightToggled` справа — имя метода, которое мы **выбрали сами**. Если Visual Studio создала метод с именем `Toggled`, укажи `Toggled="Toggled"` в XAML и оставь такое же имя в C#. Имена должны совпадать, а тип второго параметра остаётся `ToggledEventArgs`.

C#: `Switch light = new Switch { IsToggled = true, OnColor = Colors.Blue };`. Готовый элемент: `LightSwitch.IsToggled = false;`.

Событие `Toggled` имеет параметры `object? sender, ToggledEventArgs e`. В .NET 8 Visual Studio может показать `object sender` без `?`; для этого примера работают обе записи. `e.Value` — новое `bool`: `true`, когда тумблер **стал включённым**, и `false`, когда он **стал выключенным**.

```csharp
private void OnLightToggled(object? sender, ToggledEventArgs e)
{
    if (sender is not Switch) return;
    LightLabel.Text = e.Value ? "Свет включён" : "Свет выключен";
}
```

**Не путай** `Switch.IsToggled` и `CheckBox.IsChecked`: тип значения одинаковый, но названия свойств и событий разные. Изменение из C# тоже вызывает `Toggled`.

### Slider — плавная шкала

> **Slider** позволяет выбрать дробное число в диапазоне. В уроке 6 диапазон от 0 до 100 означает проценты яркости.

| Свойство | Тип, значения | Для чего |
|---|---|---|
| `Minimum` | `double`; нижняя граница | у нас `0` |
| `Maximum` | `double`; должна быть больше Minimum | у нас `100`; без настройки обычный максимум — `1` |
| `Value` | `double` между границами | выбранное значение |
| `MinimumTrackColor`, `MaximumTrackColor` | цвета | заполненная и пустая части дорожки |
| `ThumbColor` | цвет | бегунок |

XAML: `<Slider x:Name="BrightnessSlider" Minimum="0" Maximum="100" Value="60" ValueChanged="OnBrightnessChanged" />`

C#: `Slider slider = new Slider { Minimum = 0, Maximum = 100, Value = 60 };`. Для элемента из XAML: `double percent = BrightnessSlider.Value;`.

`ValueChanged` передаёт `object? sender, ValueChangedEventArgs e`; `e.NewValue` и `e.OldValue` — `double`:

```csharp
private void OnBrightnessChanged(object? sender, ValueChangedEventArgs e)
{
    if (sender is not Slider) return;
    BrightnessLabel.Text = "Яркость: " + Math.Round(e.NewValue) + " %";
}
```

Slider может остановиться на `59.7`. `Math.Round` делает надпись понятной, **не** меняя реальное `Value`.

### Stepper — шагами «−» и «+»

> **Stepper** меняет число на заданный `Increment`. Например, температуру от 16 до 30 °C с шагом 1.

| Свойство | Тип, значения | Для чего |
|---|---|---|
| `Minimum`, `Maximum` | `double`; Minimum < Maximum | границы, у нас 16 и 30 |
| `Increment` | `double`, шаг | у нас 1 |
| `Value` | `double` в пределах границ | выбранная температура |
| `IsEnabled` | `True` / `False` | доступны ли кнопки |

XAML: `<Stepper x:Name="TempStepper" Minimum="16" Maximum="30" Increment="1" Value="22" ValueChanged="OnTempChanged" />`

C#: `Stepper stepper = new Stepper { Minimum = 16, Maximum = 30, Increment = 1, Value = 22 };`. Готовый элемент: `double temperature = TempStepper.Value;`.

```csharp
private void OnTempChanged(object? sender, ValueChangedEventArgs e)
{
    if (sender is not Stepper) return;
    TempLabel.Text = e.NewValue + " °C";
}
```

Название события и тип `e` такие же, как у Slider, но `sender` здесь **Stepper**. Сам Stepper не показывает число — рядом нужен Label. При достижении 30 дальнейшее «+» не увеличит `Value`.

### ProgressBar — индикатор, не ввод

> **ProgressBar** показывает долю от **0 до 1**. Он не двигается пользователем: код задаёт `Progress`.

| Свойство | Тип, значения | Для чего |
|---|---|---|
| `Progress` | `double` от 0 до 1 | заполнение; меньше 0 и больше 1 ограничиваются границей |
| `ProgressColor` | цвет | цвет полосы |
| `IsVisible` | `True` / `False` | показать/скрыть индикатор |

XAML: `<ProgressBar x:Name="BrightnessBar" Progress="0.6" ProgressColor="Blue" />`

C#: `ProgressBar bar = new ProgressBar { Progress = 0.6, ProgressColor = Colors.Blue };`. Чтобы обновить элемент из XAML: `BrightnessBar.Progress = BrightnessSlider.Value / 100.0;`.

| Slider показывает | ProgressBar получает |
|---:|---:|
| 0 % | `0` |
| 25 % | `0.25` |
| 100 % | `1` |

У ProgressBar в этих уроках **нет события выбора**. При выключении света можно поставить `BrightnessBar.Progress = 0`, но оставить `BrightnessSlider.Value` неизменным, чтобы при включении вернуть прежнюю яркость.

### Светлая и тёмная тема

> **`UserAppTheme`** выбирает тему **приложения**, а **`AppThemeBinding`** подбирает значение свойства в XAML для `Light` или `Dark`. Если изменить только фон, старый тёмный текст может стать невидимым.

```xml
<ContentPage xmlns="http://schemas.microsoft.com/dotnet/2021/maui"
             xmlns:x="http://schemas.microsoft.com/winfx/2009/xaml"
             x:Class="ClubApp.MainPage"
             BackgroundColor="{AppThemeBinding Light=#F4F7FA, Dark=#14212F}">
    <Label Text="Умный дом"
           TextColor="{AppThemeBinding Light=#22364B, Dark=#F1F6FC}" />
</ContentPage>
```

Здесь цвет страницы и цвет надписи меняются **вместе**. Для учебного проекта с другой папкой замени `ClubApp.MainPage` на его фактические namespace и имя класса.

```csharp
private void OnLightToggled(object? sender, ToggledEventArgs e)
{
    if (!ready) return; // страница ещё создаётся — ничего не обновляем
    if (Application.Current != null)
    {
        if (e.Value)
            Application.Current.UserAppTheme = AppTheme.Light;
        else
            Application.Current.UserAppTheme = AppTheme.Dark;
    }
    UpdateHome();
}
```

`e` — второй параметр обработчика. В `e.Value` уже лежит **новое** положение Switch. Обычный `if/else` читается так: `true` → светлая тема, `false` → тёмная. Короткая запись `e.Value ? AppTheme.Light : AppTheme.Dark` делает тот же выбор, но пока можно не использовать её. `ready` — поле класса: `private bool ready;`. После `InitializeComponent()` ставим исходную тему `AppTheme.Light`, затем `ready = true` и `UpdateHome()`. Полный согласованный код — в [уроке 6](блок-2-maui/урок-06-умный-дом/урок.md). Системная тема компьютера не меняется.

---

## Частые задачи: готовые приёмы

### Один обработчик у нескольких кнопок

```xml
<Button Text="1" Clicked="OnDigitClicked" />
<Button Text="2" Clicked="OnDigitClicked" />
```

```csharp
private void OnDigitClicked(object? sender, EventArgs e)
{
    if (sender is not Button button) return;
    ScreenLabel.Text += button.Text;
}
```

Мы не предполагаем, что `sender` всегда Button: проверяем тип. В калькуляторе ещё нужны поля состояния для первого числа и операции; этот фрагмент показывает только **ввод цифры**.

### Пересчитать цену после любого изменения

```csharp
private void OnChoiceChanged(object? sender, CheckedChangedEventArgs e)
{
    UpdatePrice(); // читаем все текущие флажки заново
}

private void UpdatePrice()
{
    int total = 300;
    if (CheeseCheck.IsChecked) total += 50;
    if (MushroomCheck.IsChecked) total += 40;
    PriceLabel.Text = "Цена: " + total + " ₽";
}
```

В XAML у **обоих** CheckBox указано `CheckedChanged="OnChoiceChanged"`. Метод начинает расчёт с 300 каждый раз; иначе стоимость добавки могла бы прибавляться повторно при каждом событии.

### Проверить число из Entry

```csharp
if (!int.TryParse(CountEntry.Text, out int count) || count < 1 || count > 5)
{
    StatusLabel.Text = "Введи число билетов от 1 до 5";
    return;
}
```

`Keyboard="Numeric"` помогает вводить цифры, но проверка всё равно нужна. До чтения массива по индексу Picker отдельно проверь `SelectedIndex >= 0`.

---

## Полный небольшой пример: анкета кружка

Это **отдельный** MAUI-проект `ClubApp`. Он соединяет `Entry`, `Picker`, `CheckBox`, кнопку и `Label`. Ученик вводит имя, выбирает кружок, решает, нужен ли сертификат, и нажимает кнопку. Пример не требует навигации и не использует темы будущих уроков.

**Проверь перед вставкой:** проект называется `ClubApp`. При другом имени согласованно поменяй `x:Class` и `namespace`. Замени содержимое `MainPage.xaml` и `MainPage.xaml.cs` кодом ниже; остальные файлы шаблона не трогай.

### MainPage.xaml

```xml
<?xml version="1.0" encoding="utf-8" ?>
<ContentPage xmlns="http://schemas.microsoft.com/dotnet/2021/maui"
             xmlns:x="http://schemas.microsoft.com/winfx/2009/xaml"
             x:Class="ClubApp.MainPage"
             BackgroundColor="#F4F7FA">
    <ScrollView>
        <VerticalStackLayout Padding="24" Spacing="14">
            <Label Text="Запись в кружок" FontSize="26"
                   FontAttributes="Bold" TextColor="#22364B" />
            <Entry x:Name="NameEntry" Placeholder="Твоё имя"
                   MaxLength="30" TextChanged="OnNameChanged" />
            <Label x:Name="NameHintLabel" Text="Имя ещё не введено" />
            <Picker x:Name="ClubPicker" Title="Выбери кружок"
                    SelectedIndexChanged="OnClubChanged" />
            <HorizontalStackLayout Spacing="8">
                <CheckBox x:Name="CertificateCheck"
                          CheckedChanged="OnCertificateChanged" />
                <Label Text="Нужен сертификат" VerticalOptions="Center" />
            </HorizontalStackLayout>
            <Button Text="Записаться" Clicked="OnSignUpClicked" />
            <Label x:Name="ResultLabel" Text="Выбери кружок" />
        </VerticalStackLayout>
    </ScrollView>
</ContentPage>
```

### MainPage.xaml.cs

```csharp
using System;
using Microsoft.Maui.Controls;

namespace ClubApp;

public partial class MainPage : ContentPage
{
    private bool ready;
    private string[] clubNames = { "Робототехника", "Рисование", "Шахматы" };

    public MainPage()
    {
        InitializeComponent();
        foreach (string name in clubNames)
            ClubPicker.Items.Add(name);
        ready = true;
        UpdatePreview();
    }

    private void OnNameChanged(object? sender, TextChangedEventArgs e)
    {
        if (!ready) return;
        string name = (e.NewTextValue ?? "").Trim();
        if (name == "")
            NameHintLabel.Text = "Имя ещё не введено";
        else
            NameHintLabel.Text = "Привет, " + name;
        UpdatePreview();
    }

    private void OnClubChanged(object? sender, EventArgs e)
    {
        if (!ready) return;
        UpdatePreview();
    }

    private void OnCertificateChanged(object? sender, CheckedChangedEventArgs e)
    {
        if (!ready) return;
        UpdatePreview();
    }

    private void UpdatePreview()
    {
        int index = ClubPicker.SelectedIndex;
        if (index < 0)
        {
            ResultLabel.Text = "Выбери кружок";
            return;
        }

        string certificate = CertificateCheck.IsChecked
            ? "с сертификатом" : "без сертификата";
        ResultLabel.Text = "Выбран кружок: " + clubNames[index]
                         + ", " + certificate;
    }

    private void OnSignUpClicked(object? sender, EventArgs e)
    {
        string name = (NameEntry.Text ?? "").Trim();
        if (name == "")
        {
            ResultLabel.Text = "Сначала введи имя";
            return;
        }
        int index = ClubPicker.SelectedIndex;
        if (index < 0)
        {
            ResultLabel.Text = "Сначала выбери кружок";
            return;
        }
        ResultLabel.Text = name + " записан(а): " + clubNames[index]
                         + (CertificateCheck.IsChecked ? ", с сертификатом" : "");
    }
}
```

**Проверь по шагам:**

1. Запуск → подсказка «Выбери кружок».
2. Введи «Маша» → появится приветствие. `TextChanged` видит новый текст в `e.NewTextValue`.
3. Выбери «Шахматы» → `SelectedIndex` станет `2`, предпросмотр покажет третий пункт массива.
4. Поставь флажок → предпросмотр изменится. `CheckedChanged` приходит с новым `e.Value`, общий метод перечитывает все значения.
5. Нажми «Записаться» → итоговая надпись покажет имя и кружок. Если имя пустое, приложение покажет просьбу заполнить поле, а не упадёт.

**Почему `ready`?** Начальные значения элементов и заполнение списка могут вызвать события до конца создания страницы. Пока `ready == false`, обработчики не трогают другие элементы. После создания страницы один вызов `UpdatePreview()` приводит экран к правильному исходному состоянию.

---

## Где искать полный проект каждого урока

| Урок | Проект и готовые исходники |
|---|---|
| 1 | [«Моё настроение»](блок-2-maui/урок-01-введение-maui-счётчик/урок.md) |
| 2 | [«Конструктор космического корабля»](блок-2-maui/урок-02-макеты-stack/урок.md) |
| 3 | [«Калькулятор»](блок-2-maui/урок-03-grid-калькулятор/урок.md) |
| 4 | [«Генератор билетов в кино»](блок-2-maui/урок-04-билеты-в-кино/урок.md) |
| 5 | [«Конструктор пиццы»](блок-2-maui/урок-05-конструктор-пиццы/урок.md) |
| 6 | [«Умный дом»](блок-2-maui/урок-06-умный-дом/урок.md) |

**Официальные страницы для проверки свойств и событий:** [контролы MAUI](https://learn.microsoft.com/en-us/dotnet/maui/user-interface/controls/?view=net-maui-10.0), [Grid](https://learn.microsoft.com/en-us/dotnet/maui/user-interface/layouts/grid?view=net-maui-10.0), [Picker](https://learn.microsoft.com/en-us/dotnet/maui/user-interface/controls/picker?view=net-maui-10.0), [темы](https://learn.microsoft.com/en-us/dotnet/maui/user-interface/system-theme-changes?view=net-maui-10.0). Подробности установки и ошибок запуска — в [справочнике среды](справочники/среда-VisualStudio-и-VSCode.md).


---

## Этап 7. Дата, время и поездка

В [уроке 7](блок-2-maui/урок-07-планировщик-поездки/урок.md) мы рассчитываем прибытие по дате и времени вылета. В готовом [проекте](блок-2-maui/урок-07-планировщик-поездки/материалы/README-проект.md) используются два новых элемента.

> **Момент** (`DateTime`) — конкретная точка в календаре. **Промежуток** (`TimeSpan`) — длина времени. Вылет и прибытие — моменты, длительность полёта — промежуток.

| Выражение | Результат | Зачем |
|---|---|---|
| `DateTime.Now` | текущий момент | посчитать ожидание |
| `TimeSpan.FromMinutes(135)` | промежуток 2 ч 15 мин | длительность рейса |
| `departure + flight` | момент прибытия | даже если наступит следующий день |
| `departure - DateTime.Now` | промежуток до вылета | показать обратный отсчёт |

### DatePicker

**DatePicker** открывает выбор календарной даты. В XAML:

```xml
<DatePicker x:Name="TripDate" Format="dd.MM.yyyy"
            DateSelected="OnTripDateSelected" />
```

| Свойство | Тип/значение | Для чего |
|---|---|---|
| `Date` | `DateTime?` в MAUI 10, `DateTime` в 8/9 | выбранная дата |
| `MinimumDate` | дата | нижняя граница календаря |
| `MaximumDate` | дата | верхняя граница календаря |
| `Format` | строка, например `dd.MM.yyyy` | видимая запись даты |
| `TextColor` | цвет, например `Colors.Navy` | цвет текста |
| `IsEnabled` | `true`/`false` | можно ли открыть календарь |

В C# можно прочитать дату после нажатия кнопки:

```csharp
DateTime? date = TripDate.Date;
if (date == null) { ResultLabel.Text = "Выбери дату"; return; }
ResultLabel.Text = date.Value.ToString("dd.MM.yyyy");
```

Событие **`DateSelected`** срабатывает после выбора даты. Аргументы обработчика: `object? sender` — элемент DatePicker, `DateChangedEventArgs e` — данные события. `e.OldDate` и `e.NewDate` — старая и новая даты, в MAUI 10 допускают `null`.

```csharp
private void OnTripDateSelected(object? sender, DateChangedEventArgs e)
{
    DateTime? date = e.NewDate;
    ResultLabel.Text = date == null ? "Выбери дату"
        : $"Новая дата: {date.Value:dd.MM.yyyy}";
}
```

### TimePicker

**TimePicker** открывает выбор времени суток. Его значение — `TimeSpan` от начала суток, **без календарной даты**.

```xml
<TimePicker x:Name="TripTime" Format="HH:mm" />
<Button Text="Показать время" Clicked="OnShowTimeClicked" />
```

| Свойство | Тип/значение | Для чего |
|---|---|---|
| `Time` | `TimeSpan?` в MAUI 10, `TimeSpan` в 8/9 | выбранное время суток |
| `Format` | строка, например `HH:mm` | показ часов и минут |
| `TextColor` | цвет | цвет времени |
| `IsEnabled` | `true`/`false` | разрешить выбор |
| `HorizontalOptions` | `Start`, `Center`, `End`, `Fill` | положение в контейнере |

Кнопка вызывает метод с `object? sender` и `EventArgs e`. Значения для чтения времени находятся в свойстве TimePicker, а не в `e`:

```csharp
private void OnShowTimeClicked(object? sender, EventArgs e)
{
    TimeSpan? time = TripTime.Time;
    ResultLabel.Text = time == null ? "Выбери время"
        : time.Value.ToString(@"hh\:mm");
}
```

У TimePicker существует событие `TimeSelected` с `TimeChangedEventArgs e` (`e.OldTime`, `e.NewTime`), но оно появилось только в **MAUI 9**. Для проекта на MAUI 8 используй кнопку: она работает на всех рассматриваемых версиях.

### Объединяем выбор и рассчитываем поездку

```csharp
DateTime? date = TripDate.Date;
TimeSpan? time = TripTime.Time;
if (date == null || time == null) return;
DateTime departure = date.Value.Date + time.Value;
TimeSpan flight = TimeSpan.FromMinutes(135);
DateTime arrival = departure + flight;
ResultLabel.Text = arrival.ToString("dd.MM.yyyy HH:mm");
```

**Частая ошибка:** показать лишь `arrival.Hour`. Так пропадёт дата, и ночное прибытие будет выглядеть как прибытие в тот же день. Показывай дату вместе со временем. Для полного вывода, проверок минут и городов смотри [урок 7](блок-2-maui/урок-07-планировщик-поездки/урок.md).


---

## Этап 8. Класс, коллекция и CollectionView

В [уроке 8](блок-2-maui/урок-08-каталог-фильмов/урок.md) каждый фильм — объект класса `Movie`, а экран строится по коллекции. Перед началом вспомни: **класс** описывает вид объекта, **объект** хранит конкретные значения. Например, у класса `Subject` есть `Name` и `Room`, а «Математика / 305» — конкретный объект. У нашего `Movie` свойства `Title`, `Genre` и `Poster` — имя изображения.

```csharp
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
```

`new Movie("Тайна маяка", "Приключения", "poster_lighthouse.png")` вызывает конструктор: аргументы попадают в параметры `title`, `genre` и `poster`, затем в одноимённые свойства нового объекта. Два вызова `new` дадут **два независимых объекта**.

### ObservableCollection<T>

`ObservableCollection<Movie>` хранит объекты `Movie` и уведомляет подключённый экран о добавлении и удалении. Нужен `using System.Collections.ObjectModel;`.

```csharp
private readonly ObservableCollection<Movie> movies = new();
movies.Add(new Movie("Тайна маяка", "Приключения", "poster_lighthouse.png"));
```

Поле `movies` объявляется внутри класса `MainPage`, **вне обработчиков**. `readonly` запрещает заменить коллекцию, но не мешает `Add` и `Remove`. `ObservableCollection` не сообщает автоматически об изменении `film.Title` у существующего объекта; для этого нужна отдельная тема `INotifyPropertyChanged`.

### CollectionView и его свойства

> **CollectionView** показывает объекты из коллекции. `ItemsSource` задаёт источник, `ItemTemplate` — внешний вид одного объекта.

| Свойство | Значения | Для чего |
|---|---|---|
| `ItemsSource` | коллекция объектов | откуда брать карточки |
| `ItemTemplate` | `DataTemplate` | как выглядит одна карточка |
| `EmptyView` | текст или элемент | что видно при пустом списке |
| `SelectionMode` | `None`, `Single`, `Multiple` | сколько объектов можно выбрать |
| `SelectedItem` | объект или `null` | выбранный объект при одиночном выборе |
| `ItemsLayout` | `GridItemsLayout` или `LinearItemsLayout` | способ раскладки карточек |

В XAML:

```xml
<CollectionView x:Name="MoviesView" SelectionMode="Single"
                SelectionChanged="OnSelectionChanged"
                SizeChanged="OnMoviesViewSizeChanged">
    <CollectionView.ItemsLayout>
        <GridItemsLayout Orientation="Vertical" Span="1"
                         HorizontalItemSpacing="12" VerticalItemSpacing="12" />
    </CollectionView.ItemsLayout>
    <CollectionView.EmptyView><Label Text="Каталог пуст" /></CollectionView.EmptyView>
    <CollectionView.ItemTemplate>
        <DataTemplate x:DataType="local:Movie">
            <VerticalStackLayout>
                <Image Source="{Binding Poster}" HeightRequest="150" Aspect="AspectFill" />
                <Label Text="{Binding Title}" />
                <Label Text="{Binding Genre}" />
            </VerticalStackLayout>
        </DataTemplate>
    </CollectionView.ItemTemplate>
</CollectionView>
```

В теге `ContentPage` нужно `xmlns:local="clr-namespace:MovieCatalogApp"`. В C# в конструкторе страницы **после** `InitializeComponent()`:

```csharp
MoviesView.ItemsSource = movies;
```

`DataTemplate` — шаблон одной карточки. `{Binding Title}` читает `Title` **текущего** фильма; поэтому один шаблон покажет разные названия у разных объектов. Если имя свойства написано ошибочно, карточка будет пустой.

### Выбор и удаление

Событие `SelectionChanged` получает `object? sender` (CollectionView) и `SelectionChangedEventArgs e`. `e.CurrentSelection` — текущие выбранные объекты, `e.PreviousSelection` — прошлый выбор. Коллекции выбора бывают пустыми.

```csharp
private void OnSelectionChanged(object? sender, SelectionChangedEventArgs e)
{
    if (e.CurrentSelection.FirstOrDefault() is Movie film)
        StatusLabel.Text = film.Title;
}
```

Для `FirstOrDefault()` нужен `using System.Linq;`. `is Movie film` защищает от пустого или другого объекта. Если кнопка должна удалить выбор:

```csharp
if (MoviesView.SelectedItem is Movie selected)
    movies.Remove(selected);
```

**Частая ошибка:** считать `SelectedItem` номером строки. При `Single` это сам объект `Movie` или `null`. Перед удалением лучше показать пользователю сообщение, если выбор отсутствует. Полный пример с проверками и исходниками — в [уроке](блок-2-maui/урок-08-каталог-фильмов/урок.md).


### Изображения, сетка и перенос

![Схема переноса карточек](блок-2-maui/урок-08-каталог-фильмов/изображения/колонки-и-перенос.svg)

В фильме `Poster` — текст с именем картинки. Исходные учебные SVG лежат в `Resources/Images` MAUI-проекта. После копирования файлов пересобери приложение; обработанный MAUI ресурс в коде и привязке называется с `.png`, например `poster_lighthouse.png`. `Image Source="{Binding Poster}"` берёт имя изображения из текущего объекта.

| Свойство Image | Тип и пример | Что делает |
|---|---|---|
| `Source` | имя ресурса, `{Binding Poster}` | выбирает рисунок карточки |
| `HeightRequest` | число больше 0, `150` | задаёт высоту области |
| `Aspect` | `AspectFit`, `AspectFill`, `Fill`, `Center` | задаёт способ вписывания; `AspectFill` может обрезать края |

`CollectionView.ItemsLayout` в нашем проекте содержит `GridItemsLayout`:

| Свойство GridItemsLayout | Допустимые значения | Смысл |
|---|---|---|
| `Orientation` | `Vertical`, `Horizontal` | направление прокрутки; при Vertical — колонки |
| `Span` | целое число от 1 | число колонок при Vertical |
| `HorizontalItemSpacing` | неотрицательное число | промежуток между колонками |
| `VerticalItemSpacing` | неотрицательное число | промежуток между строками |

`Span="2"` ставит две карточки рядом, третью — на следующую строку. Но **само число колонок не адаптируется**. При `SizeChanged` мы читаем `view.Width`: меньше 560 → 1 колонка, 560–899 → 2, от 900 → 3. Эти пороги выбирает автор проекта.

**XAML-подключение события:**

```xml
<CollectionView x:Name="MoviesView"
                SizeChanged="OnMoviesViewSizeChanged" />
```

**C#-обработчик:**

```csharp
private void OnMoviesViewSizeChanged(object? sender, EventArgs e)
{
    if (sender is not CollectionView view ||
        view.ItemsLayout is not GridItemsLayout grid) return;
    if (view.Width <= 0) return;
    int columns;
    if (view.Width >= 900) columns = 3;
    else if (view.Width >= 560) columns = 2;
    else columns = 1;
    if (grid.Span != columns) grid.Span = columns;
}
```

`sender` проверяется до чтения `Width`. `e` имеет тип `EventArgs` и ширину не содержит. Схема соответствует [итоговому коду урока 8](блок-2-maui/урок-08-каталог-фильмов/урок.md).

### Дополнительный пример события TimePicker в MAUI 9 и 10

В основном проекте урока 7 время читается по `Button.Clicked`, чтобы код работал и с MAUI 8. Если у тебя MAUI 9 или 10, можно подключить `TimeSelected`. На MAUI 8 этот пример **не соберётся**.

```xml
<TimePicker TimeSelected="OnTimeSelected" />
```

```csharp
private void OnTimeSelected(object? sender, TimeChangedEventArgs e)
{
    TimeSpan? time = e.NewTime;
    ResultLabel.Text = time == null ? "Время не выбрано"
        : time.Value.ToString(@"hh\:mm");
}
```

`sender` здесь TimePicker. `e.OldTime` — прежнее время, `e.NewTime` — новое. В MAUI 10 значение может отсутствовать, поэтому переменная `TimeSpan?` и проверка `null` подходят для примера. На MAUI 8 используй кнопку из раздела урока 7.
