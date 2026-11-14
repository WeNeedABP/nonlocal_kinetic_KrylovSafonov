# Localizing the reference reaction and recovering a same-observation source gain

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **RLS**, version 1.
Status: positive lower-face absorption and genuine source comparison;
independent audit requested. No source-trace or feedback closure is claimed.

The relevant inner radius is tau^(1/(sigma+1)), larger than the stable
reference radius tau^(1/sigma). Below a small structural multiple of
the former radius, the entire absolute terminal-ground reaction is
absorbed by the lower-reference-age face. On the remaining bounded
reference increments, logarithmic incoming mass converts the reaction
to a genuine finite source observed by the SAME IRA experiment. The
original subexponential terminal ground retains an explicit far face.
A Student terminal-ground variant gives an all-tail finite-source
comparison, with its weaker far-source clock displayed separately.

## 1. Exact experiment and source notation

Use IRA/RKP's actual original common-time population M_t, its immutable
I, the original increment-even row, and the native sender ground
g(v)=epsilon_0 r(v), r(v)=c<v>^(-d-sigma). Put

    t=T-tau,  a=A tau,  l=a^(1/sigma),
    z=log(tau_*/tau),  W=V+y,  F=X+tau W+epsilon Z.

Here A>=1 is one fixed structural acceleration, and epsilon is fixed
on each characteristic. The terminal ground k is positive with bounded
logarithmic gradient. Initially it is IRA's k(w)=exp(-<w>^beta),
0<beta<1. Define

    Phi_(x,i)(W)=E_Z h(X+tau W+epsilon Z)|i-u(F)|^2,       (RLS1)

where u is the posterior of the ORIGINAL complete IRA population.
All source comparisons below use exactly this u, F, epsilon and h.
The positive absolute reaction numerator and the lower face are

    A_k=int M_t(dx,dv,di) g(v) int K_a(y)|y||grad k(v+y)|
                                        Phi_(x,i)(v+y)dy,
    L_a=int M_t(dx,dv,di) g(v) int p_a(y)k(v+y)
                                        Phi_(x,i)(v+y)dy.              (RLS2)

Thus -D_k/tau<=A_k/(tau z). Restricting either integrand to a set of
reference increments will be indicated by that set in brackets.

For any genuine original-even finite mark channel b(v,dw), define its
literal original receiving source B_b^orig by applying b to M_t at the
same x and retaining I. Its SAME-observation source loss is

    S_b^IRA=z^(-1) int B_b^orig(dx,dU,di) g(U)
                      int K_a(W-U)k(W)Phi_(x,i)(W)dW.                 (RLS3)

This is an unnormalized source loss, not its fitted Bayes risk. In
particular no source posterior replaces u. For an additive Lebesgue
mark density b(w), the receiving convolution in RLS3 is

    H_b(v,W)=int b(w)g(v+w)K_a(W-v-w)dw.                              (RLS4)

## 2. The larger inner radius is absorbed by the existing lower face

Fix any requested number theta_abs>0. There are structural c>0 and
tau_0>0, depending also on theta_abs and the fixed A, such that with

    delta=c tau^(1/(sigma+1)),    0<tau<=tau_0,

one has

    A_k[|y|<=delta] <= theta_abs L_a.                               (RLS5)

Indeed RKP1--2 give, with R=l+|y|,

    K_a(y)/p_a(y)<=C R^sigma/a.

The bounded logarithmic gradient of k therefore yields, for |y|<=delta,

    K_a(y)|y||grad k(v+y)|/[p_a(y)k(v+y)]
       <=C |y|(l+|y|)^sigma/a
       <=C[delta+delta^(sigma+1)/(A tau)]
       <=C[c tau^(1/(sigma+1))+c^(sigma+1)/A].                       (RLS6)

Choose c small first and then tau_0 small. This proves RLS5 pointwise
before multiplying by the arbitrary nonnegative SAME-posterior loss.
For example theta_abs can be a fixed small fraction of the lower face left
after RKP or RKR. No moment, density regularity, or native limiting
argument enters this absorption.

Decrease tau_0 further so that delta<1/4 and delta>=16l. Then RKP3
also gives

    int_(|y'|<=delta/4) K_a(y')dy' >= c_1 z.                         (RLS7)

To check the scale, log(delta/l)=log(c A^(-1/sigma))
+log(1/tau)/[sigma(sigma+1)]. Its coefficient of log(1/tau) is strictly
positive. Thus the constant in RLS7 is structural once the fixed c,A
are chosen. It is uniform in the native index and observation floor.

## 3. A uniformly finite local source supplies the logarithmic gain

Let chi be a fixed smooth nonnegative radial cutoff, equal to one on
B_3 and zero outside B_4. Define an original additive even channel

    b_delta(w)=c_b (delta^2+|w|^2)^((1-d)/2)chi(w).                  (RLS8)

The constant c_b>0 is chosen structurally small once. Uniformly in
0<delta<=1,

    int b_delta(w)dw<=C,
    b_delta(w)|w|^(d+sigma)<=C c_b.                                (RLS9)

For the first bound use polar coordinates: the radial integrand is
bounded by a constant on [0,4]. For the second bound, split |w|<=delta
and |w|>=delta. Hence this entire family fits within one fixed reserved
fraction of the original stable lower row. Its natural transformed
rate is also uniformly bounded, since all increments have size at
most four and g has bounded translation ratios. These are actual
original-even channels, not reaction-dependent signed rows.

If delta<=|y|<=2 and |y'|<=delta/4, then

    b_delta(y-y')>=c |y|^(1-d),
    g(v+y-y')>=c g(v).

RLS4 and RLS7 therefore imply

    H_(b_delta)(v,v+y)>=c z g(v)|y|^(1-d),
                                             delta<=|y|<=2.        (RLS10)

On this same region K_a(y)|y||grad k(v+y)|
<=C |y|^(1-d)k(v+y). Multiplication by the nonnegative RLS1 and
integration prove

    A_k[delta<|y|<=2] <= C S_(b_delta)^IRA.                          (RLS11)

The normalization in this formula matters: the pointwise density
comparison has the factor C/z multiplying H_(b_delta)k, while
S_b^IRA already contains 1/z. Consequently the exact reaction-current
bound is

    A_k[delta<|y|<=2]/(tau z)
                         <=C/(tau z) S_(b_delta)^IRA.              (RLS12)

The genuine source in RLS12 is observed by the SAME reference kernel
and tested against the SAME original posterior. It does not replace
the observation by the focal receiver used in TGS.

For every fixed external parameter choice, the channels b_delta(t)
also obey TGS11's receiving h_I and curvature estimate uniformly in
delta. Their actual later descendants therefore have the same linear
native fixed-reward fidelity as an unweighted finite source family.
This statement does not eliminate RLS12's inverse-age clock. If these
sources are added to a population, their literal birth term, their
parameter dependence, and the new population's fine budget remain
separate obligations.

## 4. The original terminal ground retains its far reference face

For IRA's original subexponential k, the complete all-tail statement
proved so far is

    -D_k/tau <= theta_abs L_a/(tau z)
                +C S_(b_delta)^IRA/(tau z)
                +A_k[|y|>2]/(tau z).                               (RLS13)

The last term is retained, not discarded. TGS5--7 independently
dominate it by the focal receiving loss of its two fixed genuine
channels, with the same coefficient C/(tau z) and the SAME posterior.
Thus every tail has an explicit source or exact-current description.

A uniform SAME-k convolved-source replacement of that last term is
not supplied by the fixed compact additive and product channels in
this note. At the frozen parent v=0, at any fixed a>0, and as |W| tends
to infinity, their convolved receiving kernels H(v,W) are O(|W|^-d).
For the product source this follows by splitting its integrable
Student receiver at |U|=|W|/2, using K_a<=C_a and its |W|^-d tail;
the part near W is smaller because the receiver has tail power
2d+2sigma>d. The compact additive case is immediate. In contrast,

    K_a(W)|W||grad k(W)|/k(W) is comparable to |W|^(beta-d).

The ratio is unbounded. This is a pointwise limitation of these
specific same-observation source comparisons, not an obstruction to
native chronology or to another source construction.

## 5. An admissible Student terminal ground gives an all-tail variant

As a separate auxiliary experiment, replace only the artificial
terminal ground by

    k(W)=eta(W)=c_eta <W>^(-2d-2sigma).                              (RLS14)

Keep the native sender g, original population and all physical rows
unchanged, and use this experiment's own posterior throughout.
This k has bounded first two logarithmic derivatives, k<=C g,
k<=C eta, and an integrable first velocity moment. IRA's finite mass,
fine displacement, source floor and SAME-field receiving estimates
therefore hold by their displayed proofs. In particular the native
fine budget remains constant. The RKP/RKR complete physical-current
argument is unchanged. No claim transfers a posterior between the
two terminal-ground choices.

Now |grad log k(W)|<=C/<W>. Choose a fixed smooth additive even
b_*(w)>=0 supported in B_(1/4), with positive total mass and a small
structural coefficient. For a<=1 and |y|>2,

    H_(b_*)(v,v+y)>=c g(v)K_a(y).                                  (RLS15)

Both g and K_a have uniform bounded-translation ratios on this set.
On the part where |W|>=|y|/2, the factor |y|/<W> is bounded, so RLS15
pays the entire reaction density there.

On the complementary part |W|<|y|/2, use a fixed positive multiple
of the WHOLE genuine original-even product channel PSM1,

    b_prod(v,dw)=c_p g(v)[r(v+w)+r(v-w)]dw.                         (RLS16)

Its reflected companion is retained. Its product half, after the
receiving g weight in RLS3, gives

    H_prod(v,W)>=c g(v) int eta(U)K_a(W-U)dU
                 >=c g(v)<W>^-d,             a<=1.                 (RLS17)

For the last inequality restrict U to a fixed ball and use RKP1.
Writing r_y=|y|>2, the absolute reaction density divided by k(W) is
bounded by

    C g(v) r_y^(1-d)/<W>.

Since r_y>=c<W> in this region and d>=1, this is at most
C g(v)<W>^-d. RLS17 therefore pays it. Choose c_b,c_*,c_p small
together so all the whole original-even channels fit simultaneously
within a fixed reserved lower-row fraction. Their natural rates are
uniformly bounded.

Combining these two far regions with RLS5 and RLS12 yields the
complete same-observation estimate for the Student experiment:

    -D_k/tau <= theta_abs L_a/(tau z)
       + C/(tau z) S_(b_delta)^IRA
       + C/tau [S_(b_*)^IRA+S_prod^IRA],             tau<=tau_0.     (RLS18)

All reference velocities, all original physical receivers, and the
full product even completion are included. The weaker far-source
coefficient C/tau is explicit; there is no logarithmic gain on that
part of this proof. All three source losses use the one original
posterior of this Student experiment.

## 6. Scope and next obligation

RLS13 and RLS18 sharpen the geometric placement of the unpaid source
trace. They do not compare an instantaneous source posterior loss
with its later reward fidelity. Adding any of these source populations
requires the complete correlated-source current and a fresh fine-budget
estimate; BCF's calibrations show why bounded source mass alone is
insufficient. The local gain C/(tau z) in RLS12 can be used in such a
comparison without changing the observation. The remaining exact
questions are its genuine source-to-descendant calibration and, for
RLS18, the stronger C/tau far-source trace. The target is unresolved.

Exact dependencies:

- IRA v1, `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`:
  original population, full observation/current and fine budget.
- RKP v1, `d2e192bdf1acc218c770f314434f07260a7b53a8`:
  stable reference bounds and logarithmic incoming mass, RKP1--3.
- TGS v1, `68af9ef1ce1eaaeb3cc2671706463ecf7b1463e5`:
  whole-channel source realization and fixed-reward chronology.
- PSM v1, `a587239eee669bbd9123bab553df0b750a4c59f7`, section 1:
  the exact original-even product channel and its
  actual natural product receiver; no product half is used alone.
- BCF v1, `80a67b048a902066f9b93f709791dbce9afd14cf`:
  source-mass versus fine-budget propagation distinction.
