import XCTest
final class Touch: XCTestCase {
  let app = XCUIApplication(bundleIdentifier: "com.bobscoloringbook.app")
  func state() -> String { usleep(700_000)
    let e = app.webViews.staticTexts.matching(NSPredicate(format: "label BEGINSWITH 'DBG'")).firstMatch
    return e.exists ? e.label : "no state" }
  func at(_ x: Double, _ y: Double) -> XCUICoordinate { app.coordinate(withNormalizedOffset: CGVector(dx: x, dy: y)) }
  func say(_ s: String) { print("TOUCH| \(s)") }
  func btn(_ t: String) { let b = app.webViews.descendants(matching: .any).matching(NSPredicate(format: "label == %@", t)).firstMatch; if b.waitForExistence(timeout: 4) { b.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.5)).tap() } else { say("no button \(t)") } }
  func field(_ s: String, _ k: String) -> String { guard let r = s.range(of: "\"\(k)\":") else { return "?" }; return String(s[r.upperBound...].prefix(while: { $0 != "," })) }
  var colour = 0
  func check(_ name: String) { // new colour, a few taps, the eraser, the zoom button, a pinch
    let pal = app.webViews.descendants(matching: .any).matching(NSPredicate(format: "label BEGINSWITH 'Color #'")); colour += 1
    let a = state(); let c = pal.element(boundBy: 1 + colour % 4); if c.exists { c.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.5)).tap() } else { say("no colours") }
    at(0.5, 0.38).tap(); at(0.42, 0.45).tap(); let b = state()
    btn("Eraser"); at(0.5, 0.38).tap(); let d = state(); btn("Eraser")
    app.webViews.firstMatch.pinch(withScale: 2, velocity: 2); let z = state()
    let ok = field(a, "h") != field(b, "h") && field(b, "h") != field(d, "h") && field(a, "pix") != field(b, "pix")
    say("\(ok ? "ok  " : "FAIL") \(name) paint \(field(a, "h") != field(b, "h")) pixels \(field(a, "pix") != field(b, "pix")) erase \(field(b, "h") != field(d, "h")) pinch \(field(d, "s"))>\(field(z, "s")) :: \(z)") }
  func done() { btn("Done") ; usleep(900_000) }
  func testTouch() {
    app.launchArguments = ["-AppleLanguages", "(en)", "-AppleLocale", "en_US"]; app.launch(); sleep(6)
    say("start \(state())"); say("buttons \(app.webViews.buttons.allElementsBoundByIndex.prefix(24).map { $0.label })")
    let shot = XCTAttachment(screenshot: app.screenshot()); shot.lifetime = .keepAlways; add(shot)
    for y in [0.25, 0.32, 0.4, 0.48, 0.55] { for x in [0.25, 0.5, 0.7] { at(x, y).tap() } }
    check("before Done")
    done(); say("after Done \(state())"); btn("Keep coloring"); check("Done, Keep coloring")
    at(0.5, 0.45).tap(); btn("Done"); btn("Keep coloring"); check("quick Done, quick Keep")
    done(); app.webViews.firstMatch.pinch(withScale: 2, velocity: 2); btn("Keep coloring"); check("pinch on the finished picture")
    done(); btn("Watch it again"); usleep(200_000); btn("Keep coloring"); check("replay, Keep during it")
    done(); btn("Save or send"); sleep(1); btn("Close"); btn("Keep coloring"); check("save window, Keep")
    done(); at(0.5, 0.4).press(forDuration: 1.3); btn("Keep coloring"); check("long press on the finished picture")
    at(0.5, 0.4).press(forDuration: 1.3); at(0.4, 0.5).doubleTap(); check("long press and double tap while colouring")
    at(0.5, 0.45).press(forDuration: 0.1, thenDragTo: at(0.5, 0.99)); check("drag off the picture, over the palette")
    at(0.99, 0.01).press(forDuration: 0.05, thenDragTo: at(0.9, 0.6)); sleep(1); at(0.5, 0.95).press(forDuration: 0.05, thenDragTo: at(0.5, 0.2)); sleep(1); app.activate(); sleep(1); check("control centre")
    XCUIDevice.shared.press(.home); sleep(2); app.activate(); sleep(2); check("home and back")
    done(); XCUIDevice.shared.press(.home); sleep(2); app.activate(); sleep(2); btn("Keep coloring"); check("Done, home and back, Keep")
    XCUIDevice.shared.orientation = .landscapeLeft; sleep(1); XCUIDevice.shared.orientation = .portrait; sleep(1); check("turned twice")
  }
}
