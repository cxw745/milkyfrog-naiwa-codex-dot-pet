#include <algorithm>
#include <cmath>
#include <cstdio>
#include <fstream>
#include <string>
#include <vector>

using namespace std;
constexpr int width=768, height=832;
using Pixel=unsigned char __attribute__((ext_vector_type(4)));
using Color=float __attribute__((ext_vector_type(4)));
using Frame=vector<Pixel>;

float ease(float a,float b,float v) {
    float t=clamp((v-a)/(b-a),0.f,1.f);
    return t*t*(3-2*t);
}

Color rgba(Pixel p) {
    return __builtin_convertvector(p,Color);
}

Pixel sample(const Frame& image,float x,float y) {
    int p=int(y)*width+int(x);
    float sx=x-int(x),sy=y-int(y);
    Color a=rgba(image[p])*(1-sx)+rgba(image[p+1])*sx;
    Color b=rgba(image[p+width])*(1-sx)+rgba(image[p+width+1])*sx;
    return __builtin_convertvector(a*(1-sy)+b*sy+.5f,Pixel);
}

struct Stroke {
    float lift,slide;
};

Stroke stroke(float turns,int mode,bool far) {
    // 画面向下为正。右手从椭圆右端出发，左手镜像。
    float angle=2*M_PI*turns;
    float direction=(mode==2 || (far && mode==1)) ? 1.f : -1.f;
    return {-direction*sinf(angle),.5f*(1-cosf(angle))};
}

// 掌心和指尖共用刚体运动。只在肘关节及掌外的阴影带过渡。
Frame render(const Frame& base,float phase,float backPhase,int mode) {
    Stroke near=stroke(phase,mode,false),far=stroke(backPhase,mode,true);
    Frame result=base;
    float angle=.097f*near.lift;
    float sn=sinf(angle),cs=cosf(angle);
    for (int y=368;y<565;y++) {
        for (int x=176;x<510;x++) {
            if (x<277) {
                // 远侧手掌贴着腹部外缘滑动，保留指下的接触阴影。
                float dx=8.f*far.slide;
                float dy=-10.5f*far.lift;
                float vertical=ease(375,437+dy,y)*ease(557,525+dy,y);
                float k=vertical*ease(282,261+dx,x);
                if (k>0) result[y*width+x]=sample(base,x-dx*k,y-dy*k);
            } else {
                // 旋转中心在肘部，掌根与前臂同时移动，手掌不随行程缩短。
                // 抵消绕肘旋转引起的横移，使指尖走闭合椭圆。
                float px=x-459+14.f*near.slide-68.f*sn;
                float py=y-427;
                float u=459+cs*px+sn*py;
                float v=427-sn*px+cs*py;
                float bottom=532-.32f*max(0,x-349);
                float dy=y-v;
                float elbow=ease(510,383,x)*ease(277,301-14*near.slide,x);
                float top=436-.55f*max(0,x-365);
                float k=elbow*ease(369,top+dy,y)*ease(bottom+32,bottom+dy,y);
                if (k>0) result[y*width+x]=sample(base,x+(u-x)*k,y+(v-y)*k);
            }
        }
    }
    return result;
}

// 眼睑自上而下覆盖眼球，闭合时使用定稿的闭眼表情。
Frame blink(const Frame& open,const Frame& closed,float amount) {
    if (amount<=0) return open;
    if (amount>=1) return closed;
    Frame result=open;
    for (int y=169;y<232;y++) {
        for (int x=281;x<402;x++) {
            bool side=x<323;
            float dx=(x-(side ? 296.f : 372.f))/(side ? 12.f : 24.f);
            float delta=(y-(side ? 205.f : 202.f))/23;
            float k=ease(1.23f,.95f,dx*dx+delta*delta);
            float edge=178+amount*44+4*(1-dx*dx);
            float cover=ease(edge+1,edge-2,y)*k;
            if (cover<=0) continue;
            int i=y*width+x;
            Color color=rgba(open[i]);
            Color lid=rgba(closed[min(y,201)*width+x]);
            float rim=ease(edge-3,edge,y)*cover;
            for (int c=0;c<3;c++) {
                float value=color[c]+cover*(lid[c]-color[c]);
                result[i][c]=roundf(value*(1-.36f*rim));
            }
        }
    }
    return result;
}

// 只将向外版的眼睑提前一格，手掌、身体和透明轮廓沿用原帧。
void advanceBlink(Frame& frame,const Frame& eyes) {
    for (int y=165;y<234;++y) {
        for (int x=280;x<411;++x) {
            float edge=ease(165,179,y)*ease(234,224,y);
            float mask=ease(316,309,x)+ease(335,347,x)*ease(411,397,x);
            int k=y*width+x;
            Color p=rgba(frame[k]);
            Color eye=rgba(eyes[k]);
            float weight=edge*mask*ease(20,240,eye.w);
            Color mixed=p+(eye-p)*weight;
            mixed.w=p.w;
            frame[k]=__builtin_convertvector(mixed+.5f,Pixel);
        }
    }
}

int main() {
    vector<Frame> idle(6,Frame(width*height));
    ifstream input("1.rgba",ios::binary);
    for (auto& frame:idle) {
        if (!input.read((char*)frame.data(),width*height*4)) return 1;
    }
    constexpr float beats[]={0,.18f,.39f,.61f,.82f,1};
    constexpr int ends[]={1680,2340,3000,3840,4680,6600};
    vector<Frame> poses={idle[0],blink(idle[1],idle[3],.23f),idle[3],
                         blink(idle[1],idle[3],.32f),idle[4],idle[5]};
    ofstream hold("hold.rgba",ios::binary);
    for (const auto& pose:poses) hold.write((char*)pose.data(),width*height*4);
    for (int mode=0;mode<3;mode++) {
        ofstream output("idle-"+to_string(mode)+".rgba",ios::binary);
        for (int i=0;i<6;i++) {
            auto frame=render(poses[i],beats[i],max(0.f,beats[i]-.025f),mode);
            if (i==5) frame=idle[i];
            if (mode==2 && i<4) advanceBlink(frame,poses[i+1]);
            output.write((char*)frame.data(),width*height*4);
        }
    }
    for (int t=0;t<6600;t+=40) {
        int i=upper_bound(begin(ends),end(ends),t)-begin(ends);
        float phase=2*ease(840,3080,t);
        float back=2*ease(900,3140,t);
        float closure=ease(2260,2360,t)*ease(2540,2400,t);
        auto animated=blink(idle[i==2 || i==3 ? 1 : i],idle[3],closure);
        vector<Frame> views;
        for (int mode=0;mode<2;mode++) views.push_back(render(animated,phase,back,mode));
        float early=ease(1600,1700,t)*ease(1880,1740,t);
        auto outward=blink(idle[i==2 || i==3 ? 1 : i],idle[3],early);
        views.push_back(render(outward,phase,back,2));
        for (int y=40;y<832;y++) {
            for (auto& frame:views) fwrite(&frame[y*width+126],sizeof(Pixel),514,stdout);
        }
    }
}
