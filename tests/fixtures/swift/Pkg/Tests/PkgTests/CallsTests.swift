import Pkg
import XCTest

final class CallsTests: XCTestCase {
    func testPlan() {
        XCTAssertGreaterThan(Jordan().plan(), 0)
    }
}
