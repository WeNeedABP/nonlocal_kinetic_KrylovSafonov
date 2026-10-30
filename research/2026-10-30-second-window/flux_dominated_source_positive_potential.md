# A positive velocity potential with a phase-dominated conjugated source

Date: 2026-10-30. Author: /root/fractional_flux; stable-tail modification
suggested independently by /root/age_entropy in this window.
Status: written proof, independent audit requested. All orders, d=1.
The critical transport current is retained. No spatial regularity theorem
or exclusion of the limiting spatial label is claimed.

## 1. The exact gain over BPF

Fix 0<sigma<2 and lambda<=k(t,x,v,w)<=Lambda with increment evenness.
Use the generator and c_sigma of the inherited BPF statement, and put
c=lambda/2 and a=2-sigma. For every fixed R>0 we construct a positive
probability velocity kernel p_R, a potential rho=p_R*_v mu, a scalar
coefficient a_R bounded above and below by positive structural constants,
and a signed scalar coefficient c_R with |c_R|<=C R^(-sigma), such that

    partial_t rho+partial_x j
          =B_R(a_R rho)+c_R rho,
    j=p_R*_v(v mu),                                   (DSP1)

whenever mu is a finite nonnegative actual kinetic occupation satisfying
the original homogeneous forward equation. All formulas hold locally
in spacetime, with endpoint or genuine external-source measures retained
if the original equation contains them. The operator B_R is a FIXED
translation-invariant symmetric positive jump operator. Its kernel is
comparable to |w|^(-1-sigma) on |w|<=R and has finite large-mark mass.

The construction preserves the exact spacetime projection:

    pi rho=pi mu.                                     (DSP2)

If two actual colors satisfy mu_i=chi_i(t,x)mu and have the same original
phase row, then rho_i=chi_i rho and they satisfy (DSP1) with the SAME
a_R and c_R, and j_i=chi_i j. No conditional-row identification is claimed
for recent cohorts whose history weights change the relaxed original row.

The new assertion compared with BPF is domination of the CONJUGATED
signed source by rho itself, rather than only domination of its spacetime
projection by pi mu. It is obtained using exactly the same p_R in the
potential, current and source convolution.

## 2. The probability potential

Let j_a have Fourier transform (1+eta^2)^(-a/2), as in BPF. For r>=1
let ell_r(v)=exp(-|v|/r)/(2r), the exponential resolvent density. Define

    h_sigma(v)=integral_1^infinity sigma r^(-1-sigma)ell_r(v)dr,
    p(v)=(j_a(v)+h_sigma(v))/2,
    p_R(v)=R^(-1)p(v/R).                              (DSP3)

Both mixture weights and component densities have mass one, so h_sigma
and p are probability densities. Direct substitution u=|v|/r gives,
for v!=0,

    h_sigma(v)=(sigma/2)|v|^(-1-sigma)
                         integral_0^|v| u^sigma exp(-u)du.

Consequently h_sigma is comparable, above and below, to
(1+|v|)^(-1-sigma), with constants depending only on sigma. It is positive
and bounded near zero. The potential p has the Bessel singularity at zero
when that singularity is present, and has stable polynomial tails.

This deliberate heavy tail means p has INFINITE second moment for every
0<sigma<2. The finite-variance estimate in
flux_velocity_observation_covariance.md cannot be applied to p.

## 3. Kernel comparisons, including the BPF scalar correction

The following pointwise comparisons hold almost everywhere:

    p*p<=C p,     p*h_sigma<=C p,
    p*j_a<=C p,   p*b_a<=C p.                         (DSP4)

Here b_a is exactly the scalar correction probability from BPF4.
These statements need no property of the prior mu.

For completeness, h_sigma*h_sigma<=C h_sigma follows by splitting the
convolution into |u|>=|v|/2 and |v-u|>=|v|/2, using its polynomial upper
and lower bounds and total mass one. The polynomial bound also gives
h_sigma(v-u)<=C h_sigma(v)(1+|u|)^(1+sigma). The Bessel probability has
all polynomial moments by its Gaussian/gamma mixture, so
j_a*h_sigma<=C h_sigma.

The Bessel semigroup identity gives j_a*j_a=j_(2a). Near zero, elementary
bounds from the same heat mixture give, for any b>0,

    j_b(v) comparable to |v|^(b-1),       0<b<1;
    j_1(v) comparable to log(e/|v|);
    j_b(v) bounded above and below,       b>1,

on 0<|v|<=1, with the stated lower bound for b>1 on that compact set.
They follow by splitting the heat integral at s=|v|^2 and s=1 and
substituting s=|v|^2 u on its small-time part. For |v|>=1 the heat
integral gives exponential decay up to polynomial factors; the elementary
inequality s+v^2/(4s)>=|v| suffices after allocating half the exponent
to an integrable remainder. Thus j_(2a)<=C(j_a+h_sigma) globally.

The BPF formula for b_a can be rewritten without an asymptotic theorem:

    b_a(v)=integral_1^infinity sigma r^(-1-sigma)j_(a,r)(v)dr
          =sigma |v|^(-1-sigma) integral_0^|v| u^sigma j_a(u)du.

For |v|>=1, the finite sigma-moment of j_a bounds b_a by C h_sigma.
For |v|<=1, the preceding three small-argument cases bound it by C j_a.
Hence b_a<=C p. Expanding p*p and applying these comparisons proves
all of (DSP4). Rescaling preserves their constants.

## 4. The added potential has positive scalar collision structure

Distributionally,

    ell_r''=r^(-2)(ell_r-delta_0).

Let

    g_sigma(v)=integral_1^infinity sigma r^(-3-sigma)ell_r(v)dr,
    kappa_sigma=integral g_sigma=sigma/(sigma+2).

Then

    h_sigma''=g_sigma-kappa_sigma delta_0,
    0<=g_sigma<=h_sigma.                             (DSP5)

Thus h_sigma'' is the convolution kernel of a positive symmetric
finite-rate jump generator. The delta term is essential; the false
pointwise assertion |h_sigma''|<=C h_sigma is not used.

BCT3 already gives that j_a'' is the kernel, in distributional form,
of a positive symmetric jump generator with small-mark order sigma.
Explicitly, with u=sigma/2,

    psi_u(x)=x(1+x)^(u-1),
    j_a'' has Fourier multiplier -psi_u(eta^2),

and its positive jump density b_sigma is the Gaussian mixture with
positive mixing measure exp(-s)[u s^(-1-u)+s^(-u)]ds/Gamma(1-u).
Therefore p'' is the jump generator with density

    b_tilde_sigma(w)=(b_sigma(w)+g_sigma(w))/2.

Define B_R to have density R^(-1-sigma)b_tilde_sigma(w/R).
Then

    partial_vv p_R=R^(sigma-2) B_R                  (DSP6)

as convolution operators. Positivity, evenness, finite tail mass and
the stated small-mark comparability follow directly. No positivity of
the full conjugated transport operator is asserted.

## 5. Modified positive flux before conjugation

BPF gives

    L_k^*mu=partial_vv Q_old+F_old,
    Q_old=c c_sigma R^(2-sigma)j_(a,R)*mu+Q_res,
    0<=Q_res<=(Lambda-c)C_G R^(2-sigma)j_(a,R)*mu.

Set

    Q=Q_old+c c_sigma R^(2-sigma)h_(sigma,R)*mu,
    F=F_old-c c_sigma R^(2-sigma)h_(sigma,R)''*mu.

The original identity L_k^*mu=partial_vv Q+F is unchanged. With
rho=p_R*mu, it has Q=A_R rho and

    2c c_sigma R^(2-sigma)<=A_R
      <=[2c c_sigma+2(Lambda-c)C_G]R^(2-sigma).        (DSP7)

This follows because the added baseline is exactly
2c c_sigma R^(2-sigma)rho and j_(a,R)*mu<=2rho.
Define a_R=R^(sigma-2)A_R.

## 6. Domination of the exact conjugated source

We prove

    |p_R*F|<=C R^(-sigma)rho                       (DSP8)

as measures in the full phase variables. All comparisons below are
positive-kernel comparisons, so they remain valid after disintegration
over arbitrary singular spacetime marginals.

The scalar BPF correction is
c c_sigma R^(-sigma)(b_(a,R)-j_(a,R))*mu. Its p_R convolution is bounded
in total variation by C R^(-sigma)rho using (DSP4).

For the residual marks |w|>R, the departure rate is bounded by
2(Lambda-c)R^(-sigma)/sigma. Convolving its departure measure by p_R
therefore gives the same bound times rho. The receiving measure is bounded
by (Lambda-c) T_R*mu, where

    T_R(dw)=1_(|w|>R)|w|^(-1-sigma)dw
             <=C R^(-sigma)h_(sigma,R)(w)dw.

Thus its p_R convolution is also bounded by C R^(-sigma)rho by (DSP4).
No source-receiver symmetry of k was used.

Finally, (DSP5) gives the added correction exactly as

    c c_sigma R^(-sigma)
                        [kappa_sigma mu-g_(sigma,R)*mu].

After convolution by p_R, its total variation is bounded by
C R^(-sigma)rho, since g_sigma<=h_sigma and (DSP4) applies.
Adding these three estimates proves (DSP8). Write p_R*F=c_R rho with
|c_R|<=C R^(-sigma). Each summand has zero total velocity mass, so

    integral c_R(t,x,v)rho(t,x,dv)=0                 (DSP9)

on almost every spacetime fibre. This cancellation does not remove the
coefficient from a spatially smoothed entropy identity automatically.

## 7. Exact current, color compatibility, and what remains open

Convolution of the original forward equation now gives (DSP1), by
(DSP6) and (DSP7). The current is j=p_R*(v mu), not v rho.
For every compact velocity set it is locally finite without an initial
velocity moment: as |u| tends to infinity,
|u|p_R(v-u)=O(|u|^(-sigma)) uniformly for v in that set, and near
u=v the Bessel factor |u-v|j_(a,R)(v-u) is bounded.

On a monokinetic original fibre mu=m delta_b,

    rho(v)=m p_R(v-b),       j(v)=b rho(v).

The full velocity support of rho still does not create independent
transport directions. This is exactly the BCT obstruction, retained
rather than hidden by the new source estimate.

Every operation in the construction acts in velocity at fixed (t,x).
Consequently the displayed common-color identities and the use of the
same a_R,c_R follow before any limiting operation whenever the original
spatial label and phase row satisfy the stated premise.

The result supplies a scalar-positive collision operator and a bounded
phase reaction on the same potential. A communication or entropy theorem
for the NONSTANDARD current p_R*(v mu), with the exact pair relation
rho=p_R*mu and the original ancient field, remains to be proved.
In particular, replacing this current by v rho would change the equation.

## 8. Reusable interfaces and provenance

Inherited BPF supplies the positive small-mark Taylor flux and scalar
Bessel correction; BCT supplies positivity of j_a''. The new tail mixture,
sub-convolution comparisons, modified flux and full phase source domination
are proved above. The heavy-tail suggestion came from /root/age_entropy;
the exact exponential-mixture construction and all displayed calculations
were made by /root/fractional_flux in this file.

Next analyze a spatial entropy estimate for (DSP1) using (DSP8), (DSP9)
and the actual field, or add an independently paid finite-variance
observation to its heavy-tail potential. Such a second observation changes
the exact flux/source relation and must be computed, not identified by
analogy with VOC.
