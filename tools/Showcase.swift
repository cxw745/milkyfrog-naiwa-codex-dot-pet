import AppKit

// 从 hd-assets 的透明动画帧排版。每屏共用同一倍率和脚底基线。
let files = FileManager.default
let base = URL(fileURLWithPath: files.currentDirectoryPath)
let hd = URL(fileURLWithPath: CommandLine.arguments[1])
let actionRoot = hd.appendingPathComponent("C-25fps/frames")
let dirs = try files.contentsOfDirectory(at: actionRoot, includingPropertiesForKeys:nil)
    .filter { $0.lastPathComponent.hasPrefix("NW_A") }.sorted { $0.path < $1.path }
let counts = try dirs.map { try files.contentsOfDirectory(atPath:$0.path).filter{$0.hasSuffix(".png")}.count }
precondition(counts == [40,32,32,28,29,56,40,40,36])
let eyeFile = base.appendingPathComponent("assets/brand/milky-eye.png")
let eye = NSImage(contentsOf:eyeFile)!
let ink = 0x102E25, muted = 0x48665B, green = 0x106548, lime = 0xC9ED93
let yellow = 0xFFCF4A, mint = 0xE7F4E8, beige = 0xFFF3D7, ice = 0xE8F4F7
let line = 0xDAE7DE, white = 0xFFFFFF
let cw = 1440, ch = 1000
let marks = ["揉肚子","向右爬行","向左爬行","挥手问好","捧腹大笑","低头沮丧","摊手等你","托腮思考","仰头大笑"]
let en = ["Belly rub","Crawl right","Crawl left","Wave hello","Belly laugh","Head down","Open palms","Chin rub","Laugh out loud"]
let on = ["空闲","向右移动","向左移动","首次唤醒","鼠标悬停","任务失败","等待输入","执行任务","结果就绪"]
let when = ["Idle","Move right","Move left","First wake","Hover","Task failed","Input needed","Working","Result ready"]
let ids = ["idle","running-right","running-left","waving","jumping","failed","waiting","running","review"]
let titles = ["九种动作","日常和移动","互动和情绪","工作和结果"]
let descriptions = ["Nine moves","On the move","Reactions","At work"]
let ticks = 62

func color(_ value:Int) -> NSColor {
    NSColor(srgbRed:CGFloat(value>>16)/255,green:CGFloat((value>>8)&255)/255,blue:CGFloat(value&255)/255,alpha:1)
}
func block(_ x:CGFloat, _ y:CGFloat, _ w:CGFloat, _ h:CGFloat, _ r:CGFloat, _ fill:Int) {
    color(fill).setFill()
    NSBezierPath(roundedRect:NSRect(x:x,y:y,width:w,height:h),xRadius:r,yRadius:r).fill()
}

@discardableResult
func word(_ label:String, _ x:CGFloat, _ y:CGFloat, _ pt:CGFloat, _ fill:Int=ink,
          _ face:String="AvenirNext-DemiBold", _ anchor:CGFloat=0, _ kern:CGFloat=0)->CGFloat {
    let selected = NSFont(name:face,size:pt) ?? NSFont.boldSystemFont(ofSize:pt)
    let inkText=NSAttributedString(string:label,attributes:[.font:selected,.foregroundColor:color(fill),.kern:kern])
    let sz=inkText.size()
    let left=x-anchor*sz.width
    let up=y-sz.height*0.5
    precondition(left >= 0 && left+sz.width <= CGFloat(cw) && up>=0 && up+sz.height<=CGFloat(ch),label)
    inkText.draw(at:NSPoint(x:left,y:up))
    return left+sz.width
}
func star(_ x:CGFloat,_ y:CGFloat,_ r:CGFloat,_ fill:Int) {
    let line=NSBezierPath()
    line.move(to:NSPoint(x:x,y:y-r))
    for i in 0..<4 {
        let a=CGFloat(i)*CGFloat.pi/2
        line.curve(to:NSPoint(x:x+r*cos(a),y:y+r*sin(a)),
                   controlPoint1:NSPoint(x:x,y:y),controlPoint2:NSPoint(x:x,y:y))
    }
    color(fill).setFill()
    line.fill()
}
func brand(_ fg:Int = ink) {
    let end=word("MilkyFr",50,79,89,fg,"AvenirNext-Heavy",0,-5)
    let sz:CGFloat = 76
    eye.draw(in:NSRect(x:end-9,y:82-sz/2,width:sz,height:sz),from:.zero,
             operation:.sourceOver,fraction:1,respectFlipped:true,hints:nil)
    let final=word("g",end+55,79,89,fg,"AvenirNext-Heavy",0,-5)
    word("奶蛙",final+23,84,49,fg,"PingFangSC-Semibold",0,-2)
    star(final+136,55,17,yellow)
}
func header(_ page:Int) {
    block(0,0,1440,1000,0,white)
    brand()
    word(titles[page],1390,63,41,ink,"PingFangSC-Semibold",1)
    word(descriptions[page].uppercased(),1390,111,22,green,"AvenirNext-Bold",1,2)
    block(52,157,1336,2,1,ink)
    block(52,920,1336,2,1,line)
    block(52,947,14,14,7,green)
    word("CODEX  /  DOT + PET",80,956,21,ink,"AvenirNext-Bold",0,1)
    for i in 0..<4 {
        block(640+CGFloat(45*i),950,36,10,5,i==page ? green : line)
    }
    word("0\(page+1)   /   04",1388,955,23,ink,"Menlo-Bold",1)
}
func drawPose(_ row:Int,_ tick:Int,_ x:CGFloat,_ foot:CGFloat,_ scale:CGFloat) {
    let n=counts[row], rounds=ticks/n
    let phase=[34,4,4,8,0,20,10,22,4][row]
    let k=(phase+tick*rounds*n/ticks)%n
    let path=dirs[row].appendingPathComponent(String(format:"%03d.png",k))
    let image=NSImage(contentsOf:path)!
    let crawl=row==1 || row==2
    let width:CGFloat=(crawl ? 612:468)*scale
    let height:CGFloat=(crawl ? 408:702)*scale
    let bottom:CGFloat=(crawl ? 390:684)*scale
    let rect=NSRect(x:x-width/2,y:foot-bottom,width:width,height:height)
    image.draw(in:rect,from:.zero,operation:.sourceOver,fraction:1,respectFlipped:true,hints:nil)
}
func overview(_ tick:Int) {
    for row in 0..<9 {
        let x=CGFloat(52+448*(row%3)), top=CGFloat(178+244*(row/3))
        let accent=[beige,mint,ice][(row+row/3)%3]
        block(x+3,top+31,180,180,90,accent)
        drawPose(row,tick,x+91,top+214,(row==1||row==2) ? 0.317:0.297)
        word(String(format:"%02d",row+1),x+208,top+62,20,green,"Menlo-Bold")
        if row==0 || row==7 {
            block(x+255,top+45,65,33,16.5,lime)
            word("Dot",x+287.5,top+62,20,ink,"AvenirNext-Bold",0.5)
        }
        word(marks[row],x+206,top+114,40,ink,"PingFangSC-Semibold",0,-0.7)
        word(en[row],x+208,top+166,28,muted,"AvenirNext-Medium")
        if row<6 { block(x,top+239,410,1,0,line) }
    }
}
func group(_ page:Int, _ tick:Int) {
    for i in 0..<3 {
        let row=(page-1)*3+i
        let x=CGFloat(269+i*451)
        if i>0 { block(x-226,207,1,663,0,line) }
        let capsule=[beige,mint,ice][(i+page-1)%3]
        block(x-176,253,352,352,176,capsule)
        word(String(format:"%02d",row+1),x-187,215,25,green,"Menlo-Bold")
        word(ids[row],x+186,215,23,muted,"Menlo-Regular",1)
        drawPose(row,tick,x,645,(row==1||row==2) ? 0.71:0.624)
        word(marks[row],x,711,51,ink,"PingFangSC-Semibold",0.5,-1)
        word(en[row],x,773,32,muted,"AvenirNext-DemiBold",0.5)
        block(x-177,823,354,60,30,ink)
        word(on[row]+"  ·  "+when[row],x,853,26,white,"PingFangSC-Medium",0.5)
    }
}

func draw(_ page:Int,_ tick:Int) -> NSBitmapImageRep {
    let image=NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:cw,pixelsHigh:ch,bitsPerSample:8,
        samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:cw*4,bitsPerPixel:32)!
    NSGraphicsContext.saveGraphicsState()
    let context=NSGraphicsContext(bitmapImageRep:image)!.cgContext
    context.translateBy(x:0,y:CGFloat(ch))
    context.scaleBy(x:1,y:-1)
    NSGraphicsContext.current=NSGraphicsContext(cgContext:context,flipped:true)
    NSGraphicsContext.current?.imageInterpolation = .high
    header(page)
    if page==0 { overview(tick) } else { group(page,tick) }
    NSGraphicsContext.restoreGraphicsState()
    return image
}

let target=URL(fileURLWithPath: CommandLine.arguments[2])
try files.createDirectory(at:target,withIntermediateDirectories:true)
for (name,fg) in [("wordmark-light",ink),("wordmark-dark",white)] {
    let mark=NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:2432,pixelsHigh:480,bitsPerSample:8,
        samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:2432*4,bitsPerPixel:32)!
    NSGraphicsContext.saveGraphicsState()
    let context=NSGraphicsContext(bitmapImageRep:mark)!.cgContext
    context.translateBy(x:-120,y:480+100)
    context.scaleBy(x:4,y:-4)
    NSGraphicsContext.current=NSGraphicsContext(cgContext:context,flipped:true)
    NSGraphicsContext.current?.imageInterpolation = .high
    brand(fg)
    NSGraphicsContext.restoreGraphicsState()
    try mark.representation(using:.png,properties:[:])!.write(to:target.appendingPathComponent(name+".png"))
}
for page in 0..<4 {
    for tick in 0..<(CommandLine.arguments.contains("--stills") ? 1:ticks) {
        try autoreleasepool {
            let image=draw(page,tick)
            if tick==0 {
                let file=target.appendingPathComponent("panel-\(page+1).png")
                try image.representation(using:.png,properties:[:])!.write(to:file)
            }
            if !CommandLine.arguments.contains("--stills") {
                FileHandle.standardOutput.write(Data(bytes:image.bitmapData!,count:cw*ch*4))
            }
        }
    }
}
