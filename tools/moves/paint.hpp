#pragma once
#include <CoreGraphics/CoreGraphics.h>
#include <ImageIO/ImageIO.h>
#include <algorithm>
#include <array>
#include <cmath>
#include <filesystem>
#include <iostream>
#include <string>
#include <vector>

namespace fs = std::filesystem;
using namespace std;
struct P {
    double x,y;
    P operator+(P b)const{return {x+b.x,y+b.y};}
    P operator-(P b)const{return {x-b.x,y-b.y};}
    P operator*(double k)const{return {x*k,y*k};}
};
double unit(double x){return clamp(x,0.,1.);}
CGContextRef ctx;
CGImageRef portrait;
CGColorSpaceRef space=CGColorSpaceCreateWithName(kCGColorSpaceSRGB);
void save(){CGContextSaveGState(ctx);}
void restore(){CGContextRestoreGState(ctx);}
void shift(P p){CGContextTranslateCTM(ctx,p.x,p.y);}
void rot(double a){CGContextRotateCTM(ctx,a);}
void scale(double x,double y){CGContextScaleCTM(ctx,x,y);}
void color(int c,double a=1){
    CGContextSetRGBFillColor(ctx,(c>>16)/255.,(c>>8&255)/255.,(c&255)/255.,a);
}
void oval(P p,double w,double h,int c,double a=1){
    color(c,a);CGContextFillEllipseInRect(ctx,CGRectMake(p.x-w,p.y-h,2*w,2*h));
}
void gradient(P p,double radius,int light,int mid,int dark){
    CGFloat components[12],positions[]={0,.67,1};
    int i=0;
    for(int c:{light,mid,dark}){
        for(int k:{16,8,0}) components[i++]=(c>>k&255)/255.;
        components[i++]=1;
    }
    auto g=CGGradientCreateWithColorComponents(space,components,positions,3);
    auto center=CGPointMake(p.x,p.y);
    CGContextDrawRadialGradient(ctx,g,center,0,center,radius,kCGGradientDrawsAfterEndLocation);
    CGGradientRelease(g);
}
constexpr int light=0xffdb79,gold=0xf1b94f,shade=0xb97b29;
void bead(P p,double w,double h,int a=light,int b=gold,int c=shade){
    save();shift(p);scale(w,h);CGContextClipToRect(ctx,CGRectMake(-1,-1,2,2));
    CGContextAddEllipseInRect(ctx,CGRectMake(-1,-1,2,2));CGContextClip(ctx);
    gradient({-.19,-.32},1.32,a,b,c);restore();
}
void brown(P p,double w,double h){bead(p,w,h,0xc39a66,0x977142,0x51391e);}
void move(P a){CGContextMoveToPoint(ctx,a.x,a.y);}
void line(P a){CGContextAddLineToPoint(ctx,a.x,a.y);}
void curve(P a,P b,P d){CGContextAddCurveToPoint(ctx,a.x,a.y,b.x,b.y,d.x,d.y);}
void stroke(P a,P b,double r,int c){
    CGContextSetRGBStrokeColor(ctx,(c>>16)/255.,(c>>8&255)/255.,(c&255)/255.,1);
    CGContextSetLineWidth(ctx,r);CGContextSetLineCap(ctx,kCGLineCapRound);move(a);line(b);CGContextStrokePath(ctx);
}
// 连续外轮廓沿关节弯折，手腕与脚踝逐渐收窄。
void limb(P a,P joint,P b,double ra,double rj,double rb){
    auto normal=[](P v){double l=max(0.01,hypot(v.x,v.y));return P{-v.y/l,v.x/l};};
    P n=normal(joint-a)*-1,m=normal(b-joint)*-1;
    save();
    for(int j=0;j<=40;j++){
    double k=1-j/41.,brightness=sqrt(1-k*k);
    save();shift({-3*(1-k),-9*(1-k)});
    move(a+n*(ra*k));line(joint+n*(rj*k));line(joint+m*(rj*k));line(b+m*(rb*k));
    line(b-m*(rb*k));line(joint-m*(rj*k));line(joint-n*(rj*k));line(a-n*(ra*k));
    CGContextClosePath(ctx);
    for(auto [p,r]:{pair{a,ra*k},pair{joint,rj*k},pair{b,rb*k}})
        CGContextAddEllipseInRect(ctx,CGRectMake(p.x-r,p.y-r,r*2,r*2));
    CGContextSetRGBFillColor(ctx,.69+.30*brightness,.45+.34*brightness,.15+.24*brightness,1);
    CGContextFillPath(ctx);restore();
    }
    restore();
}
void foot(P p,int side,double angle){
    save();shift(p);scale(side,1);rot(angle);
    brown({4,0},27,14);
    for(int i=0;i<3;i++)brown({-14.+18*i,5.+(i==1?1:0)},10.5,10);
    restore();
}
enum Gesture{Fist,Peace,Open,IndexUp};
void palm(P p,int side,Gesture type,double angle=0){
    save();shift(p);scale(side,1);rot(angle);
    if(type==Peace||type==IndexUp){
        stroke({-4,-7},{-11,-31},11,0x815d36);
        stroke({-5,-9},{-12,-30},6,0xb48952);
        if(type==Peace){stroke({4,-7},{14,-30},11,0x805a34);stroke({4,-8},{13,-30},6,0xb78c53);}
    }
    if(type==Open)for(int i=-1;i<=1;i++)brown({i*11.,-12.+3*abs(i)},6,14);
    brown({0,0},17,16);
    if(type!=Open)for(int i=0;i<3;i++)brown({-7.+i*8,-3},5.5,8);
    brown({-12,3},7,9);restore();
}
void torso(double squash,double tilt,int mouth,double expression){
    save();rot(tilt);scale(1,squash);
    save();move({-51,-150});
    curve({-67,-115},{-104,-87},{-98,-23});
    curve({-92,66},{92,66},{98,-23});
    curve({104,-87},{67,-115},{51,-150});
    CGContextClosePath(ctx);CGContextClip(ctx);
    gradient({-23,-79},134,0xffda79,0xf2ba54,0xb57827);
    bead({0,-51},80,70,0xffe7c6,0xeccaa5,0xc4966c);
    restore();
    // 直接使用高清正面原画的脸、眼睛和头顶。
    save();CGContextClipToRect(ctx,CGRectMake(-72,-238,144,90));
    shift({-125,137});scale(1,-1);
    CGContextDrawImage(ctx,CGRectMake(0,0,250,375),portrait);
    restore();
    save();
    move({-48,-157});line({48,-157});line({58,-133});line({-58,-133});CGContextClosePath(ctx);CGContextClip(ctx);
    CGFloat fade[]={.95,.73,.32,0,.95,.73,.32,1,.96,.76,.35,0};
    CGFloat stops[]={0,.39,1};
    auto bridge=CGGradientCreateWithColorComponents(space,fade,stops,3);
    CGContextDrawLinearGradient(ctx,bridge,{0,-157},{0,-133},0);CGGradientRelease(bridge);restore();
    if(mouth){
        P center={0,-179};
        if(mouth==1){
            oval(center,13,13+expression*4,0xb07630);
            oval(center,10,11+expression*4,0x482316);
            oval({0,-172},6,3,0xc76647);
        }else{
            oval(center,20,8+expression*3,0x49201a);
            if(mouth==2||mouth==3){
                double reach=mouth==3?22:8;
                bead({1,-170+reach*.5*expression},10,8+reach*.5*expression,0xffaca0,0xee6a68,0xac3541);
            }else oval({0,-175},11,4,0xdf6458);
        }
    }
    restore();
}
void ball(P p,int r,double angle,bool soccer){
    save();shift(p);rot(angle);
    bead({0,0},r,r,soccer?0xffffff:0xffc263,soccer?0xe7edf0:0xe98030,soccer?0x8997a0:0x973c17);
    if(soccer){
        for(int j=0;j<5;j++){
            color(0x253845);move({0,-r*.16});
            for(int i=0;i<5;i++){double t=1.257*i;line({cos(t)*r*.25,sin(t)*r*.25});}
            CGContextFillPath(ctx);oval({0,-r*.78},r*.22,r*.15,0x253845);rot(1.256637);
        }
    }else{
        stroke({-r*.97,0},{r*.97,0},2,0x663419);stroke({0,-r*.97},{0,r*.97},2,0x663419);
        for(int s:{-1,1}){move({s*r*.65,-r*.7});curve({s*r*.27,-r*.4},{s*r*.27,r*.4},{s*r*.65,r*.7});CGContextStrokePath(ctx);}
    }
    restore();
}
