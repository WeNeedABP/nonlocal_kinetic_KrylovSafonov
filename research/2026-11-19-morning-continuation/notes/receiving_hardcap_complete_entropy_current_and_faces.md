# A complete all-mark entropy current for the causal hard-cap observer

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **HCE32**, version 1.
Status: auxiliary current theorem and exact boundary ledger. Independent
audit requested. No native communication or target theorem is claimed.

The new estimate is for the COMPLETE physical current. It does not split
an infinite positive common-row term from an infinite signed covariance.
The crucial extra input is a lower bound for the logarithmic Hessian of
the observer, rather than a bounded first score or a bounded ordinary
relative Hessian. Increment evenness is essential.

## 1. Exact inputs and conventions

Use NQF32, `alternative_nonstable_causal_exact_convolution_factor.md`,
blob `25eef00f7e38a093d58ed686a7d24bec6afdd986`, HLS32,
`alternative_hardcap_logarithmic_relative_derivatives.md`, blob
`45888cc3a772c172f21c440acb256128158c01d1`, and HLC32,
`alternative_hardcap_logarithmic_hessian_and_translation_entropy.md`,
blob `1ebd563ca1b228bb7b1c50e4796836dd92aada3a`. The complete proofs
were read. HLC's fixed-saddlepoint cancellation was also reconstructed
independently while deriving the current below.

Write `nu(dw)=|w|^(-d-sigma)dw`, `0<sigma<2`, `D_0w=(0,w)`, and

    L_q f(z)=(1/2)int q(z,w)delta_(D_0w)^2 f(z)nu(dw).

The actual kinetic history has `X'=V` and an increment-even predictable
row `ell<=q<=u`. Its original immutable bit is I. Let mu_i(t) be the
joint phase subprobability with I=i; their total mass is one. No mark,
profile, receiver, or entrance bit is refitted to the observer. Conditional
expectations of history-dependent rows may be used in the forward
equation; the proof uses only the same actual compensator and its bounds.

Fix `0<a<ell` and a structural c>0 in NQF's high-intensity regime. Let

    M_h=a int_0^h int_(|w|<=c s^(1/sigma))
                         delta_((s-h)w,w) nu(dw)ds,
    K_h=Law(M_h),       P_i=K_h*mu_i,       P=P_0+P_1.

Here `Law(M_h)` denotes the symmetric infinitely divisible probability
with Levy measure M_h. Its density is strictly positive and smooth.
There is a positive age-generator measure A_h such that

    partial_h K_h=L_(A_h)K_h,
    [v.grad_x,K_h*]=(L_(A_h)-L_(b_h))K_h*,
    b_h(w)=a 1_(|w|<=c h^(1/sigma)).                    (HCE1)

These are NQF8 with the indicated sign convention. In particular the
physical commutator pays the positive age generator after subtraction
of the ORIGINAL vertical row b_h. No independently copied physical
mark or all-slope physical row is inserted.

All differential identities below are first on `h in [h_0,H]`, h_0>0.
Finite time intervals, full probability populations, and literal actual
exit continuations are used. If instead a population is removed at a
stop, its actual receiving secant must be appended; it is not zero by
convention. A frozen stopped phase is not an exact kinetic continuation.

## 2. A paired kernel inequality with a uniform negative part

HLC11 implies, for some fixed M>0,

    D_v^2 log K_h(z)>=-M h^(-2/sigma)Id,
    M=C_HLC a^(-1)c^(sigma-2).                         (HCE2)

For clarity, the cancellation behind this bound is as follows. At any
normalized point choose its real saddlepoint theta and HOLD theta fixed
when differentiating the exact contour formula locally. If m_j are its
normalized complex Fourier moments, HLS bounds give
`|m_j|<=C_j t^(-j/2)`, where `t=a c^(-sigma)`. Then

    grad log p_t=-theta+m_1,
    D^2 log p_t=m_2-m_1 tensor m_1.

Thus theta cancels in the Hessian even though the first score is
unbounded. Exact kinetic scaling gives HCE2. No upper Hessian bound
for an arbitrary convolved prior is used.

Integrating HCE2 along the two opposite segments and using the
arithmetic-geometric mean gives, for every z and EVERY w,

    K_h(z+D_0w)+K_h(z-D_0w)
       >=2 K_h(z)exp[-M|w|^2/(2h^(2/sigma))],

    delta_(D_0w)^2 K_h(z)>=-j_h(w)K_h(z),
    j_h(w)=2(1-exp[-M|w|^2/(2h^(2/sigma))])
                <=min(M|w|^2/h^(2/sigma),2).         (HCE3)

This is a bound for the ordinary paired kernel with only its NEGATIVE
part controlled. Individual translation ratios remain unbounded.
The paired logarithmic estimate is used before taking any physical mark
integral; it is not replaced by a bound on the first relative score.

For every even nonnegative row `0<=r(z,w)<=R`, HCE3 gives

    L_r^(z) K_h(y-z)>=-R C_K h^(-1)K_h(y-z),
    C_K=(|S^(d-1)|/sigma)Gamma(1-sigma/2)(M/2)^(sigma/2).
                                                               (HCE4)

Indeed `int_0^infinity(1-exp(-b r^2))r^(-1-sigma)dr
=Gamma(1-sigma/2)b^(sigma/2)/sigma`. Thus HCE4 retains all
small and large marks. C_K depends on the declared observer parameters
but not on h, the prior, its singularity, or the mark complexity of r.
In particular C_K is not a free small constant.

## 3. The observed equations and the retained lower-row dissipation

Choose the fixed reserve

    r_0=(ell-a)/2>0,       r_h=q-b_h-r_0.

Then `0<=r_h<=u-r_0`. Applying HCE1 to the original forward equations
gives the exact distributional identity

    (partial_t+v.grad_x)P_i
       =L_(A_h)P_i+r_0 L_1 P_i+G_i,
    G_i(y)=int mu_i(dz)L_(r_h(t,z,.))^(z)K_h(y-z).
                                                               (HCE5)

The notation includes disintegration of the original predictable row
when necessary. HCE4 implies the POINTWISE lower bound

    G_i(y)>=-C_0 P_i(y)/h,       C_0=(u-r_0)C_K.       (HCE6)

This is stronger than first bounding a posterior covariance. For each
fixed h, all the generator convolutions in HCE5 are finite in L1:

    int ||delta_(D_0w)^2 K_h||_1 nu(dw)
          <=int min(|w|^2||D_v^2K_h||_1,4)nu(dw)<infinity.

The age derivative is L1 by the fixed-h scaling and smooth tails.
Thus HCE5 itself involves no ambiguous infinity minus infinity.

For the binary Shannon perspective define

    H(P_0,P_1)=P log P-sum_i P_i log P_i,
    pi_i=P_i/P,       f_i=partial_(P_i)H=-log pi_i>=0,
    E(t,h)=int H(P_0,P_1)dy in [0,log 2].             (HCE7)

The key two facts are positivity of each f_i and the homogeneous identity
`sum_i P_i f_i=H`. Multiplying HCE5 by f_i and using HCE6 therefore
gives, before integration in y,

    (partial_t+v.grad_x)H-partial_h H
             >=r_0 sum_i f_i L_1P_i-C_0 H/h.         (HCE8)

The full-output lower-row term is nonnegative. Its exact normalization is

    D_0[P]=(1/2)int nu(dw)int dy sum_i
                       (P_i'-P_i)(log pi_i'-log pi_i)
          =(1/2)int nu(dw)int dy
             [P' KL(pi'||pi)+P KL(pi||pi')]>=0,       (HCE9)

where primes mean the ORIGINAL output shift D_0w. Indeed integration
by parts for L_1 gives `int sum_i f_i L_1P_i=D_0[P]`.
The actual complete inequality is consequently

    (partial_t-partial_h)E
                    >=r_0 D_0[P]-C_0 E/h.           (HCE10)

The coefficient of the retained vertical Shannon dissipation is exactly
`r_0=(ell-a)/2`; it has not been counted again in C_0.

An equivalent fixed-time form makes the nonnegative-loss mechanism
transparent. Define

    ell_i(z)=int K_h(y-z)[-log pi_i(y)]dy>=0.

Convolving HCE3 with the nonnegative Bayes loss gives
`delta_w^2 ell_i>=-j_h(w)ell_i`. The residual physical entropy current
`(1/2)sum_i int mu_i(dz)int r_h delta_w^2 ell_i nu(dw)`
is therefore at least `-C_0 E/h`. This expression is the COMPLETE
residual current, not its coefficient/label covariance summand alone.

## 4. Chain rules, full tails, and whole-space boundary passage

One safe proof of HCE10 uses a fixed binary label-mixing matrix with
strictly positive entries. The mixed populations still satisfy HCE5--6,
and their posterior logarithms have bounded first variations. The
ordinary L1 chain rule is then legitimate. Send the mixing to zero:
the entropies converge by `0<=H<=P log 2`, and the nonnegative KL
dissipation passes by Fatou. This also covers a zero initial color.

For whole-space integration use smooth cutoffs supported in
`|v|<=2R`, `|x|<=2R^2`, equal to one on the corresponding smaller
boxes. Their transport derivative is at most C/R. The integrated
transport error therefore vanishes using only the finite entropy mass;
a first velocity moment is not required. At positive h the other
terms pass by their L1 generator bounds and bounded regularized
first variations. The limiting nonnegative dissipation is retained.

These arguments establish HCE10 in integrated/distributional form and
its usual almost-everywhere representatives. They may also be applied
first to finite symmetric physical annuli and actual localized laws.
The lower bound HCE3 is uniform in those passages. No truncation may
delete a true large-jump receiver or declare a physical boundary
current zero without the preceding full-population continuation or
cutoff argument.

## 5. Exact rectangles and both physical-time faces

For any positive C1 age weight w on `[h_0,H]`, integrating HCE10 gives

    w(H)int_0^T E(t,H)dt-w(h_0)int_0^T E(t,h_0)dt
       -int_0^T int_(h_0)^H w'(h)E(t,h)dhdt
       +r_0 int_0^T int_(h_0)^H w(h)D_0(t,h)dhdt
    <=int_(h_0)^H w(h)[E(T,h)-E(0,h)]dh
       +C_0 int_0^T int_(h_0)^H w(h)E(t,h)dhdt/h.     (HCE11)

Thus for `w=h^(-p)`, with any fixed p>C_0,

    H^(-p)int_0^T E(t,H)dt-h_0^(-p)int_0^T E(t,h_0)dt
       +(p-C_0)int_0^T int_(h_0)^H h^(-p-1)E dhdt
       +r_0 int_0^T int_(h_0)^H h^(-p)D_0 dhdt
    <=int_(h_0)^H h^(-p)[E(T,h)-E(0,h)]dh.            (HCE12)

In particular the terminal physical-time face is not adverse-free.
For a nonnegative physical-time test psi, replace the right side by

    psi(T)int w E(T)-psi(0)int w E(0)
                       -int_0^T psi'(t)int w E(t)dhdt,

and insert psi in all other integrals. Choosing psi(T)=0 leaves the
displayed `-psi'` term; it does not remove the time ledger.

If a separately justified native source/receiving debit is a positive
measure s(t,h), HCE10 becomes its counterpart with `-s`, and the right
sides of HCE11--12 acquire `int w ds`. No such live-source estimate
is asserted merely by writing this notation.

Along a prospective horizon `h=T-t`, HCE10 instead reads

    d E(t,T-t)>=r_0 D_0 dt-C_0 E(t,T-t)dt/(T-t).

Consequently, with both endpoint times retained,

    h_0^(-C_0)E(T-h_0,h_0)
       >=T^(-C_0)E(0,T)
            +r_0 int_0^(T-h_0)(T-t)^(-C_0)D_0(t,T-t)dt.
                                                               (HCE13)

An actual source subtracts its correspondingly weighted integral.
This is a precise conditional communication interface: a positive
coarse birth would contradict a sufficiently small WEIGHTED fine
face. The required fine face is not furnished by HCE10 alone.

## 6. Superpolynomial birth accuracy does not settle the fine face

For two distinct point births the normalized observer separation
`D_h=|S_h^(-1)(z_1-z_0)|` tends to infinity at least as a positive
multiple of h^(-1/sigma). The hard-cap noise has an exponential
moment in every fixed direction and hence an exponential norm tail
after a finite coordinate union. The nearest-birth classifier has
error at most `C exp(-cD_h)`. Binary entropy is therefore bounded by

    E(0,h)<=C(1+D_h)exp(-cD_h).                       (HCE14)

Every fixed power-weighted birth integral is finite and
`h^(-p)E(0,h)->0`. The same conclusion holds for separated compact
birth supports in the corresponding normalized metric.

It is false that this property propagates from the scalar differential
inequality alone. Let f be smooth, positive, bounded by log 2, and
superpolynomially small at zero, for example a small multiple of
`exp(-h^(-beta))`. Then

    E_*(t,h)=f(t+h)[h/(t+h)]^(C_0)                   (HCE15)

satisfies EXACTLY `(partial_t-partial_h)E_*=-C_0 E_*/h`.
Its birth is superpolynomial, but for every fixed t>0 its fine behavior
is a positive constant times h^(C_0). Therefore `h^(-p)E_*` diverges
when p>C_0. This is a calibration of the CURRENT INEQUALITY, not an
example of a native kinetic law or a counterexample to the target.

## 7. Native order and the growing-hinge distinction

At every native classical stage the physical law and immutable bit must
be the original CPB history (or another explicitly proved exact-kinetic
history), with the same receiving and exit convention. A velocity-only
winner law with `X'!=V` adds an actual transport-error current; HCE10
cannot be assigned to it solely because its jump row has the same bounds.

The observer parameters are fixed structurally. The native alpha, a
positive fine floor h_0, and every entropy regularization are fixed
before the classical j limit. The alpha limit comes afterward. A
stage-dependent h_0(j) chosen from the smoothness of W_j does not give
a rate in that required order. The sharp modulus at a polynomial
floor has `h_0^alpha` close to one, so it does not automatically make
the immutable-bit Shannon loss a positive power smaller than
`h_0^(C_0)`. Stagewise recovery of W_j is not this missing estimate.

The following existing sources were read completely to identify that
interface rather than replace it:

- NPF31, `../../2026-11-18-late-continuation/notes/native_power_law_fine_floor.md`,
  blob `d44cd255e1b42db325046ea44cac471035b684b2`;
- FGH30, `../../2026-11-18-afternoon-continuation/notes/forecast_native_growing_power_faces_and_dilation_residual.md`,
  blob `e61dc208dbad20ff12859e70775cae676b2cba4b`.

NPF's polynomial fine floor uses a different loss: the q-th power of
the nonnegative raw hinge `delta^(-1)dist(W,[a,a+1-delta])`, with
`q~log(1/alpha)` and `delta~alpha log(1/alpha)`. An interval can cover
all good raw values at polynomial resolution and give EXACT zero
hinge loss, while the Shannon bit risk need not vanish at that rate.
The NPF fine-face theorem cannot simply be relabeled as a Shannon
fine-face theorem.

HCE3 does extend the IMMUTABLE-label current mechanism to a nonnegative
homogeneous concave Bayes perspective whose first variations are
nonnegative: replace f_i by its genuine nonnegative decision losses.
The same negative current is proportional to that Bayes risk, with
the same C_0. But a LIVE raw hinge is a different calculation.
For `ell_a=c_q A_a(W)^q`, its product with an observer test has the
actual jump cross term `int q Delta ell_a Delta K`. RHI/FGH's favorable
drift of A_a does not delete this term. Their exact receiver Fenchel
identity produces inverse powers of the kernel ratio. HLC's paired
logarithmic Hessian does not alone bound those inverse powers: its
first score is still unbounded. A valid application to that live loss
must retain and pay the cross term together with its original source
and convex receiving reserve. That is the next concrete obligation.

## 8. Outcome

HCE10 is a same-law, all-mark COMPLETE-current estimate for the causal
hard-cap observer, with explicit positive vertical dissipation and a
finite structural E/h loss. HCE11--13 retain all time and age faces.
The required native fine-rate or a full live-hinge/source extension
remains open. Neither a bare E/h bound, superpolynomial birth accuracy,
nor arbitrary power age weights alone establish communication.
