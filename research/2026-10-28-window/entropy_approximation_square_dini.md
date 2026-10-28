# Actual adjoint entropy under a square-Dini remainder

Date: 28 October 2026. Author: `/root/entropy_approximation`.
Status: complete auxiliary proof, author checked; independent review requested.
This is a proper-class extension, not a solution of the unrestricted target.
The actual process and its generator are never replaced by a factorized process.

## EAD1. Statement and exact new hypothesis

Use FRA1's actual conservative kinetic semimartingale, stable normalization,
zero symmetric-truncation drift, finite initial beta moment, and fixed physical
interval [0,T]. Write sigma=2s in (0,2), and nu(dw)=c|w|^(-d-sigma)dw.
Its actual even multiplier k(t,z,w) lies in [lambda,Lambda]. Suppose

    k(t,z,w)=<b(t,z),c(t,w)>_H+r(t,z,w),                 (EAD1.1)
    ||b||<=B, ||c||<=C, R_H=BC<infinity,

where H is a real separable Hilbert space, b,c are strongly measurable,
c is even in w, and r is measurable and even in w. No lower or upper
ellipticity bound is required for the factorized summand separately. The
FULL k is the actual elliptic multiplier. In particular |r|<=Lambda+R_H.
Let rho_t denote the actual phase probability law. Assume the law-dependent
square-Dini remainder budget

    E_R=integral_0^T integral rho_t(dz) integral
          |r(t,z,w)|^2 min(1,|w|^sigma) nu(dw) dt < infinity. (EAD1.2)

Then the actual phase-spacetime occupation is absolutely continuous and

    integral_0^T integral rho(t,z)log_+rho(t,z) dz dt
       <=C(1+E_R),                                    (EAD1.3)

with C depending on d,sigma,lambda,Lambda,R_H,T and the stated initial
moment. Stopped occupation and its physical-time-retaining spatial
projection inherit the uniform-integrability conclusions of FRA7.

Near zero the increment weight in EAD1.2 is proportional to |w|^(-d)dw,
or dr/r times spherical measure. It is not the finite Levy weight
(1 wedge |w|^2)nu(dw), and not the stronger unweighted nu-L2 condition.
The assertion is about the given actual law; E_R is evaluated on that law.

Sources inspected in full: FRA, HFA, THF, and ISS, respectively
`finite_rank_nonlocal_adjoint_entropy_20261027a.md`,
`hilbert_factorization_adjoint_entropy_20261027a.md`,
`time_dependent_hilbert_factor_entropy_20261027a.md`, and
`stable_copy_interval_score_source_check_20261027a.md`.
The new estimate is the remainder payment in EAD3--EAD5.

## EAD2. Source-checked copy estimate

Use FRA3's two-oblique probability convolution P_h, 0<h<=1, with density
g_h and fixed small slope b_1. Its second component alone has exponent

    (lambda/4) integral_0^h |eta-u xi|^sigma du.

This is a reflected additive isotropic kinetic stable law. Hou--Zhang,
*Heat kernel estimates for nonlocal kinetic operators*, arXiv:2410.18614v2,
4 December 2024, Theorem 1.1 and Remark 1.3, gives its global vertical
logarithmic score bound C h^(-1/sigma). The primary text was reopened at
https://arxiv.org/html/2410.18614v2 on 28 October 2026: assumption (1.4)
is satisfied by the constant isotropic multiplier; (1.10)--(1.14) identify
the additive kinetic law and match upper first-derivative and lower density
profiles; Remark 1.3 explicitly states the logarithmic derivative estimate.
No variable-state heat-kernel theorem or conjectured time-dependent
extension is used. Reflection and fixed stable amplitude rescaling preserve
the estimate. Convolution with the independent first component therefore
gives

    |grad_v g_h|<=L_h g_h,  L_h=C_0 h^(-1/sigma).        (EAD2.1)

Positivity gives the same score bound for p_h=P_h rho for every probability
rho. The constants may depend on the fixed copy parameters. They do not
depend on rho or the regularity of the actual multiplier.

## EAD3. A posterior-translation lemma with a squared label moment

Let rho be any probability on phase space and a(z) a bounded real label.
Set p=g_h*rho, q=g_h*(a rho), A=q/p. For a vertical shift e=(0,w), define

    J_h(a,w)=integral min(p(y),p(y+e))
                         |A(y+e)-A(y)|^2 dy.

Then

    J_h(a,w)<=C min(1,|w|^2 h^(-2/sigma))
                                      integral a^2 d rho.          (EAD3.1)

Proof. Conditional differentiation under the additive observation gives

    grad_v A(y)=E[(a-E[a|Y=y]) grad_v log g_h(Y-Z)|Y=y].

Conditional Cauchy--Schwarz and EAD2.1 imply

    integral p |grad_v A|^2 <=L_h^2 integral a^2 d rho. (EAD3.2)

If L_h|w|<=1, the score estimate for p gives
p(y)<=exp(L_h|w|)p(y+theta e)<=e p(y+theta e), 0<=theta<=1.
The fundamental theorem of calculus, Jensen along the segment, and
translation of y therefore imply

    J_h(a,w)<=e |w|^2 L_h^2 integral a^2 d rho.

For every shift, without a density-ratio bound,

    J_h(a,w)<=2 integral p A^2+2 integral p(y+e) A(y+e)^2 dy
             <=4 integral a^2 d rho.

Combining the two regimes proves EAD3.1. This proof applies to arbitrary
atomic or singular priors. The squared moment is that of the original
label a, not its supremum. The label is frozen while h is varied.

## EAD4. Integration in copy time produces exactly the logarithmic weight

For 0<u<=1 and 0<sigma<2,

    integral_0^1 min(1,u^2 h^(-2/sigma)) dh
      =u^sigma + [sigma/(2-sigma)](u^sigma-u^2)
      <=[2/(2-sigma)]u^sigma.                         (EAD4.1)

For u>=1 the integral is at most one. Apply EAD3.1, for each fixed
physical time t and physical increment w, to the label a(z)=r(t,z,w).
Define R_h(t,y,w)=P_h(r(t,.,w)rho_t)(y)/p_h(t,y). Tonelli gives

    integral_0^T integral_0^1 integral nu(dw) integral
       min(p_h(y),p_h(y+(0,w)))
       |R_h(y+(0,w),w)-R_h(y,w)|^2 dy dh dt
       <=C E_R.                                     (EAD4.2)

The coefficient label and the physical increment have not been identified
with an independent auxiliary jump. EAD3 pays their diagonal directly.
This is why no additional summation over hidden increment labels appears.

## EAD5. The original entropy rectangle closes

Let

    B_h(t,y)=P_h(b(t,.)rho_t)(y)/p_h(t,y),
    k_h(t,y,w)=<B_h(t,y),c(t,w)>+R_h(t,y,w).

It is the conditional mean of the FULL multiplier k, and consequently
lambda<=k_h<=Lambda. For arbitrary measurable k the same smoothed forward
identity as FRA3.4 holds:

    (partial_t+v.grad_x)p_h
       =L^*_(k_h-lambda/2)p_h
          +(lambda/4)(L_(D_1(h))+L_(D_2(h)))p_h.        (EAD5.1)

To verify this without factorization, write the convolved jump flux at
each fixed w as P_h(k(t,.,w)rho_t)=p_h k_h(t,.,w), then use the exact
transport commutator of FRA3.3. Boundedness and centered differences
justify Fubini at every h>0. The actual generator has not been altered.

FRA2.2 bounds the adverse logarithmic entropy term by C/lambda times

    integral nu(dw) integral min(p_h,p_h') |k_h'-k_h|^2.

Split the difference in EAD1.1 and use |a+b|^2<=2|a|^2+2|b|^2. The
factor contribution is bounded by

    2 C^2 integral nu(dw) integral min(p_h,p_h')
                                                ||B_h'-B_h||_H^2.

Its bound by the Hilbert Q energy, the small-first-leg inequality, and
absorption into the positive second-oblique entropy dissipation are
exactly HFA2, with the harmless extra factor 2. Choose b_1 once in terms
of R_H and the stable parameters. The frozen-physical-time vector
two-solution identity pays the integrated remaining factor energy by
C R_H^2 T. It never differentiates b or c in physical time. THF therefore
allows both factors' stated arbitrary time dependence.

The residual contribution, after integration in t and h, is at most
C E_R by EAD4.2. All other entropy edges are FRA6's: an integrable
C(1+|log h|) initial bound, a uniform lower entropy bound from the spare
positive moment, and the bounded h=1 density. Their constants do not
depend on E_R or coefficient derivatives. Thus for every h_0>0,

    integral_0^T integral p_(h_0) log_+p_(h_0) <=C(1+E_R).

For the weak-law justification, first fix h_0>0 and regularize the
logarithm as in FRA6/THF4. Choose the scalar reference multiplier
k_ref(t,w)=integral k(t,z,w)rho_t(dz), which is even and elliptic, and
the reference factor vector b_ref(t)=integral b(t,z)rho_t(dz). The
reference residual is the corresponding average of r. Fixed-h weighted
operator norms require only the FULL bounded even multiplier and the
bounded factors; they do not require E_R to control a physical derivative.
The reference residual also satisfies the Jensen bound for EAD1.2.
Send the low-density regularization to zero before h_0 tends to zero.
No time derivative of k_ref, b_ref, or r is introduced. Nonnegative
dissipations pass by Fatou and the integrated residual by EAD4.2.
The moment and uniform entropy bounds now give absolute continuity and
EAD1.3 exactly as in FRA7.

## EAD6. A pointwise sufficient class and rescaling

A transparent sufficient assumption is

    sup_(t,z) integral_(|w|<1) |r(t,z,w)|^2 |w|^(-d)dw <=D^2. (EAD6.1)

Together with |r|<=M=Lambda+R_H, it gives E_R<=C T(D^2+M^2).
For example, arbitrary even measurable a(t,z,w), |a|<=1, times an
envelope eta(|w|) is allowed when integral_0^1 eta(u)^2 du/u<infinity.
This includes eta(u)=[log(e/u)]^(-p) for p>1/2. No continuity in any
physical variable or angular increment direction is required.

At an intrinsic velocity dilation ell in (0,1], the remainder becomes
r_ell(t,z,w)=r(t_0+ell^sigma t,z_0 o delta_ell z,ell w). Its weighted
increment square norm obeys

    integral |r_ell|^2 min(1,|w|^sigma)nu(dw)
      =c integral_(|u|<ell) |r(u)|^2 |u|^(-d)du
        +c ell^sigma integral_(|u|>=ell) |r(u)|^2 |u|^(-d-sigma)du
      <=C(D^2+M^2).                                  (EAD6.2)

The last inequality splits the second integral at one and uses
(ell/|u|)^sigma<=1 on ell<=|u|<1. Galilean shifts change only the base
variables. The Hilbert factor bound is unchanged by these rescalings.
Thus the added class has a uniform entropy input at every small kinetic
scale. A complete classical Hölder corollary must still carry this
condition through the existing original-coefficient approximation and
hitting/covering closure; that corollary is not silently asserted here.

## EAD7. What this does and does not pay

The theorem permits an occupation-dependent remainder criterion and
arbitrary nonfactorized behavior on any fixed exterior increment region.
It retains actual coefficients, actual occupation, and physical time.
It does not show that a general bounded measurable multiplier admits a
factorized summand with finite E_R. Approximation under the finite measure
(1 wedge |w|^2)nu is inadequate near zero: EAD1.2 requires the stronger
critical logarithmic weight. A single-kernel obstruction to that inference
is given in the companion approximation note. Neither obstruction is an
irregular kinetic classical solution or a refutation of the exact target.
