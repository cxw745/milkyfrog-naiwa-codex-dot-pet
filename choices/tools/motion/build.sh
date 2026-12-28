set -eu
torch_dir=$(python3 -c 'import torch,os; print(os.path.dirname(torch.__file__))')
clang++ -std=c++17 -O2 -I"$torch_dir/include" -I"$torch_dir/include/torch/csrc/api/include" \
  -L"$torch_dir/lib" -Wl,-rpath,"$torch_dir/lib" -ltorch -ltorch_cpu -lc10 animate.cpp -o animate
