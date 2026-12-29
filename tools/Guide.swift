import AppKit

// 输入只指定展示画幅、帧号和素材目录。角色取自项目原画，不改变安装图。
struct Job: Decodable {
    let panel: String
    let width: Int
    let height: Int
    let frames: [[Int]]
    let source: String
    let tone: Int
}

let job = try JSONDecoder().decode(Job.self, from: FileHandle.standardInput.readDataToEndOfFile())
let root = URL(fileURLWithPath: FileManager.default.currentDirectoryPath)
let source = URL(fileURLWithPath: job.source)
let ink = 0x102E25, muted = 0x48665B, green = 0x106548
let yellow = 0xFFCF4A, line = 0xDAE7DE, white = 0xFFFFFF, lime = 0xC9ED93
let pastel = [0xFFF3D7, 0xE7F4E8, 0xE8F4F7]
let chinese = "PingFangSC-Semibold", english = "AvenirNext-DemiBold"
let mono = "Menlo-Bold", bold = "AvenirNext-Bold"
let wordmark = NSImage(contentsOf:root.appendingPathComponent("assets/brand/wordmark-light.png"))!
let eye = NSImage(contentsOf:root.appendingPathComponent("assets/brand/milky-eye.png"))!

func color(_ hex: Int) -> NSColor {
    NSColor(srgbRed:CGFloat(hex>>16)/255, green:CGFloat((hex>>8)&255)/255,
            blue:CGFloat(hex&255)/255, alpha:1)
}

func box(_ x: CGFloat, _ y: CGFloat, _ w: CGFloat, _ h: CGFloat, _ radius: CGFloat, _ fill: Int) {
    color(fill).setFill()
    let bounds = NSRect(x:x,y:y,width:w,height:h)
    NSBezierPath(roundedRect:bounds,xRadius:radius,yRadius:radius).fill()
}

func dot(_ x: CGFloat, _ y: CGFloat, _ diameter: CGFloat, _ fill: Int) {
    box(x-diameter/2,y-diameter/2,diameter,diameter,diameter/2,fill)
}

func text(_ value: String, _ x: CGFloat, _ y: CGFloat, _ size: CGFloat,
          _ fill: Int = ink, _ font: String = chinese, _ anchor: CGFloat = 0) {
    let label = NSAttributedString(string:value,attributes:[
        .font:NSFont(name:font,size:size)!, .foregroundColor:color(fill)
    ])
    let dims = label.size()
    let start = NSPoint(x:x-dims.width*anchor, y:y-dims.height/2)
    precondition(start.x>=0 && start.x+dims.width<=CGFloat(job.width),value)
    precondition(start.y>=0 && start.y+dims.height<=CGFloat(job.height),value)
    label.draw(at:start)
}

func place(_ image: NSImage, _ x: CGFloat, _ y: CGFloat, _ w: CGFloat, _ h: CGFloat) {
    let bounds = NSRect(x:x,y:y,width:w,height:h)
    image.draw(in:bounds, from:.zero, operation:.sourceOver, fraction:1, respectFlipped:true, hints:nil)
}

func masthead(_ title: String, _ subtitle: String) {
    place(wordmark,27,21,608,120)
    text(title,1388,61,41,ink,chinese,1)
    text(subtitle,1388,109,24,green,bold,1)
    box(52,157,1336,2,1,ink)
}

// PNG 的裁切原点在左上角。保留整格 192 × 208 的位置关系。
func loadSheet(_ edition: String) -> CGImage {
    let path = root.appendingPathComponent("assets/gallery/\(edition).png")
    return CGImageSourceCreateImageAtIndex(CGImageSourceCreateWithURL(path as CFURL,nil)!,0,nil)!
}

let editions = ["A":loadSheet("A"), "B":loadSheet("B"), "C":loadSheet("C")]

func cell(_ row: Int, _ col: Int, _ edition: String = "C") -> NSImage {
    let bounds = CGRect(x:col*192,y:row*208,width:192,height:208)
    let crop = editions[edition]!.cropping(to:bounds)!
    return NSImage(cgImage:crop, size:bounds.size)
}

func pose(_ image: NSImage, _ x: CGFloat, _ baseline: CGFloat, _ scale: CGFloat) {
    place(image,x-96*scale,baseline-203*scale,192*scale,208*scale)
}

func card(_ index: Int) {
    let file = source.appendingPathComponent(String(format:"%02d.png",index+1))
    let image = NSImage(contentsOf:file)!
    dot(132,120,180,pastel[job.tone])
    pose(image,132,213,1)
    place(eye,14,12,32,32)
}

let names = ["揉肚子","向右爬行","向左爬行","挥手问好","捧腹大笑","低头沮丧","摊手等你","托腮思考","仰头大笑"]
let secondary = ["Belly rub","Crawl right","Crawl left","Wave hello","Belly laugh","Head down","Open palms","Chin rub","Laugh out loud"]

func single(_ row: Int, _ index: Int) {
    let triggers = ["空闲  ·  Idle","右移  ·  Move right","左移  ·  Move left","唤醒  ·  First wake",
                    "鼠标悬停  ·  Hover","任务失败  ·  Failed","等待输入  ·  Waiting",
                    "执行任务  ·  Working","结果就绪  ·  Ready"]
    let state = ["idle","running-right","running-left","waving","jumping","failed","waiting","running","review"]
    place(wordmark,17,17,380,75)
    text(String(format:"%02d  /  09",row+1),841,55,25,ink,mono,1)
    box(34,110,808,2,1,ink)
    dot(219,327,334,pastel[row%3])
    let file = jobFolder(row).appendingPathComponent(String(format:"%02d.png",index+1))
    pose(NSImage(contentsOf:file)!,219,506,2.19)
    text(names[row],436,208,57)
    text(secondary[row],438,275,36,muted,english)
    box(438,339,370,62,31,ink)
    text(triggers[row],623,370,29,white,chinese,0.5)
    text(state[row],440,456,25,green,mono)
}

func jobFolder(_ row: Int) -> URL {
    let folders = try! FileManager.default.contentsOfDirectory(at:source,includingPropertiesForKeys:nil)
    let prefix = String(format:"NW_A%02d_",row+1)
    return folders.first { $0.lastPathComponent.hasPrefix(prefix) }!
}

func idleChoices(_ index: Int) {
    masthead("四种待机","IDLE   /   SIX FRAMES")
    for (column,name) in ["hold","inward","alternate","outward"].enumerated() {
        let x = CGFloat(216+336*column)
        let sheet = root.appendingPathComponent("assets/idle/\(name).png")
        let source = CGImageSourceCreateWithURL(sheet as CFURL,nil)!
        let canvas = CGImageSourceCreateImageAtIndex(source,0,nil)!
        let bounds = CGRect(x:index*192,y:0,width:192,height:208)
        let image = NSImage(cgImage:canvas.cropping(to:bounds)!,size:bounds.size)
        dot(x,350,273,pastel[column%3])
        pose(image,x,507,1.85)
        if column==3 { box(x-110,530,220,57,28.5,lime) }
        text(["站立抱肚","向内揉肚","交替揉肚","向外揉肚"][column],x,558,38,ink,chinese,0.5)
        text(["Hold","Inward","Alternate","Outward"][column],x,611,29,muted,english,0.5)
    }
}

func twoStates(_ frame: [Int]) {
    masthead("等你开工，陪你动脑","MAC DOT   /   TWO STATES")
    box(720,202,2,332,1,line)
    for index in 0..<2 {
        let x: CGFloat = index==0 ? 217 : 895
        let row = index==0 ? 0 : 7
        let url = jobFolder(row)
            .appendingPathComponent(String(format:"%02d.png",frame[index]+1))
        dot(x,367,292,pastel[index])
        pose(NSImage(contentsOf:url)!,x,523,1.98)
        box(x+182,258,178,53,26.5,lime)
        text(row==0 ? "idle":"running",x+271,285,27,ink,mono,0.5)
        text(row==0 ? "双手揉肚子":"托腮思考",x+180,367,55)
        text(row==0 ? "Waiting for you":"Working on it",x+182,443,34,muted,english)
    }
}

func compareLaughs(_ frame: [Int]) {
    masthead("两种笑，三种演法","HOVER   /   RESULT")
    let names = ["A  原定稿修订", "B  高清版", "C  高清重制"]
    let legend = ["Original", "HD", "Remastered"]
    for (col, edition) in ["A","B","C"].enumerated() {
        let x = CGFloat(489+347*col)
        if col==2 { box(x-149,186,298,62,31,lime) }
        text(names[col],x,218,36,ink,chinese,0.5)
        text(legend[col],x,276,27,muted,english,0.5)
        for lineIndex in 0..<2 {
            let y = CGFloat(454+313*lineIndex)
            let row = lineIndex==0 ? 4 : 8
            dot(x,y,242,pastel[(col+lineIndex)%3])
            pose(cell(row,frame[lineIndex],edition),x,y+133,1.56)
        }
    }
    box(52,610,1336,2,1,line)
    for i in 0..<2 {
        let y = CGFloat(438+313*i)
        text(i==0 ? "鼠标悬停":"结果就绪",54,y-46,32,green)
        text(i==0 ? "捧腹笑":"仰头笑",51,y+13,55)
        text(i==0 ? "Hover":"Result ready",54,y+76,30,muted,english)
    }
}

func lookAround(_ n: Int) {
    masthead("16 个视线方向","CURSOR TRACKING   /   22.5°")
    let headX: CGFloat = 245
    let headY: CGFloat = 393
    dot(headX,headY,332,pastel[1])
    let theta = CGFloat(n)*CGFloat.pi/8
    dot(headX+193*sin(theta),headY-193*cos(theta),22,green)
    let face = cell(9+n/8,n%8)
    pose(face,headX,555,2.04)
    text(String(format:"%g°",22.5*Double(n)),headX,627,33,ink,mono,0.5)
    box(465,205,2,441,1,line)
    for i in 0..<16 {
        let x = CGFloat(539+113*(i%8))
        let y = CGFloat(305+222*(i/8))
        let selected = i==n
        dot(x,y,104,selected ? lime : pastel[i/8+1])
        let rect = CGRect(x:i%8*192+58,y:(9+i/8)*208+30,width:76,height:76)
        let crop = editions["C"]!.cropping(to:rect)!
        let image = NSImage(cgImage:crop,size:rect.size)
        NSGraphicsContext.saveGraphicsState()
        NSBezierPath(ovalIn:NSRect(x:x-52,y:y-52,width:104,height:104)).addClip()
        place(image,x-55,y-55,110,110)
        NSGraphicsContext.restoreGraphicsState()
        text(String(format:"%g°",22.5*Double(i)),x,y+85,22,selected ? green:muted,mono,0.5)
    }
}

func hdMotion(_ indices: [Int]) {
    masthead("高清动画","25 FPS   /   333 FRAMES")
    for i in 0..<9 {
        let x = CGFloat(149+449*(i%3)), y = CGFloat(301+248*(i/3))
        let crawl = i==1 || i==2
        let scale: CGFloat = crawl ? 0.317 : 0.297
        let width = (crawl ? 612 : 468)*scale
        let height = (crawl ? 408 : 702)*scale
        let bottom = (crawl ? 390 : 684)*scale
        let path = jobFolder(i).appendingPathComponent(String(format:"%03d.png",indices[i]))
        dot(x,y,180,pastel[(i+i/3)%3])
        place(NSImage(contentsOf:path)!,x-width/2,y+93-bottom,width,height)
        text(String(format:"%02d",i+1),x+113,y-60,21,green,mono)
        text(names[i],x+111,y-7,40)
        text(secondary[i],x+113,y+51,28,muted,english)
        if i<6 { box(x-95,y+122,415,2,1,line) }
    }
}

func reference() {
    masthead("站姿与移动","CHARACTER STUDY   /   C")
    let labels = ["站立抱肚","向右爬行","向左爬行"]
    let englishNames = ["Standing reference","Crawl right","Crawl left"]
    for i in 0..<3 {
        let x = CGFloat(272+448*i)
        let path = ["NW_A01_向外揉肚/06.png","NW_A02_向右爬行/03.png","NW_A03_向左爬行/03.png"][i]
        let still = NSImage(contentsOf:source.appendingPathComponent(path))!
        dot(x,412,355,pastel[i])
        pose(still,x,598,2.4)
        text(labels[i],x,676,44,ink,chinese,0.5)
        text(englishNames[i],x,732,30,muted,english,0.5)
        if i<2 { box(x+224,213,2,537,1,line) }
    }
}

func render(_ values: [Int]) -> NSBitmapImageRep {
    let bitmap = NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:job.width,pixelsHigh:job.height,
        bitsPerSample:8,samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,
        bytesPerRow:job.width*4,bitsPerPixel:32)!
    NSGraphicsContext.saveGraphicsState()
    let context = NSGraphicsContext(bitmapImageRep:bitmap)!.cgContext
    context.translateBy(x:0,y:CGFloat(job.height))
    context.scaleBy(x:1,y:-1)
    NSGraphicsContext.current = NSGraphicsContext(cgContext:context,flipped:true)
    NSGraphicsContext.current?.imageInterpolation = .high
    box(0,0,CGFloat(job.width),CGFloat(job.height),0,white)
    switch job.panel {
    case "card": card(values[0])
    case "single": single(values[0],values[1])
    case "idles": idleChoices(values[0])
    case "dot": twoStates(values)
    case "laughs": compareLaughs(values)
    case "gaze": lookAround(values[0])
    case "motion": hdMotion(values)
    case "reference": reference()
    default: fatalError("Unknown panel")
    }
    NSGraphicsContext.restoreGraphicsState()
    return bitmap
}

if CommandLine.arguments.count == 2 {
    let still = render(job.frames[0])
    try still.representation(using:.png,properties:[:])!.write(
        to:URL(fileURLWithPath:CommandLine.arguments[1]), options:.withoutOverwriting)
} else {
    for values in job.frames {
        autoreleasepool {
            let image = render(values)
            FileHandle.standardOutput.write(Data(bytes:image.bitmapData!, count:job.width*job.height*4))
        }
    }
}
