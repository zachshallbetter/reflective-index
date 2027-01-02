// swift-tools-version:5.9
import PackageDescription

let package = Package(name: "Pkg", targets: [
    .target(name: "Pkg", path: "Sources/Pkg"),
    .testTarget(name: "PkgTests", dependencies: ["Pkg"]),
])
