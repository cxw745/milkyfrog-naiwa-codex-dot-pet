#include <algorithm>
#include <cmath>
#include <fstream>
#include <string>
#include <vector>

using namespace std;
constexpr int w=768,h=832;
using Pixel=unsigned char __attribute__((ext_vector_type(4)));
using Color=float __attribute__((ext_vector_type(4)));
using Frame=vector<Pixel>;

float ramp(float a,float b,float x) {
    float t=clamp((x-a)/(b-a),0.f,1.f);
    return t*t*(3-2*t);
}

Color readColor(Pixel p) {
    return __builtin_convertvector(p,Color);
}

Pixel sample(const Frame& src,float x,float y) {
    int i=int(y)*w+int(x);
    float a=x-int(x),b=y-int(y);
    Color top=readColor(src[i])*(1-a)+readColor(src[i+1])*a;
    Color bottom=readColor(src[i+w])*(1-a)+readColor(src[i+w+1])*a;
    return __builtin_convertvector(top*(1-b)+bottom*b+.5f,Pixel);
}

Pixel channelBytes(Color c) {
    Pixel result{};
    for (int i=0;i<4;i++) result[i]=roundf(clamp(c[i],0.f,255.f));
    return result;
}

// 保持大腿随重心运动，用首帧小腿连续衔接到相同脚掌。
Pixel planted(const Frame& current, const Frame& rest, int col, int x, int y) {
    if (y<628 || x<220 || x>553) return current[y*w+x];
    if (y>=712) return rest[y*w+x];
    constexpr float rise[] = {0,26,13,34,6};
    constexpr float outer[] = {0,-5,-6,-7,-5};
    constexpr float inner[] = {0,-1,-9,-1,-9};
    constexpr float right[] = {0,7,-7,9,-8};
    float near = ramp(362,389,x);
    float shift = outer[col]*(1-ramp(290,357,x))+inner[col]*near;
    shift += (right[col]-inner[col])*ramp(414,487,x);
    float bend = rise[col]*ramp(289,372,x)*ramp(465,399,x);
    float fade = ramp(719,650,y);
    float sy = y-bend*fade;
    float sx = x-shift*fade;
    float center = ramp(300,361,x)*ramp(469,426,x);
    float mix = ramp(641,671,y)*(1-center)+ramp(625+rise[col],640+rise[col],y)*center;
    Pixel leg = sample(rest,sx,sy);
    Color a = readColor(current[y*w+x]);
    Color b = readColor(leg);
    Color c = a*(1-mix)+b*mix;
    if (c.w>0) {
        float weight = b.w*mix/c.w;
        float alpha = c.w;
        c = a*(1-weight)+b*weight;
        c.w = alpha;
    }
    return channelBytes(c);
}

// 站姿中间色及亮部的色相曲线。每行共用一组参数，避免相邻帧闪色。
Pixel grade(Pixel input,int row,int y) {
    if (row==1 || !input.w) return input;
    Color p=readColor(input);
    constexpr float light[] = {0,0,-7,-7,-1,11,1,3,4,8};
    float strength = ramp(142,185,p.x)*ramp(88,134,p.y)*ramp(246,207,p.y);
    if (row==4 || row==6 || row==7 || row==8) strength*=ramp(632,570,y);
    if (row==5 || row==9) strength*=ramp(728,685,y);
    if (row==2 || row==3) strength*=ramp(795,753,y);
    float yellow = ramp(46,72,p.y-p.z)*ramp(21,39,p.x-p.y);
    float cream = ramp(14,26,p.y-p.z)*ramp(61,46,p.y-p.z)*ramp(9,24,p.x-p.y);
    if (row==2 || row==3) cream=0;
    float g=p.y+light[row]*strength;
    float r=g+52-9*ramp(189,216,g);
    float b=.62f*g-29+18*ramp(184,208,g);
    Color skin = {r,g,b,p.w};
    constexpr float bellyLift[] = {0,0,0,0,1,14,0,4,4,0};
    float bellyG=p.y+bellyLift[row];
    Color belly = {bellyG+33,bellyG,bellyG-35,p.w};
    float lift = row==6 ? 1.6f : 0.f;
    skin.z+=lift;
    return channelBytes(p+(skin-p)*(.89f*yellow*strength)+(belly-p)*(.78f*cream*strength));
}

int main() {
    for (int row=1;row<=9;row++) {
        ifstream in(to_string(row)+".rgba",ios::binary);
        ofstream out("unified/"+to_string(row)+".rgba",ios::binary);
        Frame frame(w*h),rest,output(w*h);
        int col=0;
        while (in.read((char*)frame.data(),w*h*4)) {
            if (col==0) rest=frame;
            for(int y=0;y<h;y++) {
                for (int x=0;x<w;x++) {
                    Pixel p=frame[y*w+x];
                    if (row==5 && col>0) p=planted(frame,rest,col,x,y);
                    output[y*w+x]=grade(p,row,y);
                }
            }
            out.write((char*)output.data(),w*h*4);
            col++;
        }
        constexpr int counts[]={0,6,8,8,4,5,8,6,6,6};
        if (col!=counts[row] || !out) return 1;
    }
}
