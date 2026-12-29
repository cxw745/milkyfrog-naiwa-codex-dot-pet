#pragma once
#include "paint.hpp"

// 屏幕坐标的原点在骨盆中间。双手、双脚、手肘和膝盖各自有运动轨迹。
struct Pose {
    P root{192,268};
    P elbow[2]={{-92,-55},{92,-55}};
    P hand[2]={{-47,-34},{47,-34}};
    P knee[2]={{-48,62},{48,62}};
    P ankle[2]={{-45,118},{45,118}};
    Gesture fingers[2]={Fist,Fist};
    double wrist[2]={-.6,-.6},toe[2]={0,0};
    double tilt=0,height=1;
    int mouth=0;
    bool forward[2]={false,false};
};
void character(Pose p,double amount){
    save();shift(p.root);
    auto leg=[&](int i){
        int d=i?1:-1;
        limb({48.*d,0},p.knee[i],p.ankle[i],37,30,18);
        foot(p.ankle[i],d,p.toe[i]);
    };
    if(p.mouth==3){
        // 抬腿在外侧，头从肩膀前方探下，舌尖贴向侧臀。
        bead({-9,-57},96,103);
        bead({-3,-45},73,79,0xffe2bd,0xeac499,0xc19468);
        limb({-52,-100},{-103,-48},{-128,31},23,21,15);
        palm({-129,33},-1,Open,1.55);
        leg(0);leg(1);
        limb({25,-102},{72,-94},{108,-145},21,19,14);
        palm({108,-145},1,Fist);
        bead({49,-22},47,45);
        save();shift({15+14*amount,-120+31*amount});rot(-.28);
        bead({0,0},52,53);
        save();CGContextAddEllipseInRect(ctx,CGRectMake(-52,-51,104,102));CGContextClip(ctx);
        shift({-125,327});scale(1,-1);
        CGContextDrawImage(ctx,CGRectMake(0,0,250,375),portrait);restore();
        oval({0,19},16,7,0x542413);
        bead({0,31+6*amount},9,14+6*amount,0xffaa92,0xee6b6b,0xbe4141);restore();
        restore();return;
    }
    for(int i:{0,1})if(!p.forward[i])leg(i);
    torso(p.height,p.tilt,p.mouth,amount);
    for(int i:{0,1})if(p.forward[i])leg(i);
    for(int i:{0,1}){
        int d=i?1:-1;
        P shoulder={57.*d+100*sin(p.tilt),-100*p.height+53*d*sin(p.tilt)};
        limb(shoulder,p.elbow[i],p.hand[i],19,21,14);
        palm(p.hand[i],d,p.fingers[i],p.wrist[i]);
    }
    restore();
}
void render(int id,double phase){
    double t=phase*2*M_PI, s=sin(t),c=cos(t),u=.5-.5*c,b=sin(2*t),pulse=s*s;
    Pose p;
    auto bend=[&](double dy){
        p.root.y+=dy;
        for(int i:{0,1}){p.ankle[i].y-=dy;p.knee[i].y-=dy*.48;}
    };
    auto raise=[&](int i,P target,Gesture gesture=Open){
        int d=i?1:-1;
        p.hand[i]=target;p.elbow[i]={d*101.+target.x*.12,(-85+target.y)*.5};
        p.fingers[i]=gesture;p.wrist[i]=0;
    };
    auto spread=[&](){
        for(int i:{0,1}){
            int d=i?1:-1;
            p.ankle[i].x=95.*d;p.knee[i].x=(90+10*u)*d;
        }
    };
    switch(id){
    case 0: // M 字蹲与双手比耶
        bend(42+30*u);spread();p.mouth=2;
        for(int i:{0,1}){
            int d=i?1:-1;p.knee[i]={d*113.,-27-25*u};p.forward[i]=true;
            p.ankle[i].x=72*d;
            raise(i,{d*(105-28*u),-198-46*u},Peace);
            p.elbow[i]={d*116.,-132-22*u};
            p.wrist[i]=.3-.46*u;
        }break;
    case 1: // 惊讶
        p.mouth=1;bend(15*u);p.height=.96+.055*u;
        for(int i:{0,1}){
            int d=i?1:-1;raise(i,{d*(89-46*u),-142-90*u});
            p.wrist[i]=-.24-.57*u;
        }break;
    case 2: // 猫咪梳洗
        p.root={183,338};p.mouth=3;
        p.forward[1]=true;p.forward[0]=true;
        p.knee[1]={112,-76};p.ankle[1]={120+6*s,-235-9*s};p.toe[1]=-1.15;
        p.knee[0]={-85,23};p.ankle[0]={-12,39};
        break;
    case 3: // 单脚跳
        p.root.y-=24*u;p.tilt=-.17+.06*s;
        p.ankle[1]={139,-36-79*u};p.knee[1]={94,-14-41*u};p.toe[1]=-.92;
        p.forward[1]=true;raise(0,{-140,-126-32*u});raise(1,{91,-161-14*s});break;
    case 4: // 三重舞影
        p.tilt=.23*s;p.root.x+=22*s;bend(14*pulse);
        for(int i:{0,1}){
            int d=i?1:-1;raise(i,{d*66.+63*c,-112+66*s*d},IndexUp);
            p.elbow[i]={d*101.+32*c,-78+37*s*d};p.wrist[i]=d*.94*c;
        }
        for(int d:{-1,1}){
            save();shift({192.+d*98,387});scale(.64,.64);shift({-192,-387});
            CGContextSetAlpha(ctx,.42);CGContextBeginTransparencyLayer(ctx,nullptr);
            auto echo=p;echo.tilt=-p.tilt;character(echo,u);CGContextEndTransparencyLayer(ctx);restore();
        }break;
    case 5: // 胯下运球
        bend(40+12*pulse);spread();p.tilt=-.16*c;
        for(int i:{0,1}){
            int d=i?1:-1;double down=(1+c*d)*.5;
            p.hand[i]={d*(69+60*down),-82+56*down};p.elbow[i]={d*107.,-71};p.fingers[i]=Open;p.wrist[i]=2.7;
        }break;
    case 6: // 肩靠
        bend(23+12*s);spread();p.tilt=.08-.43*pulse;p.root.x-=28*pulse;
        p.elbow[0]={-104-20*pulse,-80-33*pulse};p.hand[0]={-44,-86};
        p.elbow[1]={87,-33};p.hand[1]={29,-9};break;
    case 24: // 足球
        p.tilt=-.16*u;p.forward[1]=true;
        p.knee[1]={56+39*u,54-78*u};p.ankle[1]={56+84*u,118-151*u};p.toe[1]=-.92*u;
        raise(0,{-123,-61-66*u});raise(1,{111,-101+54*u});break;
    case 8: // 狗熊哆嗦毛
        bend(12+7*b);p.tilt=.12*sin(3*t);
        for(int i:{0,1}){
            int d=i?1:-1;
            double lift=max(0.,s*d);
            p.ankle[i].x=d*(27+103*lift);p.ankle[i].y-=49*lift;
            p.knee[i]={d*(39+49*lift),59-32*lift};
            raise(i,{d*(101+38*pulse),-12-168*pulse+14*d*sin(3*t)},Open);
            p.wrist[i]=1.83-pulse*1.12;
            p.elbow[i]={d*(88+13*pulse),-55-82*pulse+12*d*b};
        }break;
    case 9: // 闪身步
        bend(4+33*pulse);p.root.x+=34*s;p.tilt=.26*s;
        for(int i:{0,1}){
            int d=i?1:-1;
            p.ankle[i].x=d*(24+58*pulse)-34*s;p.knee[i].x=d*(37+34*pulse)-11*s;
            p.ankle[i].y-=19*max(0.,d*b);
            raise(i,{d*(94-42*pulse)+32*s,-7-126*pulse-29*d*s},Open);
            p.wrist[i]=2.8*(1-pulse);p.elbow[i].x+=19*s;
        }break;
    case 10: // 交叉抱臂蹲踢
        bend(68+9*pulse);p.height=.91;
        for(int i:{0,1}){
            int d=i?1:-1;double kick=max(0.,s*d);
            p.knee[i]={d*(84+20*kick),-35+20*kick};p.forward[i]=true;
            p.ankle[i]={d*(47+97*kick),118-(p.root.y-268)-78*kick};p.toe[i]=-.87*kick;
            p.hand[i]={-d*47.,-87.-11*d};p.elbow[i]={d*90.,-59.-10*d};
        }break;
    case 11: // 摇头晃脑
        p.tilt=.23*s;bend(16*pulse);p.mouth=4;
        for(int i:{0,1}){
            int d=i?1:-1;double high=(1+d*s)*.5;
            p.hand[i]={d*99.,-12-154*high};p.elbow[i]={d*107.,-62-58*high};
            p.ankle[i].x+=d*29*(1-high);p.ankle[i].y-=24*(1-high);
        }break;
    case 12: // 热饮
        for(int i:{0,1}){int d=i?1:-1;p.hand[i]={d*34.,-71-77*u};p.elbow[i]={d*96.,-49-42*u};}
        break;
    case 13: // 看表
        p.tilt=-.14*u;p.height=1-.09*u;
        p.hand[0]={-20,-60-30*u};p.hand[1]={-11,-130+20*u};p.fingers[1]=IndexUp;p.wrist[1]=-2.9;
        p.elbow[1]={80,-86};break;
    case 14: // 伸懒腰
        p.tilt=.13*s;p.mouth=1;
        for(int i:{0,1}){int d=i?1:-1;raise(i,{d*(140-82*u)+18*s,-90-144*u});p.wrist[i]=.75*(1-u);}
        break;
    case 15: // 键盘
        bend(15+3*b);
        for(int i:{0,1}){int d=i?1:-1;p.hand[i]={d*44.+9*s,-36+10*d*b};p.wrist[i]=3;p.fingers[i]=Open;}
        break;
    case 16: // 摸鱼看手机
        p.height=1-.08*u;
        p.hand[0]={-29,-82};p.hand[1]={23,-92+16*b};p.fingers[1]=IndexUp;p.wrist[1]=-.54;break;
    case 17: // 鼓掌
        p.mouth=4;
        for(int i:{0,1}){int d=i?1:-1;raise(i,{d*(14+48*u),-86-11*u},Open);p.elbow[i]={d*92.,-52};}
        break;
    case 18: // 爱心
        p.tilt=.045*s;p.mouth=4;
        for(int i:{0,1}){int d=i?1:-1;p.hand[i]={d*(17+13*u),-86-7*u};p.wrist[i]=-.75;}
        break;
    case 19: // 偷看
        for(int i:{0,1}){int d=i?1:-1;raise(i,{d*(25+36*u),-197+23*u});}
        break;
    case 20: // 指向天空
        p.tilt=.1*s;raise(1,{103+19*s,-208+9*c},IndexUp);p.wrist[1]=.23+s*.32;
        p.hand[0]={-76,-29};p.elbow[0]={-117,-58};break;
    case 21: // 原地滑步
        bend(14+7*b);p.tilt=-.13;
        for(int i:{0,1}){
            int d=i?1:-1;double lift=max(0.,c*d);
            p.ankle[i].x=d*(61+32*s);p.ankle[i].y-=21*lift;
            p.knee[i].x=d*(63+26*s);p.toe[i]=.5*lift;
            p.hand[i]={d*92.+26*s,-12+35*d*c};p.elbow[i]={d*103.,-64};
        }break;
    case 22: // 信号接收
        bend(19+13*pulse);p.tilt=.14*s;
        for(int i:{0,1}){int d=i?1:-1;raise(i,{d*(99+23*c),-159+53*d*s},IndexUp);p.wrist[i]=d*s;}
        break;
    case 23: // 举白旗
        p.height=.95-.12*u;raise(0,{-88+9*s,-113+18*u},Fist);
        p.hand[1]={82,7};break;
    case 7: // 浪子踢球，双腿轮换，异侧甩臂
        bend(10-11*pulse);p.tilt=-.13*s;
        for(int i:{0,1}){
            int d=i?1:-1;double f=max(0.,d*s);
            p.forward[i]=f>.01;
            p.knee[i]={d*(18+52*f),51-69*f};
            p.ankle[i].x=d*(-22+51*pulse+94*f);p.ankle[i].y-=120*f+max(0.,d*c)*20;p.toe[i]=-.84*f;
            raise(i,{d*(149-23*pulse),-86+45*d*s},Open);
            p.wrist[i]=1.5+.48*d*s;
        }break;
    case 25: // 耳机
        p.tilt=.16*s;bend(11*pulse);
        for(int i:{0,1}){int d=i?1:-1;raise(i,{d*62.+29*s,-180+9*d*s},Fist);}
        break;
    case 26: // 打盹
        p.height=1-.16*u;p.tilt=.12*u;
        p.hand[0]={-18,-35};p.hand[1]={15,-36};break;
    case 27: // 敬礼
        raise(1,{59+18*u,-216+34*u},Open);p.wrist[1]=-1.21;
        p.elbow[1]={126,-146+29*u};p.hand[0]={-92,1};break;
    }
    if(id==15){
        bead({192,295},122,33,0x778b90,0x42535d,0x1c2732);
    }
    character(p,u);shift(p.root);
    if(id==5)ball({133*c,11+51*(1-abs(c))},25,t*2,false);
    if(id==24)ball({95+56*u,101-186*u},24,t,true);
    if(id==25){
        for(int i:{0,1}){
            P ear=p.hand[i];bead(ear,13,21,0x87aba3,0x355555,0x102325);
            oval(ear,6,11,0x85e4bd);
        }
    }
    if(id==26){
        rot(p.tilt);scale(1,p.height);
        for(int d:{-1,1}){
            P eye={d*25.,-201};
            oval(eye,13,12,0xf4bf56,unit(3*u));
            if(u>.31)stroke(eye-P{9,0},eye+P{9,0},3,0x69401e);
        }
    }
    if(id==12){
        double y=-66-77*u;
        bead({0,y},30,32,0xdef7ed,0x74c2ac,0x287568);
        oval({0,y-22},30,10,0xe9ffef);oval({0,y-22},25,7,0x673d22);
        for(int j:{-1,1})oval({10.*j+5*s,y-44-6*j*c},3,10,0xffffff,.72);
    }
    if(id==13){brown({-41,-59-30*u},16,17);oval({-41,-59-30*u},12,12,0xfff5db);stroke({-41,-59-30*u},{-41+9*s,-59-30*u-9*c},3,0x294735);}
    if(id==15){
        color(0x364556);CGContextFillRect(ctx,CGRectMake(-112,-10,224,43));
        for(int i=-5;i<=5;i++)for(int j=0;j<2;j++){
            color((i==round(s*4)&&j==0)?0xffbd50:0xb3c3d0);CGContextFillRect(ctx,CGRectMake(i*19-8,-6+j*19,16,14));
        }
    }
    if(id==16){color(0x244350);CGContextFillRect(ctx,CGRectMake(-25,-142,46,77));oval({-14,-132},6,6,0x9ad7dd);brown({20,-94+15*b},7,11);}
    if(id==18){
        shift({0,-111-35*u});scale(.61+.4*u,.61+.4*u);move({0,21});
        curve({-69,-20},{-19,-51},{0,-27});curve({19,-51},{69,-20},{0,21});color(0xe84756);CGContextFillPath(ctx);oval({-19,-25},6,4,0xffbba6);
    }
    if(id==23){
        shift(p.hand[0]);rot(.18*s);scale(-.76,1);stroke({0,20},{0,-114},5,0x70512d);
        move({1,-111});curve({27,-121+10*s},{54,-99},{88,-108+13*c});line({88,-53+13*c});
        curve({54,-44},{27,-66+10*s},{1,-56});CGContextClosePath(ctx);
        color(0xf8fbff);CGContextSetRGBStrokeColor(ctx,.52,.6,.65,1);CGContextSetLineWidth(ctx,2);CGContextDrawPath(ctx,kCGPathFillStroke);
    }
}
