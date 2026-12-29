#include "poses.hpp"

CFURLRef url(string path){
    return CFURLCreateFromFileSystemRepresentation(nullptr,(const UInt8*)path.data(),path.size(),false);
}
void png(CGImageRef image,string path){
    auto dest=url(path);
    auto writer=CGImageDestinationCreateWithURL(dest,CFSTR("public.png"),1,nullptr);
    if(!writer)throw runtime_error(path);
    CGImageDestinationAddImage(writer,image,nullptr);
    if(!CGImageDestinationFinalize(writer))throw runtime_error(path);
    CFRelease(writer);CFRelease(dest);
}
CGContextRef canvas(int w,int h){
    auto c=CGBitmapContextCreate(nullptr,w,h,8,w*4,space,kCGImageAlphaPremultipliedLast);
    CGContextSetInterpolationQuality(c,kCGInterpolationHigh);
    return c;
}
#include "loop.hpp"
int main(int argc,char**argv){
    if(argc<6)return 2;
    auto source=url(argv[1]);auto input=CGImageSourceCreateWithURL(source,nullptr);
    if(!input)return 3;
    portrait=CGImageSourceCreateImageAtIndex(input,0,nullptr);
    int id=stoi(argv[2]),count=stoi(argv[3]);fs::path out=argv[4];
    if(argc!=5+count||id<0||id>27)return 4;
    Loop preview(192,208),smooth(288,312);
    auto strip=canvas(192*count,208);
    fs::create_directories(out/"hd");
    for(int index=0;index<count+32;index++){
        bool demo=index>=count;
        auto file=(index<9?"0"s:"")+to_string(index+1)+".png";
        ctx=canvas(demo?384:768,demo?416:832);
        shift({0,demo?416.:832.});if(!demo)scale(2,2);scale(1,-1);
        // 以画布中心为基准为动作保留边距。
        shift({192,208});
        double k=id==4?.89:id==14?.93:id==3?.94:id==23?.95:.98;
        scale(k,k);shift({-192,-208});
        render(id,demo?(index-count)/32.:(index+.07)/count);
        auto frame=CGBitmapContextCreateImage(ctx);
        if(demo){
            smooth.append(frame,40);CGImageRelease(frame);CGContextRelease(ctx);continue;
        }
        png(frame,out/"hd"/file);
        auto small=canvas(192,208);CGContextDrawImage(small,CGRectMake(0,0,192,208),frame);
        auto finalFrame=CGBitmapContextCreateImage(small);
        png(finalFrame,out/file);
        preview.append(finalFrame,stoi(argv[5+index]));
        CGContextDrawImage(strip,CGRectMake(index*192,0,192,208),finalFrame);
        CGImageRelease(finalFrame);CGContextRelease(small);CGImageRelease(frame);CGContextRelease(ctx);
    }
    auto row=CGBitmapContextCreateImage(strip);
    png(row,out/(out.filename().string()+".png"));
    CGImageRelease(row);CGContextRelease(strip);
    preview.write(out/"preview.webp");smooth.write(out/"smooth.webp");
    CFRelease(source);CFRelease(input);CGImageRelease(portrait);
}
