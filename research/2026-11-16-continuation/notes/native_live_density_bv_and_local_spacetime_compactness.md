# Explicit live-density kernels give uniform BV bounds and local compactness

Date: 2026-11-16 UTC. Author: `/root/native_current`.
Identifier: **LBV**, version 1.
Status: auxiliary live-density estimate; independent audit requested.
Scope: d=1, fixed OAH shear profile and horizon, all finite physical
cutoffs and native stages. The true exit trace remains uncontrolled.

## 1. Density from the auxiliary parameters alone

Fix r<B and put L=B-r. Let N_i^r be the finite measure of original
g_*-ground paths from all literal color-i sources born before r.
It includes the source mass and the probability of the original
path, before auxiliary shear or anchor weights. Its total mass is
bounded by the original total source mass S, uniformly in r, the
physical cutoff and the native index. Write (x,v) for the path's
current physical state.

The exact source-prefix weight is

    W_r^e = g_*(v+e)/g_*(v) C_r(e),
    C^(-1)<=C_r(e)<=C,
    |partial_e C_r(e)|<=C C_r(e).                 (LBV1)

The constants are uniform in the same parameters. These are the
GPC/OAH parameter bounds; no derivative of the physical coefficient
or path with respect to its starting point is used.

For OAH's pi(e)=e^2 chi(e)1_(e>0) and anchor weight B-T, set
xi=(T-r)e. At a fixed original path the live observed density is
obtained from (e,xi) by the affine map

    (e,xi) -> (y,z)=(x-xi,v+e),

whose Jacobian has absolute value one. Thus its exact kernel is

    K_(r,path)(y,z)
      =chi(e)W_r^e (Le-xi)_+ 1_(xi>0),
    e=z-v,  xi=x-y.                              (LBV2)

In particular it automatically vanishes unless e>0 and 0<xi<Le.
The live color densities are

    g_i(r,y,z)=int K_(r,path)(y,z) dN_i^r(path).    (LBV3)

This argument does not require that the original physical law have
a Lebesgue density. It applies to any finite path mixture with the
displayed prefix representation. Here it is used only where the
finite-cutoff exact representation is already established. It does
not independently construct an infinite-activity physical law.

For k=0,1,2, the weights e^k chi(e)1_(e>0) are dominated by a fixed
positive stable density: the tail exponent p>3+sigma in OAH2 is
more than sufficient, and the weights are bounded on compact sets.
The Student convolution bound and LBV1 give

    sup_(v,path,r) int_0^infinity e^k chi(e)W_r^e de <= C.
                                                               (LBV4)

## 2. Uniform velocity Sobolev and spatial BV bounds

The mass of one kernel is

    int K dy dz = (L^2/2) int e^2 chi(e)W_r^e de <= C L^2.
                                                               (LBV5)

The factor chi W has bounded relative first derivative. At fixed
xi>0 the continuous hinge has no delta mass in its first derivative,
so its velocity derivative is the ordinary integrable function

    partial_z K
      =(chi W)'(e)(Le-xi)_+ 1_(xi>0)
             +L chi(e)W(e)1_(0<xi<Le).

Integrating its absolute value gives

    ||partial_z K||_1
      <=C L^2 int e^2 chi W + L^2 int e chi W
      <=C L^2.                                  (LBV6)

The spatial derivative is a finite signed measure. For fixed e>0,
the kernel rises linearly on x-Le<y<x and drops to zero at y=x.
Consequently

    D_y K
      =chi(e)W(e)1_(x-Le<y<x)dy dz
             -Le chi(e)W(e)delta_x(dy)dz,

    |D_yK|(R^2)=2L int e chi(e)W(e)de <=C L.      (LBV7)

There is no lower-edge delta mass because the hinge is zero there.
The upper-edge measure in LBV7 is retained. It is precisely why
this statement is BV in y, without claiming a uniform L1 spatial
derivative for a limiting physical path mixture.

Mixing these kernels against N_i^r, and using distributional Fubini,
proves

    ||g_i(r)||_1 + ||partial_z g_i(r)||_1
                      <=C L^2 S,
    |D_y g_i(r)|(R^2)<=C L S.                    (LBV8)

Thus each observed live density belongs to W_z^(1,1) and BV_y,
with constants independent of the physical cutoff and native
coefficient derivatives. In particular, for phase translations h,

    ||g_i(r,.-h)-g_i(r,.)||_1 <=C S(L+L^2)|h|.   (LBV9)

These are estimates on the auxiliary LIVE density, whose spatial
smoothing comes from integrating positive true-anchor ages. They
are not estimates on the zero-age exit density.

## 3. Uniform weak time variation

The exact observed forward equation has common transport
z partial_y, the actual physical collision current, literal births,
and true-anchor exits. For a compactly supported C2 test phi(y,z),
pair original-even marks before estimating the collision. At an
original state with actual frozen row a(w), the small-mark pair is

    (1/2) a(w) { g_*(z+w)/g_*(z)[phi(y,z+w)-phi(y,z)]
                +g_*(z-w)/g_*(z)[phi(y,z-w)-phi(y,z)] }.

Bounded relative first two derivatives of g_* and Taylor's formula
bound its absolute value by C||phi||_(C2)|w|^2 for |w|<=1.
For |w|>1, the uniform Student-convolution bound on the natural
large-mark rate gives the corresponding integrated bound
C||phi||_infinity. Therefore

    |A_actual phi|<=C||phi||_(C2)                 (LBV10)

uniformly at every latent state, in the cutoff and in the native
index. Only original increment evenness is used for the small
marks. Transport obeys the analogous bound with a constant depending
on the compact velocity support of the test.

Let K be a compact phase set and K' a fixed compact neighborhood.
The total live mass has a uniform bound; integrated birth and exit
masses also have uniform bounds. The weak forward equation therefore
gives a nonnegative time measure F_K of uniformly bounded total mass
such that, for every phi supported in K',

    |<g_i(t+h)-g_i(t),phi>|
      <=||phi||_(C2) F_K((t,t+h])                 (LBV11)

for almost every pair of times. Equivalently the time derivative
has bounded variation in the local dual of C2 tests. One may first
use the established finite-rate L1 representatives to write this
identity and then bound its right side by the uniform estimate
above. No velocity first moment is needed: the transport test is
compactly supported.

## 4. Elementary local spacetime compactness

Convolve in the two phase variables with a standard compactly
supported mollifier rho_epsilon. LBV8 gives the uniform approximation

    int_0^B ||g_i-g_i*rho_epsilon||_1 dr <=C epsilon.
                                                               (LBV12)

For each Y in K the test rho_epsilon(Y-.) has C2 norm at most
C epsilon^(-4). Integrate LBV11 in Y and t, and use
int F_K((t,t+h])dt <=h F_K([0,B]). This yields

    int_0^(B-h) ||(g_i(t+h)-g_i(t))*rho_epsilon||_(L1(K))dt
                                      <=C_K h epsilon^(-4).
                                                               (LBV13)

Combining with LBV12 and choosing epsilon=h^(1/5) proves a local
time-translation modulus bounded by C_K h^(1/5). Spatial translations
are bounded by LBV9. The uniformly bounded time-slice masses control
the short time strips at the endpoints. Truncate in phase to any
fixed compact set and apply the elementary translation compactness
criterion for L1. A diagonal subsequence therefore satisfies

    g_i^(n) -> g_i strongly in L1_loc((0,B) x R^2), i=0,1,
                                                               (LBV14)

for every sequence of finite cutoffs/native stages for which the
common structural source-mass bounds hold. The source measures and
rows themselves need not converge strongly. No global tightness
claim is made in LBV14.

At each fixed eta, Phi_eta is globally Lipschitz on the nonnegative
cone, because its supergradient components lie between zero and
(1-2eta)L_eta. Hence the clipped live entropy densities also converge
strongly locally. If p_i^(n)=g_i^(n)/(g_0^(n)+g_1^(n)), the elementary
ratio estimate gives local weighted convergence of posteriors, e.g.

    int g^(n) |p_i^(n)-p_i|
       <= int |g_i^(n)-g_i|+int |g^(n)-g| ->0,    (LBV15)

with arbitrary p on the zero set of g. This assertion is about
Lebesgue-weighted bulk measures, not about exiting trace measures.

## 5. The exact trace obligation survives

At true exits xi=0 the auxiliary spatial averaging has disappeared.
The boundary measure in LBV7 can be singular even though LBV14 is
strong. Strong convergence in Lebesgue spacetime measure does not
justify pairing the live posterior score with a sequence of exit
measures concentrating on that boundary. In particular LBV14--15
do not prove convergence, boundedness by CR, or vanishing of the
terminal-prior defect B_exit,eta from LBE11.

The source floor, actual-row entropy bound and true exit fidelity
remain those of OAH/LBE. The new conclusion is that a future
full-activity argument can obtain compactness of these particular
LIVE densities without physical density bounds or coefficient
derivatives. It still needs a quantitative terminal trace estimate,
or another target-sufficient mechanism, before the native source
contradiction closes.

## Exact sources

OAH v1, `native_one_sided_anchor_hinge_and_actual_logarithmic_current.md`,
blob `eb2dc051f52601f84d0b8ad0976a5fc6f3d34f87`; LBE v1,
`native_live_bayes_entropy_collision_bound_and_terminal_prior_defect.md`,
blob `be9aeab9a924aa015c31f7709c6ef603f539b709`. The OAH audit is
`../audits/fourier_audit_integrated_anchor_and_one_sided_hinge.md`,
blob `d064b57dbfbea177e3cb63b68dd8547887d09671`; the LBE audit is
`../audits/fourier_audit_live_bayes_entropy_and_terminal_prior_defect.md`,
blob `c96ac291013811dfeb7076f14c4ac6759205a18e`. The exact GPC
prefix bounds and Student convolution inputs are cited in OAH.

The explicit kernel, phase variation estimates and weak-time
compactness proof are derived here. Independent audit is requested.
