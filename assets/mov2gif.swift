// Usage: swift mov2gif.swift <in.mov> [out.gif] [fps] [maxWidth] [start] [end]
// Easier: ~/Documents/Knowledge/assets/mov2gif "<in.mov>"  (output goes next to the video)
// Native macOS only (AVFoundation + ImageIO); no downloads.
import AVFoundation
import ImageIO
import UniformTypeIdentifiers
import Foundation

let a = CommandLine.arguments
guard a.count >= 2 else { print("usage: mov2gif <video.mov> [out.gif] [fps] [maxWidth] [start] [end]"); exit(1) }
guard FileManager.default.fileExists(atPath: a[1]) else { print("ไม่พบไฟล์: \(a[1])\nลากไฟล์วิดีโอจาก Finder มาวางใน Terminal เพื่อใส่ path ที่ถูกต้อง"); exit(1) }
let outPath = (a.count > 2 && !a[2].isEmpty) ? a[2] : (a[1] as NSString).deletingPathExtension + ".gif"
let fps = a.count > 3 ? Double(a[3])! : 12
let maxW = a.count > 4 ? Double(a[4])! : 960
let asset = AVURLAsset(url: URL(fileURLWithPath: a[1]))
let dur = CMTimeGetSeconds(asset.duration)
let start = a.count > 5 ? Double(a[5])! : 0
let end = a.count > 6 ? min(Double(a[6])!, dur) : dur
guard let track = asset.tracks(withMediaType: .video).first else { print("ไฟล์นี้ไม่มีภาพวิดีโอ หรือเปิดไม่ได้: \(a[1])"); exit(1) }
let sz = track.naturalSize.applying(track.preferredTransform)
let w = abs(sz.width), h = abs(sz.height)
print(String(format: "source %.0fx%.0f, %.2fs, nominal fps %.1f", w, h, dur, track.nominalFrameRate))

let gen = AVAssetImageGenerator(asset: asset)
gen.appliesPreferredTrackTransform = true
gen.requestedTimeToleranceBefore = .zero
gen.requestedTimeToleranceAfter = .zero
let scale = min(1, maxW / w)
gen.maximumSize = CGSize(width: w * scale, height: h * scale)

var times: [Double] = []
var t = start
while t < end { times.append(t); t += 1 / fps }

let out = URL(fileURLWithPath: outPath)
guard let dest = CGImageDestinationCreateWithURL(out as CFURL, UTType.gif.identifier as CFString, times.count, nil) else { print("cannot create gif"); exit(1) }
CGImageDestinationSetProperties(dest, [kCGImagePropertyGIFDictionary: [kCGImagePropertyGIFLoopCount: 0]] as CFDictionary)
let frameProps = [kCGImagePropertyGIFDictionary: [kCGImagePropertyGIFDelayTime: 1 / fps, kCGImagePropertyGIFUnclampedDelayTime: 1 / fps]] as CFDictionary
var n = 0
for s in times {
    if let img = try? gen.copyCGImage(at: CMTime(seconds: s, preferredTimescale: 600), actualTime: nil) {
        CGImageDestinationAddImage(dest, img, frameProps); n += 1
    }
}
guard CGImageDestinationFinalize(dest) else { print("finalize failed"); exit(1) }
print("wrote \(n) frames at \(fps) fps, width \(Int(w * scale)) -> \(outPath)")
