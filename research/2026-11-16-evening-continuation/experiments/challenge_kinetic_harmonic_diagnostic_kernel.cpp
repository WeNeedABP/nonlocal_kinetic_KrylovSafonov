#include <cmath>
#include <cstdint>
#include <algorithm>
extern "C" {
void residual_policy(const double* f, const double* rp, const double* rm,
                     uint8_t* p, int nv, int nx, int nm) {
  #pragma omp parallel for
  for (int j=0; j<nv; ++j) {
    for (int m=1; m<=nm; ++m) {
      const double ap=rp[(m-1)*nv+j], am=rm[(m-1)*nv+j];
      const double* row=f+j*nx;
      const double* fp=(j+m<nv)?f+(j+m)*nx:nullptr;
      const double* fm=(j-m>=0)?f+(j-m)*nx:nullptr;
      uint8_t* pp=p+((m-1)*nv+j)*nx;
      for(int x=0;x<nx;++x) {
        const double d=ap*((fp?fp[x]:0.)-row[x])
                      +am*((fm?fm[x]:0.)-row[x]);
        pp[x]=(row[x]*d>0.0);
      }
    }
  }
}
void residual_apply(const double* f, const double* rp, const double* rm,
                    const double* w, const uint8_t* p, double* out,
                    int nv, int nx, int nm, double contrast, int adjoint) {
  #pragma omp parallel for
  for(int j=0;j<nv;++j) {
    double* oo=out+j*nx;
    for(int x=0;x<nx;++x)oo[x]=0.;
    for(int m=1;m<=nm;++m) {
      const double fac=contrast*w[m-1];
      const double ap=rp[(m-1)*nv+j], am=rm[(m-1)*nv+j];
      const double* fj=f+j*nx;
      const uint8_t* pj=p+((m-1)*nv+j)*nx;
      const double* fp=(j+m<nv)?f+(j+m)*nx:nullptr;
      const double* fm=(j-m>=0)?f+(j-m)*nx:nullptr;
      if(!adjoint) {
        for(int x=0;x<nx;++x)if(pj[x])
          oo[x]+=fac*(ap*((fp?fp[x]:0.)-fj[x])
                       +am*((fm?fm[x]:0.)-fj[x]));
      } else {
        const uint8_t* pp=(j+m<nv)?p+((m-1)*nv+j+m)*nx:nullptr;
        const uint8_t* pm=(j-m>=0)?p+((m-1)*nv+j-m)*nx:nullptr;
        const double inp=(j+m<nv)?rm[(m-1)*nv+j+m]:0.;
        const double inm=(j-m>=0)?rp[(m-1)*nv+j-m]:0.;
        for(int x=0;x<nx;++x) {
          double a= -double(pj[x])*(ap+am)*fj[x];
          if(pp && pp[x])a+=inp*fp[x];
          if(pm && pm[x])a+=inm*fm[x];
          oo[x]+=fac*a;
        }
      }
    }
  }
}
}
