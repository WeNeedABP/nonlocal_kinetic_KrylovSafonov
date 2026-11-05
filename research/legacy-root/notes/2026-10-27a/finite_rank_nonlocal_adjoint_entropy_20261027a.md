# An actual adjoint entropy estimate for a bounded coefficient factorization

Date: 2026-10-27. Author: `/root/viscosity_approximation`.
Status: complete auxiliary candidate; independent reconstruction requested.
The exact full-kernel target remains unresolved. The theorem below assumes
an additional, explicit bounded factorization of the increment multiplier.
It includes arbitrary measurable scalar amplitudes depending on all of
time, position, and velocity. Its constant is independent of derivatives
of these amplitudes. No uniform factorization bound is assumed for the
original unrestricted kernel class.

The two-oblique-flow construction and entropy closure were derived here.
The small-leg weighted coefficient comparison was independently derived
by this author and `/root/near_local_audit`; the latter wrote it as
`weighted_coefficient_small_leg_comparison_20261027a.md`, frozen
`5aa6a5b8248734c87a57e2be6ab3f450d6ffe826` (WSC). The proof below includes
the comparison it needs. The local entropy motivation was checked in the
primary Section 7 of
[Loher--Mooney--Mouhot--Niebel--Silvestre--Zhu, arXiv:2610.13921v1](https://arxiv.org/html/2610.13921v1).
The proof here is nonlocal and is given directly; that local theorem is
not invoked as a nonlocal input.

## FRA1. Precise coefficient class and actual-law assertion

Fix dimension d, order 0<sigma<2, and 0<lambda<=Lambda. Normalize the
isotropic stable Levy measure nu_sigma so that

    L_0 g(v)=integral [g(v+w)-g(v)-compensation] nu_sigma(dw)

has Fourier symbol `-|eta|^sigma`. Equivalently use one half the centered
second difference. All multipliers below are even in w, so the symmetric
truncation drift is zero.

Suppose the actual kinetic jump multiplier has a representation

    k(t,x,v,w)=sum_{j>=1} D_j beta_j(t,x,v) kappa_j(w),       (FRA1.1)

where

    D_j>=0,  sum_j D_j=R<infinity,
    |beta_j|<=1,  |kappa_j|<=1,  kappa_j(w)=kappa_j(-w),
    lambda<=k(t,x,v,w)<=Lambda.

All functions may be merely Borel measurable. The series is absolutely
and uniformly dominated by R. The fixed functions kappa_j depend only
on the increment; their coefficients beta_j may depend arbitrarily on
all physical variables. They are not assumed to have a modulus of
continuity or bounded variation. Signed beta_j and kappa_j are allowed;
the total k is the positive actual multiplier in the last inequality.

Let `(X_t,V_t)`, `0<=t<=T`, be an EXISTING conservative kinetic
semimartingale with `X'=V`, no continuous velocity martingale part, zero
symmetric-truncation drift, and jump compensator

    k(t,X_(t-),V_(t-),w) nu_sigma(dw)dt.

Assume its initial law has a fixed finite moment of some
`0<beta<min(1,sigma)`. Constants may depend on this moment and on T.
The assertion is conditional on this actual-law existence; it does not
construct a raw Borel martingale problem by notation alone. It applies
in particular to the usual stable-SDE laws for smooth positive bounded
scalar amplitudes. For the other coefficient families, existence of
the stated law remains the exact hypothesis. All estimates are
independent of coefficient derivatives.

The spacetime phase occupation measure

    mu(dt,dz)=dt Law(X_t,V_t)(dz),   z=(x,v),

has a density rho(t,z) and obeys

    integral_0^T integral rho log_+(rho) dz dt <= C,          (FRA1.2)

where C depends only on `d,sigma,lambda,Lambda,R,T` and the stated
initial moment. In particular the bound is uniform over the shapes,
number, and measurable physical dependence of the fixed factors, as
long as their TOTAL factorization bound R is fixed.

The scalar-amplitude class

    k(t,x,v,w)=a(t,x,v),    lambda<=a<=Lambda,

is included with one factor, `D_1=Lambda`, `beta_1=a/Lambda`,
`kappa_1=1`. Any fixed finite sum with bounded factors is also included,
with the sum of their amplitude bounds as R.

## FRA2. Entropy notation and the elementary product inequality

For a linear map D from R^d to phase space, write L_D for the symmetric
stable generator whose increments are Dw. For positive p define

    E(p)=integral p log p,
    D_D(p)=(1/2) integral integral
         [p(z+Dw)-p(z)][log p(z+Dw)-log p(z)] nu_sigma(dw)dz,
    H_D(p)=(1/2) integral integral
         |sqrt(p(z+Dw))-sqrt(p(z))|^2 nu_sigma(dw)dz,
    Q_D(p,B)=(1/2) integral integral
         [p(z)+p(z+Dw)]|B(z+Dw)-B(z)|^2 nu_sigma(dw)dz.

Thus `D_D>=4 H_D`. Evenness and a change of base point also give

    Q_D(p,B)=integral integral p(z)|B(z+Dw)-B(z)|^2
                                                nu_sigma(dw)dz.       (FRA2.1)

If `b(z)>=ell>0`, then, for each pair of positive values p,p',

    [log p'-log p][b'p'-bp]
       >=(ell/2)[p'-p][log p'-log p]
                  -C ell^(-1) min(p,p')|b'-b|^2.           (FRA2.2)

To verify it, orient the pair so p'>=p and write
`b'p'-bp=b'(p'-p)+p(b'-b)`. Young's inequality bounds the adverse
cross term using

    p^2 log(p'/p)/(p'-p)
       =p log r/(r-1)<=p,  r=p'/p>=1.

The case p'=p follows by continuity. This argument does not require
a bound for the density ratio. It will be applied separately at each
physical jump increment, to its actual effective coefficient.

## FRA3. Two oblique stable smoothing flows and the exact commutator

Choose `0<b_1<1/2`, to be fixed below, and put `b_2=1`. Define

    c_1=c_2=lambda/4,   a_i=c_i b_i,
    D_i(h)w=(-b_i h w,w),   D_0 w=(0,w).

Let P_h be the convolution operator with Fourier multiplier

    exp[-Q_h(xi,eta)],
    Q_h=sum_(i=1)^2 a_i integral_0^h |eta-b_i r xi|^sigma dr.          (FRA3.1)

This is a probability convolution: it is the law of the sum of two
independent stable stochastic integrals with deterministic directions.
It satisfies the nonautonomous auxiliary equation

    partial_h P_h=M_h P_h,   M_h=sum_i a_i L_(D_i(h)).                 (FRA3.2)

No semigroup identity `P_(h+k)=P_h P_k` is required. All operators are
constant-coefficient convolution operators and commute in phase.

The Fourier convention gives `T_hat=partial_t-xi dot partial_eta` for
`T=partial_t+v dot D_x`. Direct differentiation yields

    xi dot partial_eta Q_h
        =sum_i (a_i/b_i)
                  [|eta|^sigma-|eta-b_i h xi|^sigma].                (FRA3.3)

The identity also holds at sigma<=1 in the distributional sense, and
then for the continuous integrated symbol, by integrating the derivative
in r. There is no differentiability assumption on an original kernel.

Write the actual forward law as a measure rho_t, and define

    p_h=P_h rho_t,
    q_(j,h)=P_h(beta_j(t,.)rho_t),
    B_(j,h)=q_(j,h)/p_h.

The posterior factors obey `|B_(j,h)|<=1`. The effective multiplier

    B_h(z,w)=sum_j D_j B_(j,h)(z) kappa_j(w)

still lies between lambda and Lambda, by positivity of P_h. Since all
fixed increment operators commute with P_h, (FRA3.3) gives the EXACT
flowed equation

    T p_h=L_(B_h-lambda/2)^* p_h
                         +(lambda/4)[L_(D_1(h))+L_(D_2(h))]p_h.      (FRA3.4)

Here the first term means explicitly the adjoint of the velocity jump
operator with multiplier `B_h(z,w)-lambda/2`, so it is bounded below
by lambda/2. In the scalar case it is simply

    L_0[(B_h-lambda/2)p_h].

The commutator has produced two POSITIVE oblique jump operators while
leaving a positive velocity baseline. No signed derivative of a radial
label measure appears in this identity.

## FRA4. The small leg comes first

For fixed h put

    epsilon=b_1/(1-b_1),   A=1/(1-b_1)=1+epsilon.

Then `D_0=A D_1-epsilon D_2`. In a velocity increment, take the small
leg `-epsilon D_2 w` FIRST, from z to y, and then the main leg
`A D_1 w`, from y to `z+D_0w`. For any bounded scalar B, splitting
the two B increments and using

    p(z)<=2p(y)+2|sqrt(p(z))-sqrt(p(y))|^2

on the main-leg term proves, by (FRA2.1) and translation of the base
point in the main term,

    Q_(D_0)(p,B)
       <=4 A^sigma Q_(D_1)(p,B)
          +2 epsilon^sigma Q_(D_2)(p,B)
          +8 osc(B)^2 epsilon^sigma H_(D_2)(p).          (FRA4.1)

The constants can be improved by unbalanced Young inequalities, as in
WSC, but these fixed constants suffice. Homogeneity of nu_sigma gives
the factors A^sigma and epsilon^sigma. The calculation works in every
dimension: the same vector w is used for both legs, and the subsequent
base translation preserves dz. Truncated nonnegative integrals and
monotone convergence justify it without a priori finiteness.

The only density mismatch is on the small first leg. Thus there is no
unscaled H_(D_0) or H_(D_1) error. Reversing the order of the two legs
would lose exactly this property.

## FRA5. Physical entropy dissipation closes against one fixed label budget

Temporarily take all expressions smooth and integrable. Test (FRA3.4)
with `1+log p_h` and integrate in phase. Transport has zero divergence.
Apply (FRA2.2) to the velocity operator, whose lower multiplier is
lambda/2. For its increment-dependent coefficient difference, use

    |B_h(z+w,w)-B_h(z,w)|^2
        <=R sum_j D_j |B_(j,h)(z+w)-B_(j,h)(z)|^2.        (FRA5.1)

The velocity notation `z+w` here means `z+(0,w)`. This weighted
Cauchy--Schwarz estimate is where the bounded factorization is used.
It yields

    partial_t E(p_h)+(lambda/4)D_(D_0)(p_h)
          +(lambda/4)[D_(D_1)(p_h)+D_(D_2)(p_h)]
       <=(C R/lambda) sum_j D_j Q_(D_0)(p_h,B_(j,h)).     (FRA5.2)

Apply (FRA4.1) to each posterior label. Their oscillations are at most
two. The total density error is bounded by

    C R^2 lambda^(-1) epsilon^sigma H_(D_2)(p_h).

Choose epsilon, hence b_1, sufficiently small in terms of R,lambda,
sigma so that this is at most `(lambda/8)D_(D_2)(p_h)`. The choice is
fixed once the coefficient class is fixed; it has no dependence on h,
on coefficient derivatives, or on the actual law.

Since `a_1=lambda b_1/4` and `a_2=lambda/4`, the remaining estimate
implies, with a structural finite constant C_*,

    integral_0^T sum_i a_i D_(D_i)(p_h) dt
       <=C_* integral_0^T sum_j D_j sum_i a_i
                              Q_(D_i)(p_h,B_(j,h)) dt
                +2[E(p_h(0))-E(p_h(T))]_+.              (FRA5.3)

The positive part prevents a change of constants from reversing an
inequality when the entropy edge is negative. The positive velocity
dissipation was discarded.

At each FIXED physical time t, both p_h and q_(j,h) solve the SAME
auxiliary equation (FRA3.2). Therefore the exact symmetric-jump
two-solution identities are

    -partial_h E(p_h)=sum_i a_i D_(D_i)(p_h),
    -partial_h integral p_h B_(j,h)^2
                      =sum_i a_i Q_(D_i)(p_h,B_(j,h)).                (FRA5.4)

The physical coefficient label beta_j(t,z) is frozen while h varies.
It is not reselected as a function of the auxiliary scale. Also

    0<=sum_j D_j integral p_h B_(j,h)^2<=R,              (FRA5.5)

because the actual law is conservative. Integrating (FRA5.3) over
`h_0<h<1`, using (FRA5.4)--(FRA5.5), gives

    integral_0^T [E(p_(h_0))-E(p_1)]dt
       <=C_* R T
          +2 integral_(h_0)^1 [E(p_h(0))-E(p_h(T))]_+dh. (FRA5.6)

This is an actual physical-time estimate. The coefficient potential
bound does not contain the number of fixed labels, provided their total
factorization bound R stays fixed.

## FRA6. All entropy edges and the low-density regularization

Only horizons `0<h<=1` are used. The symbol in (FRA3.1) satisfies

    Q_h(xi,eta)>=c[h|eta|^sigma+h^(1+sigma)|xi|^sigma].

This follows after scaling r=h s from the equivalence of norms
`integral_0^1 |eta-s xi|^sigma ds` and `|eta|^sigma+|xi|^sigma`.
The second oblique family alone suffices. Fourier inversion gives

    ||P_h||_(L1->Linfinity)<=C h^(-d(1+2/sigma)).         (FRA6.1)

Thus `E(p_h(0))<=C+C|log h|`, also for a singular initial probability.

The following weighted kernel fact supplies the weak-law and low-order
justification. Write K_h for the convolution density of P_h. For every
fixed `0<h_0<=h<=1`, every `0<gamma<sigma`, and every fixed derivative
order k,

    integral (1+|z|^gamma)|D^k K_h(z)|dz<=C_(h_0,gamma,k).             (FRA6.1a)

Here and below unweighted derivative suprema are bounded as well. One
direct proof uses scalar stable subordination of each isotropic stable
noise. Conditional on the two positive sigma/2-stable clocks, K_h is
a centered Gaussian with covariance given by the two integrated
direction matrices. The clock masses of the SECOND family on
`[0,h/4]` and `[3h/4,h]` bound its covariance below by a fixed
`h_0`-dependent multiple of their minimum times the phase identity.
The separated direction intervals span all phase directions uniformly.
Every negative moment of these positive stable masses is finite, by
their Laplace transform and the inverse-power integral formula.

A Gaussian derivative of order k has weighted L1 bound at most

    C ||Cov^(-1)||^(k/2) [1+||Cov||^(gamma/2)].

Choose a Holder exponent larger than one but with
`gamma * exponent < sigma`. The positive covariance moment is then
strictly below the stable clock's index, while the conjugate negative
moment is unrestricted. This proves (FRA6.1a), including uniformity on
the fixed h interval. It does not use a first velocity moment when
sigma is at most one.

The second-difference formula, weighted Taylor estimation for small w,
and `gamma<sigma` for large w consequently give

    ||L_D K_h||_(L1(1+|z|^gamma))<=C_(h_0,gamma)                       (FRA6.1b)

uniformly for bounded direction maps D. The same is true if the stable
integrand is multiplied by any fixed even `|kappa(w)|<=1`. Their
unweighted suprema are bounded by the analogous derivative estimates.

Moreover the distributional Fourier identity (FRA3.3) says EXACTLY

    w_v dot D_(w_x) K_h(w)
        =[ -(lambda/2)L_(D_0)
                      +(lambda/4)(L_(D_1)+L_(D_2)) ]K_h(w).          (FRA6.1c)

Thus the COMBINED transport commutator kernel has the same weighted L1
and boundedness properties. This permits testing the weak forward
equation against the convolution kernel and passing its phase cutoffs
without splitting a potentially divergent raw first velocity moment.
It justifies the exact flowed equation also for sigma<=1.

The actual stable upper bound and zero symmetric-truncation drift give
the standard elementary maximal tail estimate by splitting jumps at
radius r, applying the compensated small-jump second-moment estimate,
and bounding the probability of a large jump. Consequently the beta
moment of `sup_(t<=T)|V_t|`, and hence of `sup_(t<=T)|(X_t,V_t)|`, is
bounded by the stated initial moment and structural constants. The
auxiliary stable convolution has uniformly bounded beta moment for
`h<=1`. Therefore

    sup_(t<=T, h<=1) integral |z|^beta p_h(t,z)dz<=C.     (FRA6.2)

Put `gamma=beta/2`, leaving a spare positive moment. Relative entropy
against the normalized probability

    g(z)=c exp[-(1+|z|^2)^(gamma/2)]

gives the uniform lower bound `E(p_h(t))>=-C`. It also controls the
negative part of `p_h log p_h` uniformly. Thus every physical-time
entropy edge in (FRA5.6) is paid, and the logarithmic initial edge is
integrable in h. The entropy at h=1 has a uniform upper bound by
(FRA6.1). This proves a uniform upper bound for

    integral_0^T integral p_(h_0) log_+(p_(h_0)) dzdt.    (FRA6.3)

Here is a precise way to justify using the untruncated logarithm rather
than silently dropping a low-density boundary term. First fix h_0>0.
Replace p_h by `p_h+delta g` and q_(j,h) by
`q_(j,h)+delta b_j g`, where the constants b_j can be chosen from one
fixed admissible physical coefficient vector. Such a vector exists by
(FRA1.1); equivalently take a pointwise representative at one admitted
physical point. Its total multiplier obeys the same ellipticity bounds.
The ratios still satisfy the coefficient and label bounds, and the
total mass is `1+delta`.

The physical and auxiliary equations acquire explicit delta times
`Tg`, `L_0 g`, and the fixed-increment or oblique operators applied to g.
Their L1 norms weighted by `1+|log g|` are finite, uniformly for
`h_0<=h<=1`: gamma<sigma pays all large-jump moments, and g is smooth
with rapidly decreasing derivatives. The factorization bound R pays
the sum over fixed increment shapes. Since
`p_h+delta g>=delta g`, all logarithmic error terms are
`O_(h_0)(delta[1+|log delta|])`. In the two-solution identity the
perspective derivatives are `-B_j^2` and `2B_j`, uniformly bounded,
so its additional terms are `O(delta)`.

For completeness, (FRA6.1b), convolved against rho_t and its bounded
labels, makes the right side of the flowed equation weighted L1 in
phase at each fixed h, uniformly on `h_0<=h<=1`. In Galilean coordinates
`y=x-tv`, the physical transport derivative is the ordinary time
derivative. Hence the pulled-back regularized density has an L1 time
derivative with the weight `1+|(y,v)|^gamma`; the weights before and
after this shear are comparable for bounded physical times. The bound
`|log(p_h+delta g)|<=C_(h_0,delta)(1+|z|^gamma)` gives its ordinary
integrated entropy chain rule, first with truncated logarithms and
then by dominated convergence. This argument controls T p_h; it does
not assert an unweighted first moment of V or a separate globally
integrable ordinary time derivative before the Galilean shear.

One can equivalently smooth in physical time on compact interior
intervals and use kinetic phase cutoffs. For example the cutoff at
`|v|~N, |x|~N^(1+sigma)` has transport derivative `O(N^(-sigma))`
on its support. Absolute entropy integrability and the displayed
weighted operator norms pass these cutoffs. The positive Dirichlet
terms pass by monotone truncation or Fatou. The regularized equations
have the same entropy chain rule; physical-time smoothing is removed
before taking the endpoint traces. The initial convolution trace has
(FRA6.1). The spare beta moment gives uniform tails for the gamma
moment, so it pays the negative entropy traces and their continuity
under the weakly continuous actual-law endpoint limits. Positive
entropy tails use the fixed-h uniform density bound and the mass tails.

Let delta decrease to zero at fixed h_0, then let h_0 decrease to zero.
This proves (FRA5.6)--(FRA6.3) for the stated actual weak forward laws.
In particular, no sign is assigned to an omitted killing entropy term:
the proof has deliberately used conservative unrestricted laws.

## FRA7. Occupation density and projected uniform integrability

As h_0 decreases to zero, the measures `p_(h_0)(t,z)dt dz` converge
weakly to the actual phase occupation measure. The uniform entropy
bound (FRA6.3) gives uniform integrability. Equivalently apply lower
semicontinuity of relative entropy with respect to `dt g(z)dz`, using
the moment bound. The limit is absolutely continuous and satisfies
(FRA1.2).

For a phase-spacetime set A of small Lebesgue measure s, the elementary
split at density `s^(-1/2)` gives, for example,

    mu(A)<=sqrt(s)+2C/log(1/s),    0<s<e^(-2).            (FRA7.1)

This is a genuine uniform non-concentration estimate, stronger than a
mass bound. The occupation of any stopping of the SAME actual law is
dominated by the unrestricted occupation and inherits it.

The projected `(t,x)` occupation is uniformly integrable as well.
For a projected set E of measure s, split at velocity radius L. Its
mass is bounded by the right side of (FRA7.1) with
`s` replaced by `|B_L|s`, plus `C L^(-beta)` from (FRA6.2).
For instance take `L=s^(-1/(2d))` when s is sufficiently small.
Both terms tend to zero uniformly. This conclusion concerns actual
time-integrated measures, with physical time retained.

## FRA8. Why this is not a proof for arbitrary increment-even kernels

The decisive estimate (FRA5.1) uses a common finite total bound R for
FIXED increment shapes. An arbitrary measurable bounded multiplier
`k(t,x,v,w)` need not admit such a representation with a structural R.
For it, the flowed label `B_(h,w)` depends on the same physical w that
appears in its coefficient increment. The bad term samples this label
diagonally in w. The auxiliary two-solution energy of one fixed label
integrates over an independent jump increment. They cannot be identified.

Approximating a general multiplier by finitely many labels, but allowing
their total factorization bound to diverge, therefore gives no uniform
conclusion from this theorem. This is the same material radial-label
issue isolated in LSI and the saved concentration examples. The small
leg geometry repairs the directional comparison; it does not erase that
independent coefficient-information obligation.

The theorem supplies the actual projected uniform-integrability input
for the stated bounded-factorization class. Any deduction of a full
Harnack or Holder theorem from that input must still cite or reconstruct
the applicable kinetic hitting/covering argument with its exact
hypotheses. No such additional theorem is silently included in the
assertion here, and the unrestricted repository target is not declared
resolved.
