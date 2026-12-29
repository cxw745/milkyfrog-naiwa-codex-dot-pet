#pragma once
#include <fstream>
#include <dlfcn.h>

// 使用 libwebp 的无损编码器，将独立透明帧按时长封装为循环 WebP。
string word(unsigned n,int length){
    string result;
    for(int i=0;i<length;i++)result+=char(n>>(8*i));
    return result;
}
string chunk(string name,const string& data){
    return name+word(data.size(),4)+data+string(data.size()%2,0);
}
struct Loop{
    int width,height;
    string data;
    Loop(int w,int h):width(w),height(h){
        data="WEBP"+chunk("VP8X",word(18,4)+word(w-1,3)+word(h-1,3))+chunk("ANIM",string(6,0));
    }
    void append(CGImageRef image,int duration){
        using Encode=size_t(*)(const uint8_t*,int,int,int,uint8_t**);
        static auto library=dlopen(getenv("WEBP_LIBRARY"),RTLD_NOW);
        static auto encode=(Encode)dlsym(library,"WebPEncodeLosslessRGBA");
        static auto release=(void(*)(void*))dlsym(library,"WebPFree");
        if(!encode||!release)throw runtime_error("WEBP_LIBRARY");
        auto c=canvas(width,height);
        CGContextDrawImage(c,CGRectMake(0,0,width,height),image);
        auto bytes=(uint8_t*)CGBitmapContextGetData(c);
        for(int i=0;i<width*height*4;i+=4){
            int alpha=bytes[i+3];
            if(alpha>0&&alpha<255)for(int k=0;k<3;k++)
                bytes[i+k]=min(255,(bytes[i+k]*255+alpha/2)/alpha);
        }
        uint8_t *result=nullptr;
        size_t length=encode(bytes,width,height,4*width,&result);
        if(length<20)throw runtime_error("WebP encoding");
        string header=string(6,0)+word(width-1,3)+word(height-1,3)+word(duration,3)+word(2,1);
        data+=chunk("ANMF",header+string((char*)result+12,length-12));
        release(result);CGContextRelease(c);
    }
    void write(fs::path file){
        ofstream output(file,ios::binary);
        output<<chunk("RIFF",data);
        if(!output)throw runtime_error(file.string());
    }
};
