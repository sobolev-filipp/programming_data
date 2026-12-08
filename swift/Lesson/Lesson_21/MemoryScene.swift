import SpriteKit

class MemoryScene: SKScene {
    var mainScene: GameScene?
    var selectedTheme = "characters"
    // Первый набор — текст; остальные — имена Image Set в Assets.
    let themes: [String: [String]] = [
        "characters": ["🧙", "🥷", "🤖", "🦸", "🧛", "👸"],
        "animals": ["cat", "dog", "fox", "panda", "rabbit", "frog"],
        "food": ["pizza", "burger", "donut", "strawberry", "icecream", "watermelon"]
    ]
    var pictures: [String] = []
    var cards: [SKShapeNode] = []
    var firstCard = -1
    var secondCard = -1
    var canTap = true
    var foundPairs = 0
    var scoreLabel: SKLabelNode!
    var cardSize: CGFloat = 85
    var leaving = false
    var won = false

    override func didMove(to view: SKView) {
        backgroundColor = .rgb(250, 235, 210)
        let chosen = themes[selectedTheme] ?? themes["characters"]!
        pictures = chosen + chosen // каждый элемент встречается дважды
        pictures.shuffle()
        createTitle()
        createCards()
        createBackButton()
    }

    func createTitle() {
        let title = SKLabelNode(text: "Найди пару!")
        title.fontSize = 30
        title.fontColor = .black
        title.position = CGPoint(x: size.width / 2, y: size.height - 75)
        addChild(title)
        scoreLabel = SKLabelNode(text: "Найдено пар: 0/6")
        scoreLabel.fontSize = 20
        scoreLabel.fontColor = .black
        scoreLabel.position = CGPoint(x: size.width / 2, y: size.height - 110)
        addChild(scoreLabel)
    }

    func createCards() {
        let gap: CGFloat = 10
        cardSize = min(85, (size.width - 50) / 3, (size.height - 260) / 4)
        for i in 0..<pictures.count {
            let column = i % 3
            let row = i / 3
            let card = SKShapeNode(rectOf: CGSize(width: cardSize, height: cardSize), cornerRadius: 12)
            card.fillColor = .rgb(155, 130, 210)
            card.strokeColor = .white
            card.name = "card_\(i)"
            card.position = CGPoint(x: size.width / 2 + CGFloat(column - 1) * (cardSize + gap),
                                    y: size.height / 2 + (1.5 - CGFloat(row)) * (cardSize + gap))
            addQuestion(to: card)
            addChild(card)
            cards.append(card)
        }
    }

    func addQuestion(to card: SKShapeNode) {
        let question = SKLabelNode(text: "?")
        question.name = "question"
        question.fontSize = cardSize * 0.45
        question.verticalAlignmentMode = .center
        question.zPosition = 1
        card.addChild(question)
    }

    func openCard(_ index: Int) {
        let card = cards[index]
        card.childNode(withName: "question")?.removeFromParent()
        let picture = pictures[index]
        if selectedTheme == "characters" || themes[selectedTheme] == nil {
            let label = SKLabelNode(text: picture)
            label.name = "content"
            label.fontSize = cardSize * 0.55
            label.verticalAlignmentMode = .center
            label.zPosition = 1
            card.addChild(label)
        } else {
            let image = SKSpriteNode(imageNamed: picture)
            image.name = "content"
            let side = cardSize * 0.8
            let factor = side / max(image.size.width, image.size.height, 1)
            image.size = CGSize(width: image.size.width * factor, height: image.size.height * factor)
            image.zPosition = 1
            card.addChild(image)
        }
        card.fillColor = .white
        card.run(.sequence([.scale(to: 1.08, duration: 0.1), .scale(to: 1, duration: 0.1)]))
    }

    func closeCard(_ index: Int) {
        let card = cards[index]
        card.childNode(withName: "content")?.removeFromParent()
        addQuestion(to: card)
        card.fillColor = .rgb(155, 130, 210)
    }

    func resetSelection() {
        firstCard = -1
        secondCard = -1
        canTap = true
    }

    func checkPair() {
        if pictures[firstCard] == pictures[secondCard] {
            cards[firstCard].name = "found"
            cards[secondCard].name = "found"
            cards[firstCard].fillColor = .systemGreen
            cards[secondCard].fillColor = .systemGreen
            foundPairs += 1
            scoreLabel.text = "Найдено пар: \(foundPairs)/6"
            resetSelection()
            if foundPairs == pictures.count / 2 { winGame() }
        } else {
            canTap = false
            let first = firstCard
            let second = secondCard
            run(.sequence([.wait(forDuration: 1), .run { [weak self] in
                guard let self = self else { return }
                self.closeCard(first)
                self.closeCard(second)
                self.resetSelection()
            }]))
        }
    }

    override func touchesBegan(_ touches: Set<UITouch>, with event: UIEvent?) {
        guard !leaving, let touch = touches.first else { return }
        let hits = nodes(at: touch.location(in: self))
        for node in hits {
            if node.name == "back" || node.parent?.name == "back" {
                if won { returnToKitty() } else { goBack() }
                return
            }
        }
        guard canTap else { return }
        for node in hits {
            let target = (node.name == "question" || node.name == "content") ? (node.parent ?? node) : node
            let name = target.name ?? ""
            guard name.hasPrefix("card_"), let index = Int(name.dropFirst(5)), cards.indices.contains(index) else { continue }
            if index == firstCard { return }
            openCard(index)
            if firstCard == -1 { firstCard = index }
            else { secondCard = index; checkPair() }
            return
        }
    }

    func createBackButton() {
        let button = SKShapeNode(rectOf: CGSize(width: 180, height: 50), cornerRadius: 12)
        button.name = "back"
        button.fillColor = .rgb(100, 180, 130)
        button.position = CGPoint(x: size.width / 2, y: 65)
        let label = SKLabelNode(text: "Назад")
        label.fontSize = 22
        label.verticalAlignmentMode = .center
        label.zPosition = 1
        button.addChild(label)
        addChild(button)
    }

    func goBack() {
        leaving = true
        removeAllActions()
        let scene = MemoryThemeScene(size: size)
        scene.scaleMode = .resizeFill
        scene.mainScene = mainScene
        view?.presentScene(scene, transition: .fade(withDuration: 0.4))
    }

    func winGame() {
        guard !won else { return }
        won = true
        canTap = false
        scoreLabel.text = "Победа! Радость +25"
        mainScene?.gameReward()
        run(.sequence([.wait(forDuration: 2), .run { [weak self] in self?.returnToKitty() }]))
    }

    func returnToKitty() {
        guard !leaving, let scene = mainScene else { return }
        leaving = true
        removeAllActions()
        view?.presentScene(scene, transition: .fade(withDuration: 0.4))
    }
}
