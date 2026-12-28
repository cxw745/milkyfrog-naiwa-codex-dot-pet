#include <torch/script.h>
#include <ATen/Parallel.h>
#include <fstream>
#include <iostream>
#include <vector>

using namespace std;
constexpr int width = 768;
constexpr int height = 832;
using Pixel = float __attribute__((ext_vector_type(4)));
using Layer = vector<Pixel>;
using Bytes = vector<unsigned char>;

float smooth(float start, float end, float value) {
    float t = clamp((value - start) / (end - start), 0.f, 1.f);
    return t*t*(3-2*t);
}

Layer enlarge(torch::jit::Module& model, const at::Tensor& atlas, int row, int col) {
    // 颜色与透明度分开重建，避免透明区的黑色渗进轮廓。
    auto tile = atlas.narrow(0, row*208, 208).narrow(1, col*192, 192);
    auto rgba = tile.permute({2,0,1}).unsqueeze(0).to(at::kFloat) / 255;
    auto alpha = rgba.narrow(1,3,1);
    auto color = rgba.narrow(1,0,3);
    auto background = at::tensor({0.92f,0.78f,0.51f}).view({1,3,1,1});
    auto rgb = color*alpha + background*(1-alpha);
    auto enlarged = model.forward({rgb.contiguous()}).toTensor();
    auto matte = at::upsample_bicubic2d(alpha,{height,width},false);
    auto original = at::upsample_bicubic2d(rgb,{height,width},false);
    auto detail = (enlarged-original).clamp(-0.18,0.18);
    auto result = original + detail*0.82;
    auto data = at::cat({result,matte},1).squeeze(0).permute({1,2,0}).contiguous();
    Layer layer(width*height);
    memcpy(layer.data(),data.data_ptr<float>(),layer.size()*sizeof(Pixel));
    return layer;
}

Pixel atPoint(const Layer& layer, float x, float y) {
    x = clamp(x,0.f,float(width-2));
    y = clamp(y,0.f,float(height-2));
    int i = int(y)*width + int(x);
    float dx = x-floorf(x);
    float dy = y-floorf(y);
    return (layer[i]*(1-dx)+layer[i+1]*dx)*(1-dy)
         + (layer[i+width]*(1-dx)+layer[i+width+1]*dx)*dy;
}

Pixel pose(const Layer& frame, const Layer& base, const Layer& idle, int row, int col, int u, int v) {
    float x = (u+.5f)/4;
    float y = (v+.5f)/4;
    float shift = 0;
    float lock = 0;
    float alignment = 0;
    float rise = 0;
    float front = smooth(127,65,x);
    if (row==4) {
        // A 的挥手帧按外接框居中，先配准肩膀，再只保留活动手臂。
        constexpr float offsets[] = {0,4.25f,1.5f,3.5f};
        shift = offsets[col];
        lock = max(smooth(74,82,x),smooth(100,115,y));
        alignment = 3.2f*smooth(95,130,y)*front + 1.6f*front;
        rise = -1.25f*smooth(138,80,y);
    }
    if (row==6) {
        alignment = 1.4f-3.4f*front;
        rise = -2.6f*smooth(126,60,y);
    }
    if (row==7) {
        // 摊手时固定背部轮廓和腿，保留肩肘动作及仰头。
        float back = smooth(114,126,x)*smooth(70,93,y);
        lock = max(back,smooth(143,163,y));
        alignment = 1.5f + front*(2.4f+3.8f*smooth(98,133,y));
    }
    if (row==8) {
        // 手指在下巴下左右移动，手腕向肘部逐渐减小位移。
        constexpr float rub[] = {0,1.45f,1.85f,.35f,-1.45f,-1.1f};
        float palm = smooth(60,70,x)*smooth(92,81,x);
        shift = -rub[col]*palm*smooth(68,74,y)*smooth(102,84,y);
        alignment = -front*smooth(129,151,y);
    }
    if (row==5 || row==9) lock = smooth(166,181,y);
    Pixel current = atPoint(frame,u+4*(shift+alignment),v+4*rise);
    Pixel resting = atPoint(base,u+4*alignment,v+4*rise);
    Pixel moving = current*(1-lock)+resting*lock;
    if (row==1 || row==4 || row==6 || row==7 || row==8) {
        float support = smooth(148,158,y);
        return moving*(1-support)+idle[v*width+u]*support;
    }
    return moving;
}

Pixel tint(Pixel p, int row, float x, float y) {
    // 以抱肚手掌的暖棕为参照，仅在手足区域调整暗部，避开嘴、眼和腹部。
    float region = smooth(174,187,y);
    if (row==1 || row==8) region += smooth(102,110,y)*smooth(144,133,y);
    if (row==2 || row==3) region = smooth(175,187,y);
    if (row==4 || row==7) region += smooth(61,70,y)*smooth(133,123,y)*smooth(116,99,x);
    if (row==5) region += smooth(117,129,y)*smooth(166,150,y);
    if (row==6) region += smooth(112,132,y)*smooth(167,150,y);
    if (row==8) region += smooth(70,75,y)*smooth(96,85,y)*smooth(93,83,x);
    if (row==9) region += smooth(88,97,y)*smooth(132,122,y);
    float weight = region*smooth(.78f,.56f,p.x)*smooth(.04f,.21f,p.x);
    float level = .70f*p.y+.30f*.41f;
    Pixel brown = {level*1.32f,level,level*.56f,p.w};
    return p+(brown-p)*(.68f*weight);
}

int main() {
    at::set_num_threads(2);
    at::InferenceMode inference;
    auto model = torch::jit::load("compact.pt");
    auto atlas = at::empty({2288,1536,4},at::kByte);
    if (!ifstream("A.raw",ios::binary).read((char*)atlas.data_ptr(),atlas.numel())) return 1;
    constexpr int counts[] = {0,6,8,8,4,5,8,6,6,6};
    Layer idle = enlarge(model,atlas,0,0);
    for (int row=1; row<=9; ++row) {
        Layer base;
        ofstream stream(to_string(row)+".rgba",ios::binary);
        for (int col=0; col<counts[row]; ++col) {
            Layer frame = enlarge(model,atlas,row-1,col);
            if (col==0) base = frame;
            Bytes bytes(width*height*4);
            for (int v=0; v<height; ++v) {
                for (int u=0; u<width; ++u) {
                    Pixel pixel = pose(frame,base,idle,row,col,u,v);
                    pixel = tint(pixel,row,u*.25f,v*.25f);
                    pixel.w = clamp((pixel.w-.18f)/.64f,0.f,1.f);
                    if (pixel.w==0) continue;
                    for (int c=0; c<4; ++c) {
                        bytes[(v*width+u)*4+c] = roundf(255*clamp(pixel[c],0.f,1.f));
                    }
                }
            }
            stream.write((char*)bytes.data(),bytes.size());
        }
        cout << row << endl;
    }
}
