import XCTest
final class Touch: XCTestCase {
  let app = XCUIApplication(bundleIdentifier: "com.bobscoloringbook.app"), home = XCUIApplication(bundleIdentifier: "com.apple.springboard")
  func state() -> String { let e = app.webViews.staticTexts.matching(NSPredicate(format: "label BEGINSWITH 'DBG'")).firstMatch; return e.exists ? e.label : "no state" }
  func say(_ s: String) { print("TOUCH| \(s)") }
  func shot(_ n: String) { let a = XCTAttachment(screenshot: XCUIScreen.main.screenshot()); a.name = n; a.lifetime = .keepAlways; add(a) }
  func tapText(_ t: String) -> Bool { for a in [app, home] { let b = a.descendants(matching: .any).matching(NSPredicate(format: "label == %@", t)).firstMatch; if b.exists { b.tap(); return true } }; return false }
  func testAds() {
    app.launchArguments = ["-AppleLanguages", "(en)", "-AppleLocale", "en_US"]; app.launch()
    for _ in 0..<20 { if state() != "no state" { break }; sleep(1) }; sleep(3); say("start \(state())")
    for round in 1...3 {
      let pic = app.webViews.descendants(matching: .any).matching(NSPredicate(format: "label BEGINSWITH 'Cat'")).firstMatch
      say("round \(round) picture \(pic.exists) \(pic.label.prefix(40))"); if pic.exists { pic.tap() }; sleep(2); say("labels \(app.webViews.descendants(matching: .any).allElementsBoundByIndex.prefix(14).map { $0.label.prefix(24) })")
      if !tapText("Back") { say("no Back") }
      for i in 0..<12 { sleep(1); let no = XCUIApplication(bundleIdentifier: "com.apple.springboard").buttons["Ask App Not to Track"]; if no.exists { no.tap(); say("pressed no tracking") }; for t in ["Consent", "Ask App Not to Track"] { if tapText(t) { say("pressed \(t)") } }; if i == 2 { shot("round\(round)") } }
      shot("end\(round)"); say("round \(round) \(state())"); say("all \(app.descendants(matching: .any).allElementsBoundByIndex.map { $0.label }.filter { !$0.isEmpty }.prefix(14).map { $0.prefix(40) })")
      say("seen \(app.descendants(matching: .any).allElementsBoundByIndex.prefix(60).map { $0.label }.filter { $0.contains("Test") || $0.contains("Close") || $0.contains("onsent") }.prefix(6))")
      if !tapText("Close") { _ = tapText("Close Advertisement") }; sleep(2)
    }
  }
}
