# Finite mark features for the passive action at one copy scale

Date: 2026-10-30. Author: /root/sharp_current.
Status: exact analytic lemma, author reconstructed; audit requested.
This pays a scale-selected OPERATOR approximation. It does not assert
a raw row approximation, an actual new process, or a telescoping
coefficient entropy budget.

## SPA1. Observation and current

Fix h>0 and r=h^(1/sigma). Let Q_h be a positive probability density
on phase space with the standard copy bounds

    |D_v Q_h|<=C r^(-1) Q_h,
    |D_v^2 Q_h|<=C r^(-2) Q_h,                         (SPA1.1)

and the bounded vertical-shift comparison

    Q_h(o+(0,u))<=C_M Q_h(o),       |u|<=M r.          (SPA1.2)

SFC/ISS supply these bounds for the repository's unrevealed kinetic
stable copy. Fix any hidden probability carrying a phase Z, a color
0<=F<=1 and an even multiplier lambda<=k(w)<=Lambda. The row and color
may depend on more hidden data than Z. Define

    p(o)=E Q_h(o-Z),
    m(o)=E[F Q_h(o-Z)]/p(o),
    R=E[(F-m(Z+G_h))^2],

with an independent copy G_h. The passive current is

    T_k=(1/2)E int k(w) nu(dw) int Q_h(g)
             [2F delta_w^2 m(Z+g)-delta_w^2(m^2)(Z+g)]dg. (SPA1.3)

All vertical differences here act on the observation. They do not
replace the live field by a conserved label in a physical product rule.

## SPA2. Exact finite-feature approximation

Choose 0<a<1<b and 0<ell<a/10. Partition the rescaled mark annulus
`a<|w|/r<b` into even pairs E_1,...,E_N. Each pair consists of a cell
of diameter at most ell r and its negative. One can arrange

    N<=C_d(1+b/ell)^d.

Choose any c in [lambda,Lambda], and put

    beta_j=nu(E_j)^(-1) int_(E_j) k(w)nu(dw),
    k_tilde(w)=beta_j on E_j,     k_tilde(w)=c otherwise. (SPA2.1)

Then k_tilde is even and remains in [lambda,Lambda]. It has the exact
finite Hilbert representation

    k_tilde(w)=c+<B,C(w)>_(R^N),
    B_j=beta_j-c,        C(w)=e_j on E_j, zero otherwise,

with ||B||<=sqrt(N)(Lambda-lambda) and ||C(w)||<=1.

For the SAME prior and SAME posterior m as (SPA1.3),

    |T_k-T_(k_tilde)|
       <= C(Lambda-lambda) h^(-1)
                [a^(2-sigma)+b^(-sigma)+ell a^(-sigma)]. (SPA2.2)

There is also a sharper color-risk version for the small and middle
marks:

    |T_k-T_(k_tilde)|
       <= C(Lambda-lambda) h^(-1)
          { R[a^(2-sigma)+C_b ell a^(-sigma)]+b^(-sigma)}. (SPA2.3)

Here C_b is the fixed copy translation constant on a bounded multiple
of the b-ball. No hidden-state derivative or mark regularity of k is
used. The outer tail in (SPA2.3) is not claimed to have a linear R
factor uniformly in b.

For any 0<zeta<1, choose

    a=zeta^(1/(2-sigma)),
    b=zeta^(-1/sigma),
    ell=c_d zeta a^sigma,

with c_d small. Then (SPA2.2) is at most
`C(Lambda-lambda) zeta/h`, and

    N<=C zeta^(-d[1/sigma+2/(2-sigma)]).               (SPA2.4)

The feature count is independent of the copy scale h.

## SPA3. Proof of the operator estimate

The quotient differentiation from (SPA1.1) gives

    ||D_v m||_infinity<=C/r,
    ||D_v^2 m||_infinity<=C/r^2,

and the same bounds for m^2. At a fixed hidden sample define

    A(w)=(1/2)int Q_h(g)
             [2F delta_w^2 m(Z+g)-delta_w^2(m^2)(Z+g)]dg.

A is even. Its size and mark derivative satisfy

    |A(w)|<=C min(1,|w|^2/r^2),
    |D_w A(w)|<=C/r.                                  (SPA3.1)

On each E_j the weighted row error has integral zero. Subtract A at
the cell center, using evenness for the negative member of the pair.
The middle-annulus contribution is at most

    C(Lambda-lambda) ell nu(a r<|w|<b r)
                       <=C(Lambda-lambda) ell a^(-sigma)/h.

The two omitted tails cost

    C(Lambda-lambda) r^(-2)int_(|w|<a r)|w|^2nu(dw)
                  <=C(Lambda-lambda)a^(2-sigma)/h,

and `C(Lambda-lambda)nu(|w|>b r)<=C(Lambda-lambda)b^(-sigma)/h`.
These estimates are uniform in the hidden sample, proving (SPA2.2).

## SPA4. Proof of the risk refinement

Let v(o)=Var(F|Z+G_h=o). Differentiating the posterior after centering
the hidden color gives

    |D_v m(o)|^2<=C r^(-2)v(o),
    |D_v^2 m(o)|^2<=C r^(-4)v(o).                     (SPA4.1)

For the second bound, use
`D^2m=E[(F-m)D^2Q/Q|o]-2(Dp/p)Dm` coordinatewise. Every kernel score
in this identity has the bound in (SPA1.1).
Since int p v=R, (SPA1.2) permits translations of these integrated
bounds over |u|<=b r with a factor C_b. In particular,

    int p(o)|m(o+u)-m(o)|^2do
                         <=C_b R |u|^2/r^2.

For |w|<=r, rewrite A using

    2F delta_w^2 m-delta_w^2(m^2)
      =2(F-m)delta_w^2m
          -|m(o+w)-m(o)|^2-|m(o-w)-m(o)|^2.

Cauchy--Schwarz, (SPA4.1) and bounded shifts prove
`E|A(w)|<=C R |w|^2/r^2`. This supplies the small-tail term in (SPA2.3).

For the middle-cell oscillation it is enough to use the unpaired
increment expression. Its mark derivative is

    2[F-m(o+w)]D_v m(o+w).

The identity

    E|F-m(o+w)|^2
       =R+int p(o)|m(o+w)-m(o)|^2do

holds with expectation over the hidden sample and independent copy;
the cross term vanishes after conditioning on o. Apply Cauchy--Schwarz
and the translated first bound in (SPA4.1). Uniformly for |w|<=b r,
the expected absolute derivative is at most C_b R/r.
Integrating along each cell's line segment proves its oscillation
bound and (SPA2.3). The coefficient row can remain correlated with
all hidden variables: only its uniform bound is used after taking
absolute values.

## SPA5. What can be frozen and what cannot

On one dyadic copy interval H<=h<=2H, choose the cells using
r=H^(1/sigma) and keep them fixed. The derivative bounds at h are
comparable, so the SAME finite labels beta_j work throughout the
whole interval, with (SPA2.2) bounded by C zeta/h.

When the interval moves to a different H, those labels average the
original row over DIFFERENT physical marks. There is no assumed
relation between the two resulting hidden vectors. Applying AHE's
posterior telescope separately on K disjoint dyadic intervals costs
K separate feature boundaries. The fact that each boundary is at
most C N does not turn their sum into a bound independent of K.

Equivalently, raw symbol regularity in the Fourier variable does not
differentiate the scale-selected coefficient labels in the auxiliary
noise parameter. They are different statements. The finite-feature
row in SPA2 is only an analysis device on the current original prior;
no actual evolution with this row, and no source control under such a
new evolution, has been supplied.

## SPA6. A mark-weight potential exposes the scale-motion term exactly

One may avoid a formal derivative of k(h^(1/sigma)u) by leaving every
raw mark fixed. Define

    W_h(w)=h min(1,|w|^2 h^(-2/sigma)),
    Q_h^mark=int W_h(w) int p_h(o)|E[k(w)|o]|^2 do nu(dw).

The weight has int W_h nu=C_(d,sigma), so Q_h^mark is uniformly bounded
by C Lambda^2. Differentiation at positive cutoffs has TWO terms:
the usual fixed-label posterior dissipation, and

    int partial_h W_h(w)
                    int p_h|E[k(w)|o]|^2 do nu(dw).   (SPA6.1)

For |w|>h^(1/sigma), partial_h W_h=1. For smaller marks it is
`(1-2/sigma)|w|^2 h^(-2/sigma)`, which is negative. Direct radial
integration gives

    int |partial_h W_h|nu = C_(d,sigma)/h.

There is no sign for (SPA6.1): its coefficient posterior varies with
w. Thus a bounded scale-selected potential alone leaves a logarithmic
scale-motion debit. No derivative of the raw coefficient was taken,
but its missing relation across marks has not disappeared.

The exact remaining opportunity is to control this debit, or the
equivalent dyadic feature boundaries, using the COMMON sharp field and
its spatial-label geometry. An unrestricted phase-density consequence
would also conflict with PTD's actual phase-singular examples; the
desired use must retain the extra sharp-field information.

Source interfaces read: AHE,
`../2026-10-28-continuation/row_angular_hilbert_remainder_entropy.md`,
blob bb5dd8a68045c68edd1230d1c2add19aca887eea; MCI,
`../2026-10-28-continuation/row_microscopic_complexity_implantation.md`,
blob c574a5832b4e02b3e6f9dd3d25353de359333894; and SFC/ISS copy bounds.
