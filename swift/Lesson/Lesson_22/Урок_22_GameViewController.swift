import UIKit
import RealityKit

// Привычные каналы RGB от 0 до 255 вместо дробей от 0 до 1.
// В проект добавляем один раз: UIColor на iOS подходит и для материалов RealityKit.
extension UIColor {
    static func rgb(_ r: CGFloat, _ g: CGFloat, _ b: CGFloat) -> UIColor {
        UIColor(red: r / 255, green: g / 255, blue: b / 255, alpha: 1)
    }
}

// На каком этапе находится загадка острова.
private enum IslandState {
    case solving      // включаем маяки в правильном порядке
    case unlocked     // код найден, можно открыть сундук
    case won          // сокровище найдено
}

// Один экран: 3D-мир RealityKit и знакомые надписи/кнопка UIKit поверх него.
final class GameViewController: UIViewController {
    // Шаг 1: экран. UIKit заполнит свойство через loadView().
    private var gameView: ARView!  // 3D-экран; создадим в loadView до viewDidLoad

    // Шаг 2: начало виртуального мира.
    private let world = AnchorEntity(world: SIMD3<Float>(0, 0, 0)) // точка отсчёта

    // Шаг 4: группа маяков и ссылки на их нажимаемые шары.
    private let beaconGroup = Entity() // общий невидимый родитель маяков
    private var beaconLights: [ModelEntity] = [] // огни в порядке слева направо

    // Шаг 5: детали сундука должны сохраниться до обработки касания.
    private let chestGroup = Entity()  // родитель корпуса, крышки и сокровища
    private var chestBody: ModelEntity! // получит объект в setupChest
    private var chestLid: ModelEntity!  // подвижная часть сундука

    // Шаг 6: подсказка остаётся той же UILabel, меняется только её текст.
    private let statusLabel = UILabel() // меняющаяся подсказка поверх 3D

    // Шаги 7–8: текущий этап и порядок нажатий.
    private var state: IslandState = .solving // текущий этап игры
    private var step = 0 // число верных цветов подряд
    private let secretOrder = [2, 0, 1]  // справа (красный) → слева (синий) → центр (зелёный)

    // Шаг 9: появляются только после открытия сундука.
    private var treasure: ModelEntity? // nil, пока сундук не открыт
    private var lidAnimation: AnimationPlaybackController? // остановим при повторе

    // Создаёт 3D-экран. .nonAR показывает виртуальный мир без камеры телефона.
    override func loadView() {
        // .nonAR — полностью виртуальная сцена: камера iPhone не включается.
        gameView = ARView(frame: .zero, cameraMode: .nonAR,
                          automaticallyConfigureSession: true)
        // Ребёнок выбирает три привычных числа 0…255: голубое небо.
        gameView.environment.background = .color(UIColor.rgb(135, 209, 245))
        view = gameView // UIKit покажет ARView как основной экран контроллера
    }

    // По порядку добавляет корень мира, камеру, объекты, интерфейс и обработчик касания.
    override func viewDidLoad() {
        super.viewDidLoad()
        gameView.scene.anchors.append(world) // созданный world вошёл в сцену
        setupCamera()
        setupIsland()
        setupBeacons()
        setupChest()
        setupHUD()
        setupRestartButton()
        let tap = UITapGestureRecognizer(target: self, action: #selector(handleTap(_:)))
        gameView.addGestureRecognizer(tap)
    }

    // Ставит виртуальную камеру выше острова и направляет её на центр острова.
    private func setupCamera() {
        let camera = PerspectiveCamera()
        // from — положение камеры; at — точка, куда она смотрит; Y направлена вверх.
        camera.look(at: SIMD3<Float>(0, 0.2, 0),
                    from: SIMD3<Float>(0, 4.2, 7.5), relativeTo: nil)
        world.addChild(camera) // камера становится ребёнком корня мира
    }

    // Создаёт яркий прямоугольный остров; его верхняя поверхность — Y=0.
    private func setupIsland() {
        // Толщина 0.3 м, центр на -0.15 м: верх острова оказывается на Y=0.
        let island = makeBox(size: SIMD3<Float>(4, 0.3, 3.8), color: .rgb(76, 175, 95),
                             position: SIMD3<Float>(0, -0.15, 0))
        world.addChild(island) // без родителя остров не появится в сцене
    }

    // Возвращает видимый блок из геометрии и материала; сама функция не добавляет его в мир.
    private func makeBox(size: SIMD3<Float>, color: UIColor,
                         position: SIMD3<Float>) -> ModelEntity {
        let mesh = MeshResource.generateBox(size: size) // геометрия X×Y×Z
        let material = UnlitMaterial(color: color) // цвет без расчёта освещения
        let box = ModelEntity(mesh: mesh, materials: [material]) // видимая сущность
        box.position = position // координаты относительно будущего родителя
        return box // вызывающая функция сама добавит блок в сцену
    }

    // Возвращает видимый шар из геометрии и материала; нужен для огней и сокровища.
    private func makeSphere(radius: Float, color: UIColor,
                            position: SIMD3<Float>) -> ModelEntity {
        let mesh = MeshResource.generateSphere(radius: radius) // диаметр = 2×radius
        let material = UnlitMaterial(color: color)
        let sphere = ModelEntity(mesh: mesh, materials: [material])
        sphere.position = position
        return sphere
    }

    // Создаёт один маяк: пустой родитель Entity содержит стойку и нажимаемый огонь.
    private func makeBeacon(x: Float, color: UIColor) {
        let beacon = Entity() // пустой родитель: стойка и огонь поедут вместе
        beacon.position = SIMD3<Float>(x, 0, 0.9) // Z=+0.9 ближе к камере
        let post = makeBox(size: SIMD3<Float>(0.3, 0.55, 0.3), color: .rgb(65, 71, 82),
                           position: SIMD3<Float>(0, 0.275, 0))
        beacon.addChild(post)
        let light = makeSphere(radius: 0.23, color: color,
                               position: SIMD3<Float>(0, 0.72, 0))
        light.generateCollisionShapes(recursive: false) // область для поиска тапа
        beacon.addChild(light)
        beaconLights.append(light) // сохраняем именно этот экземпляр и его индекс
        beaconGroup.addChild(beacon)
    }

    // Расставляет три маяка в порядке синий, зелёный, красный слева направо.
    private func setupBeacons() {
        world.addChild(beaconGroup)
        makeBeacon(x: -1.25, color: .rgb(54, 130, 245)) // синий, индекс 0
        makeBeacon(x: 0, color: .rgb(44, 196, 105))    // зелёный, индекс 1
        makeBeacon(x: 1.25, color: .rgb(242, 73, 83))  // красный, индекс 2
    }

    // Создаёт сундук из двух деталей: корпуса и отдельной подвижной крышки.
    private func setupChest() {
        chestGroup.position = SIMD3<Float>(0, 0, -0.85) // Z<0 дальше камеры
        world.addChild(chestGroup)
        chestBody = makeBox(size: SIMD3<Float>(0.9, 0.45, 0.6), color: .rgb(139, 83, 52),
                            position: SIMD3<Float>(0, 0.225, 0))
        chestBody.generateCollisionShapes(recursive: false) // можно нажать корпус
        chestGroup.addChild(chestBody)
        chestLid = makeBox(size: SIMD3<Float>(1, 0.15, 0.7), color: .rgb(244, 190, 69),
                           position: SIMD3<Float>(0, 0.525, 0))
        chestLid.generateCollisionShapes(recursive: false) // можно нажать крышку
        chestGroup.addChild(chestLid)
    }

    // Добавляет заголовок и подсказку поверх 3D-сцены.
    private func setupHUD() {
        let title = UILabel()
        title.text = "Тайна трёх маяков"
        title.font = .boldSystemFont(ofSize: 26)
        title.textAlignment = .center
        title.textColor = .rgb(20, 24, 30)
        title.translatesAutoresizingMaskIntoConstraints = false // положение зададим ниже
        view.addSubview(title)
        statusLabel.text = "Код: красный → синий → зелёный (0/3)"
        statusLabel.font = .systemFont(ofSize: 16)
        statusLabel.textAlignment = .center
        statusLabel.textColor = .rgb(20, 24, 30)
        statusLabel.adjustsFontSizeToFitWidth = true // длинная подсказка на iPhone
        statusLabel.translatesAutoresizingMaskIntoConstraints = false
        view.addSubview(statusLabel)
        NSLayoutConstraint.activate([ // привязываем текст к безопасной области
            title.topAnchor.constraint(equalTo: view.safeAreaLayoutGuide.topAnchor, constant: 12),
            title.leadingAnchor.constraint(equalTo: view.leadingAnchor, constant: 12),
            title.trailingAnchor.constraint(equalTo: view.trailingAnchor, constant: -12),
            statusLabel.topAnchor.constraint(equalTo: title.bottomAnchor, constant: 8),
            statusLabel.leadingAnchor.constraint(equalTo: view.leadingAnchor, constant: 12),
            statusLabel.trailingAnchor.constraint(equalTo: view.trailingAnchor, constant: -12)
        ])
    }

    // Делает кнопку «Начать заново» внизу экрана и связывает её с restartGame().
    private func setupRestartButton() {
        let restart = UIButton(type: .system)
        restart.setTitle("Начать заново", for: .normal)
        restart.titleLabel?.font = .boldSystemFont(ofSize: 19)
        restart.backgroundColor = UIColor.rgb(255, 255, 255).withAlphaComponent(0.9)
        restart.layer.cornerRadius = 14
        restart.translatesAutoresizingMaskIntoConstraints = false
        restart.addTarget(self, action: #selector(restartGame), for: .touchUpInside) // палец отпущен
        view.addSubview(restart)
        NSLayoutConstraint.activate([
            restart.bottomAnchor.constraint(equalTo: view.safeAreaLayoutGuide.bottomAnchor, constant: -16),
            restart.centerXAnchor.constraint(equalTo: view.centerXAnchor),
            restart.widthAnchor.constraint(equalToConstant: 170),
            restart.heightAnchor.constraint(equalToConstant: 48)
        ])
    }

    // Находит 3D-объект под пальцем и направляет действие к маяку или сундуку.
    @objc private func handleTap(_ tap: UITapGestureRecognizer) {
        guard state != .won else { return }
        let point = tap.location(in: gameView) // CGPoint в пунктах экрана, не 3D
        guard let hit = gameView.entity(at: point) else { return } // нужен коллайдер
        if state == .unlocked && (hit === chestBody || hit === chestLid) {
            openChest()
            return
        }
        guard state == .solving else { return }
        guard let index = beaconLights.firstIndex(where: { $0 === hit }) else { return }
        // === сравнивает сами объекты, поэтому узнаём конкретный цветной шар.
        pressBeacon(at: index)
    }

    // Проверяет очередной цвет: правильный увеличивает шаг, ошибка сбрасывает загадку.
    private func pressBeacon(at index: Int) {
        if index != secretOrder[step] { // индекс нажатого шара против следующего ответа
            resetBeacons()
            statusLabel.text = "Не тот маяк! Попробуй снова: красный → синий → зелёный"
            return
        }
        beaconLights[index].scale = SIMD3<Float>(repeating: 1.25) // +25% по 3 осям
        step += 1 // только теперь проверяем, найден ли весь код
        if step == secretOrder.count {
            state = .unlocked
            statusLabel.text = "Код найден! Нажми на сундук."
        } else {
            statusLabel.text = "Верно! \(step)/3 · красный → синий → зелёный"
        }
    }

    // Убирает подсветку со всех маяков и начинает порядок с первого цвета.
    private func resetBeacons() {
        step = 0
        for light in beaconLights {
            light.scale = SIMD3<Float>(repeating: 1) // единица = исходный размер
        }
    }

    // Открывает крышку и кладёт золотой шар-сокровище внутрь сундука.
    private func openChest() {
        state = .won // не разрешаем нажать сундук второй раз
        var target = chestLid.transform // копия положения, поворота и масштаба
        target.translation.y = 0.95
        lidAnimation = chestLid.move(to: target, relativeTo: chestGroup, duration: 0.6)
        // 0.6 секунды: движение видно, но не задерживает победу.
        let gold = makeSphere(radius: 0.22, color: .rgb(255, 207, 67),
                              position: SIMD3<Float>(0, 0.57, 0))
        chestGroup.addChild(gold)
        treasure = gold // сохраним ссылку, чтобы удалить шар при повторе
        statusLabel.text = "Победа! Ты нашёл сокровище!"
    }

    // Возвращает маяки, крышку и надпись к началу; кнопка работает после победы.
    @objc private func restartGame() {
        resetBeacons()
        state = .solving
        lidAnimation?.stop()  // иначе незавершённое открытие снова поднимет крышку
        lidAnimation = nil
        chestLid.position = SIMD3<Float>(0, 0.525, 0)
        treasure?.removeFromParent()
        treasure = nil
        statusLabel.text = "Код: красный → синий → зелёный (0/3)"
    }

    // Фиксирует портретную ориентацию, чтобы элементы не уезжали на узком экране.
    override var supportedInterfaceOrientations: UIInterfaceOrientationMask { .portrait }
}
