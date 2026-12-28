#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>

using namespace std;
using Color = float __attribute__((ext_vector_type(4)));
using Point = float __attribute__((ext_vector_type(2)));
constexpr float pi=3.14159265f;

float ease(float a,float b,float x){
    float u=clamp((x-a)/(b-a),0.f,1.f);
    return u*u*(3-2*u);
}
float pulse(float phase){
    return .5f-.5f*cosf(phase*2*pi);
}
struct Pivot{
    Point anchor;
    float c,s;
    Pivot(float x,float y,float angle):anchor{x,y},c(cosf(angle)),s(sinf(angle)){}
    Point motion(Point p)const{
        Point d=p-anchor;
        return Point{c*d.x+s*d.y,-s*d.x+c*d.y}-d;
    }
};
struct Layer{
    int w,h;
    vector<Color> data;
    Layer(int id,int width=1024,int height=1536):w(width),h(height),data(w*h){
        char filename[64];
        snprintf(filename,sizeof(filename),"source/%02d.rgba",id);
        auto file=fopen(filename,"rb");
        if(!file)abort();
        vector<unsigned char> bytes(w*h*4);
        if(fread(bytes.data(),1,bytes.size(),file)!=bytes.size())abort();
        fclose(file);
        for(int i=0;i<w*h;i++){
            float alpha=clamp((bytes[4*i+3]-2.f)/250.f,0.f,1.f);
            data[i]=Color{float(bytes[4*i]),float(bytes[4*i+1]),float(bytes[4*i+2]),255.f}*alpha;
        }
    }
    Color at(float x,float y)const{
        if(x<0||y<0||x>=w-1||y>=h-1)return Color{};
        int ix=x,iy=y;
        const Color* p=data.data()+iy*w+ix;
        float dx=x-ix,dy=y-iy;
        return (p[0]*(1-dx)+p[1]*dx)*(1-dy)+(p[w]*(1-dx)+p[w+1]*dx)*dy;
    }
};
Color over(Color foreground,Color background){
    return foreground+background*(1-foreground.w/255.f);
}

// 眼睑沿原图的两条眼缝分别闭合，保留已绘制的眼周和高光。
Color eyes(const Layer& still,const Layer& shut,Point p,float closure){
    Color open=still.at(p.x,p.y);
    if(closure<=0||p.y>193||p.y<54||p.x>520||p.x<262)return open;
    bool far=p.x<349;
    float x=far?294:440;
    float y=far?144:129;
    float dx=(p.x-x)/(far?25:54);
    float center=y+4-11*dx*dx-(far?6*dx:0);
    float cover=ease((1-closure)*60-3,(1-closure)*60+1,abs(p.y-center));
    float zone=ease(1.36f,1.03f,abs(dx))*ease(65,52,abs(p.y-y));
    Color lid=shut.at(p.x-(far?4:0),p.y);
    float weight=zone*cover;
    return open*(1-weight)+lid*weight;
}

// 手、头、肩和腰各有转轴。脚底权重固定为零。
float beat(int row,int f){
    // 对应客户端每一格的发力程度，保留两次俯笑不同的回弹。
    constexpr float amplitudes[9][8]={
        {0,.64f,1,.72f,.16f,.06f},
        {},{},
        {0,1,.22f,.87f},
        {0,.8f,.42f,1,.2f},
        {0,.05f,.18f,.43f,.70f,.95f,1,.78f},
        {0,.10f,.89f,1,.21f,.07f},
        {},
        {0,.70f,.14f,.27f,1,.73f}
    };
    return amplitudes[row-1][f];
}
struct Performance{
    int row;
    float t,breath,amount,closure;
    Pivot wrist,neck,spine,arm;
    Performance(int index,int f,int count):
        row(index),t(float(f)/count),breath(pulse(t)),
        amount(beat(index,f)),
        closure((index==1||index==8)&&f==3?1.f:0.f),
        wrist(165,456,.11f-.56f*amount),
        neck(491,377,index==6?-.075f*amount:index==9?.14f*amount:index==7?-.075f*(1-amount):0),
        spine(540,1060,index==5?-.102f*amount:index==9?.042f*amount:0),
        arm(679,636,-.12f*(1-amount)){}
    Color render(const Layer& sprite,const Layer& closed,int x,int y)const{
        Point p{float(x),float(y)};
        float chest=ease(1300,410,y);
        float rib=ease(160,680,y)*ease(1290,815,y);
        float air=row==1?13*amount:0;
        Point q=p+Point{(505-x)*.0016f*air*rib,air*chest};
        if(row==4){
            // 手掌保持原尺寸，腕关节领动，肘部延迟跟随。
            float hand=ease(572,412,p.y)*ease(285,237,p.x)*ease(206,254,p.y);
            q+=wrist.motion(p)*hand;
            q.x-=19*amount*ease(598,445,y)*ease(273,226,x);
            q.x-=25*amount*chest*ease(275,392,x);
        }
        if(row==5||row==9){
            q+=spine.motion(p)*ease(1370,640,y);
            q.y+=(row==5?-77.f-100*amount:39.f*amount-26.f)*ease(1360,609,y);
            if(row==5)q.x-=59*ease(1280,621,y);
            q+=neck.motion(p)*ease(620,294,y);
        }
        if(row==6){
            q+=neck.motion(p)*ease(520,300,y);
            q.y-=34*amount*chest;
            q.x+=8*amount*ease(1130,760,y);
        }
        if(row==7){
            float lower=1-amount;
            q+=neck.motion(p)*ease(320,160,y);
            float right=ease(318,483,x)*ease(935,601,y)*ease(235,441,y)*ease(826,717,x);
            float left=ease(307,221,x)*ease(705,505,y);
            q+=arm.motion(p)*right;
            q.y-=lower*(80*left+51*right+26*chest);
            q.x-=lower*15*left;
        }
        return eyes(sprite,closed,q,closure);
    }
};

// 每条前肢独立运动。肩部带动肘部，腕部前摆时抬离地面，支撑期维持掌底高度。
float contour(float y,const array<float,13>& values){
    float pos=clamp((y-475)/25,0.f,11.9999f);
    int i=pos;
    return values[i]+(values[i+1]-values[i])*(pos-i);
}
Color foreleg(const Layer& sprite,float x,float y,float phase,bool far){
    float tuck=pulse(phase);
    float lift=powf(max(0.f,-sinf(2*pi*phase)),2);
    float rise=lift*58;
    float wy=ease(487,843,y+rise);
    float sy=y+rise*wy;
    float wrist=ease(700,852,sy);
    float joint=ease(442,775,sy);
    float reach=tuck*(152*joint+172*wrist);
    float sx=x+reach;
    float spread=1-.13f*tuck*ease(572,722,sy)*(1-ease(760,843,sy));
    sx=1060+(sx-1060)/spread;
    if(sy<452||sy>930||sx<800||sx>1490)return Color{};
    float a=contour(sy,{905,890,876,867,861,861,864,873,883,897,914,936,965});
    float b=contour(sy,{1025,1044,1060,1071,1083,1095,1108,1125,1130,1148,1171,1196,1226});
    if(sy>775){
        a=contour(sy-300,{970,1000,1030,1069,1116,1173,1250,1350,1400,1440,1480,1481,1481});
        b=1226+1.65f*(sy-775)+110*ease(812,852,sy);
    }
    a+=ease(695,751,sy)*ease(805,765,sy)*10;
    b-=ease(474,580,sy)*ease(706,630,sy)*16;
    float edge=ease(779,655,sy);
    float mask=ease(a-2-12*edge,a+2+8*edge,sx)*ease(b+4+10*edge,b-3-9*edge,sx);
    mask=mask+(1-mask)*ease(777,823,sy)*ease(1110,1180,sx);
    mask*=ease(457,552,sy);
    Color c=sprite.at(sx,sy)*mask;
    if(far)c*=Color{.83f,.79f,.75f,1};
    return c;
}

Color crawl(const Layer& sprite,int row,int frame,int x,int y){
    constexpr float phases[]={0,.22f,.48f,.74f,.95f,1.20f,1.51f,1.80f};
    float phase=phases[frame];
    float px=row==2?x:1535-x;
    float py=y;
    float bob=6*pulse(2*phase);
    float bodyY=py+bob*ease(905,475,py);
    float bodyX=px+13*sinf(2*pi*phase)*ease(1184,654,px)*ease(900,308,py);
    // 膝关节绕髋前收，脚跟与对侧前掌错相。
    float hind=ease(657,375,px)*ease(519,808,py);
    bodyX+=hind*(35*sinf(2*pi*phase+.55f)+13*sinf(frame*pi/4));
    bodyY+=hind*12*max(0.f,cosf(2*pi*phase));
    Point p{bodyX,bodyY};
    Pivot head(1045,404,.031f*sinf(4*pi*phase));
    p+=head.motion(p)*ease(907,1197,px)*ease(576,336,py);
    Color torso=sprite.at(p.x,p.y);
    if(px<575)return torso;
    // 前肢移开后，沿腹部和胸部的连续轮廓补出被遮挡的一小段交界。
    if(p.y>495 && p.x>827){
        float sy=p.y;
        float boundary=1165-(sy-600)*.681f-.0025f*powf(max(0.f,sy-618),2);
        float w=ease(496,608,sy)*ease(810,861,p.x);
        float blend=ease(805,555,sy);
        float sideX=822-(p.x-840)*.25f;
        Color belly=sprite.at(sideX,sy);
        Color chest=sprite.at(862+(p.x-862)*.64f,min(sy,513.f));
        Color base=belly*(1-blend)+chest*blend;
        base*=ease(boundary+1,boundary-1,p.x);
        if(sy<642)base*=torso.w/255;
        torso=torso*(1-w)+base*w;
        if(sy>743 && p.x>865)torso*=ease(boundary+3,boundary-2,p.x);
        if(sy>845 && p.x>841)torso*=ease(875,842,sy);
    }
    Color back=foreleg(sprite,px+34+24*cosf(frame*pi/4),py+21,phase+.5f,true);
    Color front=foreleg(sprite,px,py,phase,false);
    return over(front,over(torso,back));
}

int main(int argc,char** argv){
    if(argc!=4)return 1;
    int row=atoi(argv[1]),count=atoi(argv[2]),sample=atoi(argv[3]);
    constexpr int lengths[]={6,8,8,4,5,8,6,6,6};
    if(row<1||row>9||count!=lengths[row-1])return 1;
    int sources[]={1,5,5,10,8,9,11,7,12};
    bool moving=row==2||row==3;
    int width=moving?1536:1024,height=moving?1024:1536;
    Layer sprite(sources[row-1],width,height);
    Layer closed(13);
    vector<unsigned char> rgba(width*height*4);
    for(int frame=0;frame<count;frame++){
        if(sample>=0&&sample!=frame)continue;
        Performance action(row,frame,count);
        for(int y=0;y<height;y++)for(int x=0;x<width;x++){
            Color c=moving?crawl(sprite,row,frame,x,y):action.render(sprite,closed,x,y);
            int i=(y*width+x)*4;
            float factor=c.w>1?255/c.w:0;
            for(int j=0;j<3;j++)rgba[i+j]=clamp(c[j]*factor+.5f,0.f,255.f);
            rgba[i+3]=clamp(c.w+.5f,0.f,255.f);
        }
        if(fwrite(rgba.data(),1,rgba.size(),stdout)!=rgba.size())return 2;
    }
}
