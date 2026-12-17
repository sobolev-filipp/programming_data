import SwiftUI

// Мост: SwiftUI-шаблон Xcode показывает наш UIKit-контроллер с 3D-игрой.
private struct GameScreen: UIViewControllerRepresentable {
    // Вызывается один раз, когда SwiftUI впервые строит экран.
    func makeUIViewController(context: Context) -> GameViewController {
        GameViewController()
    }

    // Понадобится для передачи новых данных в контроллер; сейчас данных нет.
    func updateUIViewController(_ controller: GameViewController, context: Context) {}
}

struct ContentView: View {
    var body: some View {
        GameScreen().ignoresSafeArea() // 3D-вид занимает весь экран
    }
}
