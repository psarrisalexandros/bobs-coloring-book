import XCTest
final class Touch: XCTestCase {
  func testAds() {
    continueAfterFailure = true
    let app = XCUIApplication(bundleIdentifier: "com.bobscoloringbook.app"), home = XCUIApplication(bundleIdentifier: "com.apple.springboard")
    app.activate()
    for i in 0..<50 {
      for t in ["Consent", "Ask App Not to Track", "Close Advertisement", "Close"] { for a in [app, home] {
        let b = a.buttons.matching(NSPredicate(format: "label == %@", t)).firstMatch
        if b.exists && b.isHittable { b.tap(); print("TOUCH| \(i) pressed \(t)") }
      } }
      if i % 6 == 0 { print("TOUCH| \(i) texts \(app.staticTexts.allElementsBoundByIndex.prefix(6).map { $0.label.prefix(30) })") }
      sleep(3)
    }
  }
}
