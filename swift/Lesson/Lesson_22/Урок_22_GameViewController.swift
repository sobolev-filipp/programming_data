import UIKit
import RealityKit

// На каком этапе находится загадка острова.
private enum IslandState {
    case solving      // включаем маяки в правильном порядке
    case unlocked     // код найден, можно открыть сундук
    case won          // сокровище найдено
}

// Один экран: 3D-мир RealityKit и знакомые надписи/кнопка UIKit поверх него.
final class GameViewController: UIViewController {
    private var gameView: ARView!
    private let world = AnchorEntity(world: SIMD3<Float>(0, 0, 0))
    private let beaconGroup = Entity()
    private let chestGroup = Entity()
    private var beaconLights: [ModelEntity] = []
    private var chestBody: ModelEntity!
    private var chestLid: ModelEntity!
    private var treasure: ModelEntity?
    private var lidAnimation: AnimationPlaybackController?
    private let statusLabel = UILabel()
    private var state: IslandState = .solving
    private var step = 0
    private let secretOrder = [2, 0, 1]  // справа (красный) → слева (синий) → центр (зелёный)

    // Создаёт 3D-экран. .nonAR показывает виртуальный мир без камеры телефона.
    override func loadView() {
        gameView = ARView(frame: .zero, cameraMode: .nonAR,
                          automaticallyConfigureSession: true)
        gameView.environment.background = .color(UIColor(red: 0.53, green: 0.82,
                                                          blue: 0.96, alpha: 1))
        view = gameView
    }

    // По порядку добавляет корень мира, камеру, объекты, интерфейс и обработчик касания.
    override func viewDidLoad() {
        super.viewDidLoad()
        gameView.scene.anchors.append(world)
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
        camera.look(at: SIMD3<Float>(0, 0.2, 0),
                    from: SIMD3<Float>(0, 4.2, 7.5), relativeTo: nil)
        world.addChild(camera)
    }

    // Создаёт яркий прямоугольный остров; его верхняя поверхность — Y=0.
    private func setupIsland() {
        let island = makeBox(size: SIMD3<Float>(4, 0.3, 3.8), color: .systemGreen,
                             position: SIMD3<Float>(0, -0.15, 0))
        world.addChild(island)
    }

    // Возвращает видимый блок из геометрии и материала; сама функция не добавляет его в мир.
    private func makeBox(size: SIMD3<Float>, color: UIColor,
                         position: SIMD3<Float>) -> ModelEntity {
        let mesh = MeshResource.generateBox(size: size)
        let material = UnlitMaterial(color: color)
        let box = ModelEntity(mesh: mesh, materials: [material])
        box.position = position
        return box
    }

    // Возвращает видимый шар из геометрии и материала; нужен для огней и сокровища.
    private func makeSphere(radius: Float, color: UIColor,
                            position: SIMD3<Float>) -> ModelEntity {
        let mesh = MeshResource.generateSphere(radius: radius)
        let material = UnlitMaterial(color: color)
        let sphere = ModelEntity(mesh: mesh, materials: [material])
        sphere.position = position
        return sphere
    }

    // Создаёт один маяк: пустой родитель Entity содержит стойку и нажимаемый огонь.
    private func makeBeacon(x: Float, color: UIColor) {
        let beacon = Entity()
        beacon.position = SIMD3<Float>(x, 0, 0.9)
        let post = makeBox(size: SIMD3<Float>(0.3, 0.55, 0.3), color: .darkGray,
                           position: SIMD3<Float>(0, 0.275, 0))
        beacon.addChild(post)
        let light = makeSphere(radius: 0.23, color: color,
                               position: SIMD3<Float>(0, 0.72, 0))
        light.generateCollisionShapes(recursive: false)
        beacon.addChild(light)
        beaconLights.append(light)
        beaconGroup.addChild(beacon)
    }

    // Расставляет три маяка в порядке синий, зелёный, красный слева направо.
    private func setupBeacons() {
        world.addChild(beaconGroup)
        makeBeacon(x: -1.25, color: .systemBlue)   // индекс 0
        makeBeacon(x: 0, color: .systemGreen)      // индекс 1
        makeBeacon(x: 1.25, color: .systemRed)     // индекс 2
    }

    // Создаёт сундук из двух деталей: корпуса и отдельной подвижной крышки.
    private func setupChest() {
        chestGroup.position = SIMD3<Float>(0, 0, -0.85)
        world.addChild(chestGroup)
        chestBody = makeBox(size: SIMD3<Float>(0.9, 0.45, 0.6), color: .brown,
                            position: SIMD3<Float>(0, 0.225, 0))
        chestBody.generateCollisionShapes(recursive: false)
        chestGroup.addChild(chestBody)
        chestLid = makeBox(size: SIMD3<Float>(1, 0.15, 0.7), color: .systemYellow,
                           position: SIMD3<Float>(0, 0.525, 0))
        chestLid.generateCollisionShapes(recursive: false)
        chestGroup.addChild(chestLid)
    }

    // Добавляет заголовок и подсказку поверх 3D-сцены.
    private func setupHUD() {
        let title = UILabel()
        title.text = "Тайна трёх маяков"
        title.font = .boldSystemFont(ofSize: 26)
        title.textAlignment = .center
        title.textColor = .black
        title.translatesAutoresizingMaskIntoConstraints = false
        view.addSubview(title)
        statusLabel.text = "Код: красный → синий → зелёный (0/3)"
        statusLabel.font = .systemFont(ofSize: 16)
        statusLabel.textAlignment = .center
        statusLabel.textColor = .black
        statusLabel.adjustsFontSizeToFitWidth = true
        statusLabel.translatesAutoresizingMaskIntoConstraints = false
        view.addSubview(statusLabel)
        NSLayoutConstraint.activate([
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
        restart.backgroundColor = UIColor.white.withAlphaComponent(0.9)
        restart.layer.cornerRadius = 14
        restart.translatesAutoresizingMaskIntoConstraints = false
        restart.addTarget(self, action: #selector(restartGame), for: .touchUpInside)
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
        let point = tap.location(in: gameView)
        guard let hit = gameView.entity(at: point) else { return }
        if state == .unlocked && (hit === chestBody || hit === chestLid) {
            openChest()
            return
        }
        guard state == .solving else { return }
        guard let index = beaconLights.firstIndex(where: { $0 === hit }) else { return }
        pressBeacon(at: index)
    }

    // Проверяет очередной цвет: правильный увеличивает шаг, ошибка сбрасывает загадку.
    private func pressBeacon(at index: Int) {
        if index != secretOrder[step] {
            resetBeacons()
            statusLabel.text = "Не тот маяк! Попробуй снова: красный → синий → зелёный"
            return
        }
        beaconLights[index].scale = SIMD3<Float>(repeating: 1.25)
        step += 1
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
            light.scale = SIMD3<Float>(repeating: 1)
        }
    }

    // Открывает крышку и кладёт золотой шар-сокровище внутрь сундука.
    private func openChest() {
        state = .won
        var target = chestLid.transform
        target.translation.y = 0.95
        lidAnimation = chestLid.move(to: target, relativeTo: chestGroup, duration: 0.6)
        let gold = makeSphere(radius: 0.22, color: .systemYellow,
                              position: SIMD3<Float>(0, 0.57, 0))
        chestGroup.addChild(gold)
        treasure = gold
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
