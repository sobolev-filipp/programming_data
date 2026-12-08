import SpriteKit

class MemoryThemeScene: SKScene {
    // Сохраняем именно существующего кота, не создаём нового.
    var mainScene: GameScene?
    var leaving = false

    override func didMove(to view: SKView) {
        backgroundColor = .rgb(250, 235, 210)
        let title = SKLabelNode(text: "Выбери тему")
        title.fontSize = 30
        title.fontColor = .black
        title.position = CGPoint(x: size.width / 2, y: size.height - 100)
        addChild(title)
        createButton(text: "Персонажи", name: "characters", y: size.height * 0.65)
        createButton(text: "Животные", name: "animals", y: size.height * 0.50)
        createButton(text: "Еда", name: "food", y: size.height * 0.35)
        createButton(text: "К коту", name: "back", y: 65)
    }

    func createButton(text: String, name: String, y: CGFloat) {
        let button = SKShapeNode(rectOf: CGSize(width: min(250, size.width - 30), height: 55), cornerRadius: 12)
        button.fillColor = .rgb(155, 130, 210)
        button.name = name
        button.position = CGPoint(x: size.width / 2, y: y)
        let label = SKLabelNode(text: text)
        label.fontSize = 23
        label.verticalAlignmentMode = .center
        label.zPosition = 1
        button.addChild(label)
        addChild(button)
    }

    override func touchesBegan(_ touches: Set<UITouch>, with event: UIEvent?) {
        guard !leaving, let touch = touches.first else { return }
        for node in nodes(at: touch.location(in: self)) {
            let name = node.name ?? node.parent?.name ?? ""
            switch name {
            case "characters", "animals", "food": startMemory(theme: name); return
            case "back": goBack(); return
            default: break
            }
        }
    }

    func startMemory(theme: String) {
        leaving = true
        let scene = MemoryScene(size: size)
        scene.scaleMode = .resizeFill
        scene.mainScene = mainScene
        scene.selectedTheme = theme
        view?.presentScene(scene, transition: .fade(withDuration: 0.4))
    }

    func goBack() {
        guard let scene = mainScene else { return }
        leaving = true
        view?.presentScene(scene, transition: .fade(withDuration: 0.4))
    }
}
