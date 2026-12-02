// usage: probe <x 0-1> <y 0-1 from top> <half box 0-1> <video::t> ...   -> mean RGB of the box per frame
import AVFoundation
import CoreGraphics
let a = CommandLine.arguments
let cx = Double(a[1])!, cy = Double(a[2])!, hb = Double(a[3])!
var gens: [String: AVAssetImageGenerator] = [:]
for spec in a.dropFirst(4) {
    let p = spec.components(separatedBy: "::"); let t = Double(p[1])!
    let g = gens[p[0]] ?? { let g = AVAssetImageGenerator(asset: AVURLAsset(url: URL(fileURLWithPath: p[0])))
        g.appliesPreferredTrackTransform = true; g.maximumSize = CGSize(width: 400, height: 900)
        g.requestedTimeToleranceBefore = CMTime(seconds: 0.05, preferredTimescale: 600)
        g.requestedTimeToleranceAfter = CMTime(seconds: 0.05, preferredTimescale: 600); return g }()
    gens[p[0]] = g
    guard let im = try? g.copyCGImage(at: CMTime(seconds: t, preferredTimescale: 600), actualTime: nil) else { print(spec, "fail"); continue }
    let w = im.width, h = im.height
    let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4, space: CGColorSpaceCreateDeviceRGB(),
                        bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
    ctx.draw(im, in: CGRect(x: 0, y: 0, width: w, height: h))
    let d = ctx.data!.bindMemory(to: UInt8.self, capacity: w * h * 4)
    var r = 0, gg = 0, b = 0, n = 0
    for y in Int((cy - hb) * Double(h))...Int((cy + hb) * Double(h)) { for x in Int((cx - hb) * Double(w))...Int((cx + hb) * Double(w)) {
        let o = (y * w + x) * 4; r += Int(d[o]); gg += Int(d[o + 1]); b += Int(d[o + 2]); n += 1 } }
    print("\(p[1]) \(r / n) \(gg / n) \(b / n)")
}
