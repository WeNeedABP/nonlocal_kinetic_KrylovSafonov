# All velocity smoothing scales have a common genuine-reset fidelity bound

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **ASM**, version 1.
Status: proved positive maximal estimate, independent audit requested.
This strengthens PSM at its SAME genuine event faces. It does not add an
arbitrary physical stopping face or an occupation-density assertion.

## 1. A deterministic weighted maximal inequality

Let g(v)=epsilon_0 c< v >^(-d-sigma), sigma in (0,2), and use the
probability weight

    m(dv)=eta(v)dv=r(v)g(v)dv/a_*=c_g g(v)^2dv.

For the complete Student probability kernel

    r_l(y)=c l^sigma(l^2+|y|^2)^(-(d+sigma)/2),

write P_lh=r_l*h. Given any Borel 0<=h<=1, define

    K_l^g h(v)=P_l(gh)(v)/P_lg(v),
    M_L^g h(v)=sup_(0<l<=L) K_l^g h(v),       L<infinity.

The supremum is measurable: l->K_l^g h(v) is continuous for positive l
by kernel L1 continuity and g h bounded, so rational l suffice.

**Theorem ASM1.** For every delta>0,

    m{M_L^g h>delta} <= (C_L/delta) int h dm.       (ASM1)

Consequently, for each p>1,

    int (M_L^g h)^p dm <= C_(L,p) int h dm.          (ASM2)

The constants are independent of h, of the native field or index, and
of the smallest scale included in the supremum.

### Proof, including the entire remote tail

VSC gives P_lg>=c_Lg uniformly for 0<l<=L. The bounded logarithmic
derivative of g implies g(v+y)/g(v)<=C when |y|<=1. Since r_l is
radial decreasing with mass one, its near-part convolution satisfies

    int_(|y|<=1) r_l(y)h(v+y)dy <= M_loc h(v),

where M_loc denotes the centered ball maximal operator with radii at
most one. One may prove this inequality by layer-cake decomposition
of the radial decreasing kernel into positive multiples of ball
indicators; every such ball has radius at most one.

For |y|>1 and l<=L,

    r_l(y)<=C_L |y|^(-d-sigma).

It follows POINTWISE that

    M_L^g h(v)<=C_L[M_loc h(v)+T_tail h(v)],
    T_tail h(v)=g(v)^(-1) int_(|y|>1)
                     g(v+y)h(v+y)|y|^(-d-sigma)dy.       (ASM3)

The local maximal operator has weighted weak type (1,1) for this m.
Indeed, g^2 varies by at most a fixed factor on every ball of radius
five. For a compact portion of {M_loc h>delta}, choose a witnessing
ball of radius at most one at each point, then a disjoint Vitali
subfamily whose fivefold balls cover the portion. Local comparison
gives m(5B)<=Cm(B), while the witnessing average gives
delta m(B)<=C int_B h dm. Sum over the disjoint balls, then exhaust
the level set. This proves

    m{M_loc h>delta}<=C delta^(-1)int h dm.        (ASM4)

The tail term is STRONGLY L1(m)-bounded. Tonelli and the complete
Student receiving-rate estimate give

    int T_tail h(v) g(v)^2dv
      =int g(u)h(u) int_(|v-u|>1)
                        g(v)|u-v|^(-d-sigma)dv du
      <=C int g(u)^2h(u)du.                    (ASM5)

The inner inequality is exactly the bounded full natural large-mark
rate; it has no cutoff at a remote receiving velocity. Apply Markov's
inequality to ASM5 and combine it with ASM3--4 to prove ASM1.

Since 0<=M_L^g h<=1, the layer-cake identity and ASM1 give

    int (M_L^g h)^p dm
      =p int_0^1 delta^(p-1)m{M_L^g h>delta}d delta
      <=[p C_L/(p-1)] int h dm,

proving ASM2. No semigroup maximal theorem, density theorem, or
regularity of h is needed.

## 2. The binary field and the exact stable alternative

With the SAME NGB field F in [0,1] and bit i, positivity gives exactly

    |F_l(v)-i|=K_l^g |F-i|(v),
    F_l=P_l(gF)/P_lg.                            (ASM6)

Thus ASM1 controls every velocity regularization scale at the one
fixed physical (t,x), under its genuine product receiver eta.

For the exact stable semigroup P_a^st of SVS, put

    F_a^st=P_a^st(gF)/P_a^stg,       0<a<=A.

The SVS complete density bound

    p_a(y)<=C a(a^(2/sigma)+|y|^2)^(-(d+sigma)/2)

and P_a^stg>=c_Ag show, with l=a^(1/sigma), that

    |F_a^st-i|<=C_A K_l^g|F-i|.                  (ASM7)

Therefore the same weak estimate and p-moment estimate hold for the
supremum over all stable ages 0<a<=A, and for the maximum of the
Student and stable families together. This corollary uses SVS at its
stated kernel-bound scope; the Student proof above is independent of it.

## 3. Simultaneous control at every actual product event

Keep exactly PSM's original natural process, source, bit, reward and
genuine marked product events T_k. Set

    E_k=max{
       sup_(0<l<=L)|F_l(T_k,X_(T_k),V_(T_k))-I|,
       sup_(0<a<=A)|F_a^st(T_k,X_(T_k),V_(T_k))-I|
    }.

At each event, (T_k,X_(T_k),I) is premark-measurable, and the receiving
velocity has the exact fixed law eta. Apply ASM1 conditionally at
that history. Summation and marked compensation, using PSM8's full
even-channel receiving budget, yield FROM EVERY starting (t,z) and
fixed bit i,

    E_(t,z) sum_(t<T_k<=T_1) 1_{E_k>delta}
          <=C_(L,A) delta^(-1) h_i(t,z),          (ASM8)

where h_0=F and h_1=1-U. In particular,

    P_(t,z){sup_(t<T_k<=T_1)E_k>delta}
          <=C_(L,A) delta^(-1) h_i(t,z).          (ASM9)

Similarly ASM2 and PSM8 give, for every p>1,

    E_(t,z) sum_(t<T_k<=T_1) E_k^p
        +E_(t,z)[sup_(t<T_k<=T_1)E_k]^p
                <=C_(L,A,p) h_i(t,z).           (ASM10)

The empty supremum is zero. The harmless sum of the two bounds may
be absorbed by changing the constant. Including the original product
birth and averaging over the unchanged native source gives

    P{some genuine birth/reset and some smoothing scale
          has binary error greater than delta}
                <=C_(L,A) d_j/delta,             (ASM11)

and the pth moment of the corresponding double maximum is at most
C_(L,A,p)d_j. Unlike PSM's scale-by-scale expectation statement,
ASM11 permits a smoothing scale to be selected AFTER seeing the
receiving mark: the event already takes the supremum over all scales.
The physical process and its marked channel are unchanged by this
diagnostic selection.

A linear first moment of the all-scale maximum is not asserted.
ASM9 alone gives a first-moment bound of order
h_i[1+log_+(1/h_i)] and, after the native source average, of order
d_j[1+log_+(1/d_j)]. For every fixed error threshold, ASM11 retains
the linear native scale.

## 4. Scaled velocity jets at the same genuine event faces

VSR's relative derivative estimates give, at every positive scale,

    l^k |D_v^kF_l|<=C_k min(F_l,1-F_l)
                        <=C_k|F_l-i|,           (ASM12)

and SVS gives the analogous a^(k/sigma) bound. Therefore ASM8--11
also control any fixed finite collection of scaled velocity derivatives
at every event and every scale. If the additional pointwise PSW
curvature/action/square bounds are used, the same conclusion holds
for their scaled receiving work. The displayed theorem does not
depend on those additional bounds or on a source trace of T F_l.

## 5. What remains outside the estimate

Every sample in ASM8--12 is an actual original product birth or reset,
with its original receiving velocity. The event set is not dense in
physical time at its fixed structural rate. Consequently no assertion
is made about a first spatial crossing between resets, a deterministic
velocity line, a receiver-to-ordinary occupation comparison, or the
supremum of the regularized field over all physical times.

The useful addition is exact uniformity over the ENTIRE velocity
smoothing family at these honest random faces, with a linear native
probability estimate. A separate spatial communication or propagation
argument is still necessary to resolve the target.

## Exact dependencies

- PSM v1, `a587239eee669bbd9123bab553df0b750a4c59f7`, and its independent
  audit `31606f7f31f264d0c4a9ae688c4ad6510fe1f702`.
- VSC v1, `0e8dbfa7bfd2da5b545a44c4989a5ad0b2361f6d`.
- VSR v1, `287c446373a1c18052956a1c3f581ec515f55706`.
- SVS v1, `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`, only for the
  exact stable family and its scaled derivative corollary.

The local maximal/tail split and the all-scale genuine-event bound
are proved in this note; no external maximal or Krylov theorem is
being imported.
