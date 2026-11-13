# Nonlocal power current controlled by a markwise convex coefficient defect

Date: 2026-11-13 UTC. Author: `/root/current_bound`.
Abbreviation: **NPD**.
Status: written auxiliary lemma and actual-law identity; independent audit requested.
This proves the first coefficient-energy step of a nonlocal Hao–Zhang-type
argument. It does **not** give a common-channel scale telescope, GAC8, or the
authoritative Hölder estimate.

## 1. Exact target connection and provenance

The target is unchanged in `docs/research/TARGET.md`. We seek a uniform
occupation estimate or the actual heterogeneous-current bound GAC8; either
would require additional work beyond this note.

Inputs inspected:

- `research/2026-10-30-second-window/age_hao_zhang_primary_rectangle_reconstruction.md`,
  Git blob `21d444640e21f14562faea66169944a3793e6160`: local matrix-label
  mechanism and the four required interfaces.
- `research/2026-11-08-endpoint-communication/notes/coefficient_risk_potential_and_mark_diagonal.md`,
  Git blob `3da9aa7a228c9cd3232f34c7d77ee283fad1c1c5`: physical mark diagonal.
- `research/2026-11-09-signed-current/notes/coefficient_risk_refit_and_time_switch_test.md`,
  Git blob `14c9dacc02e6e0e34e5cca846a994f94bd2bdc65`: a frozen coefficient
  must not be differentiated in physical time without its actual variation.
- LFB v2, Git blob `c70dd6a3dca90da8b3718f11048982872a779bbe`, and GAC v2,
  Git blob `369338011ea2f0a62edd4920776cbb9245f73264`: the current target
  interfaces and their same-law restrictions.

Primary source checked on 13 November 2026:
Z. Hao and X. Zhang, *Harnack estimates for nondivergence kinetic equations*,
arXiv:2609.15534v1 (14 September 2026), Section 2.1, specifically Lemmas
2.3–2.5 and Theorem 2.7,
<https://arxiv.org/html/2609.15534v1>.
The source treats a local Brownian kinetic process and a finite matrix label.
The nonlocal pair inequality below is derived directly here, not attributed
to that source.

## 2. A pair inequality without an assumed density-ratio bound

Let `1<gamma<2`, `0<lambda<=Lambda`, and `0<=theta<lambda`.
For `p>0`, `q=ap` with `a in [lambda,Lambda]`, define

    Phi_gamma(p,q)=q^2 p^(gamma-2).

For `Y=(p,ap)` and `Y'=(p',a'p')`, let

    D_gamma(Y,Y')=[grad Phi_gamma(Y')-grad Phi_gamma(Y)] dot (Y'-Y).
                                                               (NPD1)

This is the symmetric Bregman defect. It is nonnegative, since Phi is
convex on `p>0` for `1<gamma<2`. Put

    R=(Lambda-theta)/(lambda-theta),
    C_gamma=gamma^2 R^2/[2(2-gamma)(lambda-theta)].

Then

    [-gamma (p'^(gamma-1)-p^(gamma-1))
             ((a'-theta)p'-(a-theta)p)]_+
       <= C_gamma (gamma-1) D_gamma(Y,Y').                (NPD2)

The constant is bounded as gamma decreases to one, with the structural
ellipticity gap fixed. In particular the right side has a genuine
`gamma-1` factor. No bound on `p'/p` is an assumption.

### Proof of the convexity and quantitative defect

Along an affine segment in `(p,q)`, write `a=q/p`. If dots denote the
segment derivative, direct differentiation gives

    d^2 Phi_gamma/dt^2
      =p^gamma [2 adot^2
           +4(gamma-1) a adot (pdot/p)
           +gamma(gamma-1)a^2(pdot/p)^2]
      =p^gamma [2(2-gamma)/gamma adot^2
           +gamma(gamma-1)(a pdot/p+2 adot/gamma)^2].     (NPD3)

This proves convexity. The symmetric defect equals the integral of this
second derivative along the segment. For
`p_t=(1-t)p+t p'`,

    adot_t=(p p'/p_t^2)(a'-a).                           (NPD4)

The pair expression in (NPD2) is symmetric under exchange of the two
endpoints, so assume `p' >= p`. It is nonpositive unless

    (a'-theta)p' < (a-theta)p.

In the only case requiring an estimate, therefore,

    1 <= p'/p < R,
    (lambda-theta)(p'-p) < p(a-a').                      (NPD5)

Thus `a>a'`. Concavity of `r^(gamma-1)` gives

    0 <= p'^(gamma-1)-p^(gamma-1)
          <=(gamma-1)p^(gamma-2)(p'-p).

Also

    (a-theta)p-(a'-theta)p'
       =p(a-a')-(a'-theta)(p'-p) <=p(a-a').

Combining these with (NPD5) bounds the positive pair expression by

    gamma(gamma-1)/(lambda-theta) p^gamma(a-a')^2.       (NPD6)

On the same segment, `p_t>=p` and `p p'/p_t^2>=p/p'>=1/R`.
Integrating the first square in (NPD3) consequently yields

    D_gamma(Y,Y')
      >=[2(2-gamma)/(gamma R^2)]p^gamma(a-a')^2.         (NPD7)

Equations (NPD6) and (NPD7) prove (NPD2). If `p=p'`, the left side
vanishes. No limiting endpoint division is used.

The density-ratio restriction in (NPD5) follows from positivity of the
physical current. It is not a global comparison of actual densities.
This avoids the invalid attempt to dominate the full coefficient square
by `(p^gamma+p'^gamma)(a-a')^2` uniformly at arbitrary density ratios.

## 3. Application to one actual even-row kinetic law

Let `sigma in (0,2)` and `nu(dw)=|w|^(-d-sigma)dw` on `R^d`.
Let `(X_s,V_s)` be an **actual** conservative kinetic process with
`dX_s=V_s ds` and predictable increment-even row `k_s(w)` satisfying
`lambda<=k_s(w)<=Lambda`. The row may depend on the full past. Assume
its usual compensated martingale formula holds for smooth bounded tests.
No Markov uniqueness assertion is made here.

Set `Z_s=(X_s-sV_s,V_s)` and `L_s w=(-s w,w)`. Its marginal and coefficient
measures are

    mu_s=Law(Z_s),
    Q_(s,w)(A)=E[k_s(w) 1_{Z_s in A}].

Choose jointly measurable Radon–Nikodym versions; the assertions are only
required for `ds nu(dw)`-almost every `(s,w)`. In distributional form,

    partial_s mu_s=(1/2) int delta^2_(L_s w) Q_(s,w) nu(dw).       (NPD8)

For a fixed terminal time `t>s`, let `K_(s,t)^theta` be the independent
additive stable kinetic future-copy law, whose characteristic function is

    exp[-theta int_s^t int (1-cos(xi dot L_r w))nu(dw)dr].

Thus `partial_s K=-(theta/2)int delta^2_(L_s w)K nu(dw)`.
Let `R_epsilon` be any fixed strictly positive smooth probability mollifier
on `R^(2d)` whose first two derivatives are integrable and bounded. It is
held fixed during all derivatives below. Define

    P=mu_s*K_(s,t)^theta*R_epsilon,
    Q_w=Q_(s,w)*K_(s,t)^theta*R_epsilon,
    a_w=Q_w/P in [lambda,Lambda].

At fixed positive epsilon, convolution of (NPD8) gives the exact identity

    partial_s P=(1/2) int delta^2_(L_s w)(Q_w-theta P)nu(dw).     (NPD9)

This is a forward physical derivative at fixed terminal t; it never
differentiates `k_s(w)` in time. The independent fixed mollifier creates
no generator error. Paired small marks are retained, as are all large
marks.

For `E_gamma(s,t)=int P(z)^gamma dz`, symmetric integration by parts gives

    partial_s E_gamma
      =-(gamma/2)int int
          [P(z+L_s w)^(gamma-1)-P(z)^(gamma-1)]
          [(a_w(z+L_s w)-theta)P(z+L_s w)
                     -(a_w(z)-theta)P(z)] dz nu(dw).     (NPD10)

Apply (NPD2) to every pair. With
`Y_w(z)=(P(z),Q_w(z))`, one obtains the **actual-law inequality**

    partial_s E_gamma
      <=[C_gamma(gamma-1)/2]
          int int D_gamma(Y_w(z),Y_w(z+L_s w)) dz nu(dw). (NPD11)

The inequality is valid with the right side extended nonnegative. On finite
symmetric mark annuli it is an ordinary finite integral identity. Under an
integrable full defect it passes to the full row by dominated convergence
on the signed left side and monotone convergence on the right.

For completeness, the signed identity itself is legitimate at fixed
mollifier: Taylor's formula and the integrable second derivatives of the
mollifier bound the small-mark part in L1 by `C|w|^2`; the full large-mark
rate is finite. The same estimates hold in L-infinity. On compact physical
time intervals, P is therefore absolutely continuous in L1, uniformly
bounded, and the bounded derivative of `r^gamma` on its range justifies
the power chain rule. Spatial cutoffs can first be inserted and removed
using these L1 bounds. These arguments do not assume a first velocity
moment or commute an unbounded free-flight generator with a semigroup.

The formula concerns the untransformed even row. A natural Doob row has
an odd part and requires its own previously established odd/tail ledger;
this note does not silently declare that row even. Likewise a killed,
reset, weighted or live-color population contributes its actual source,
exit or field terms in addition to (NPD9).

## 4. The precise auxiliary de Bruijn identity

Fix `s,t,epsilon,w`; freeze both incoming densities `P,Q_w` at this point.
Let `Pi_b^w` be the compound-Poisson convolution semigroup with generator

    J_w phi(z)=(phi(z+L_s w)+phi(z-L_s w)-2phi(z))/2.

Set `P_b=P*Pi_b^w`, `Q_b=Q_w*Pi_b^w` and

    V_w(b)=int Phi_gamma(P_b,Q_b).

Since numerator and denominator undergo this **same** auxiliary channel,
convexity and symmetric integration give

    -V_w'(b)=(1/2)int
       D_gamma((P_b,Q_b)(z),(P_b,Q_b)(z+L_s w)) dz >=0.   (NPD12)

Consequently (NPD11) is equivalently

    partial_s E_gamma <=C_gamma(gamma-1)
                              int [-V_w'(0)]nu(dw).    (NPD13)

The value satisfies `0<=V_w(0)<=Lambda^2 E_gamma` for every w. This is
one bounded coefficient potential **per mark**, not a finite total potential
under the infinite Lévy measure.

The derivative in (NPD12) belongs to the w-specific channel. Replacing it
by the derivative under one common full stable observation inserts an
independent new mark, producing a double integral. Such a replacement is
not made here. The continuous-time coefficient in (NPD8) is also not held
fixed across physical times; only the auxiliary calculation freezes it.

## 5. Earliest remaining obligation and next test

The new supported result is the pair inequality (NPD2), and its actual
nonlocal physical-power reduction (NPD11). Both retain the exact sign,
the structural ellipticity gap, and the full physical mark diagonal.
The factor `gamma-1` survives without a global density-ratio assumption.

The next obligation is to control the **integrated diagonal defect** in
(NPD11) by one auxiliary potential of size `C E_gamma`, with a genuine
scale-difference telescope. A separate bound for each mark, or a sum with
constant proportional to the number of mark bands, does not suffice.

A proposed normalization `m_r(dw)` concentrated at `|w|~r^(1/sigma)`
necessarily changes the coefficient-label weighting with copy horizon r.
Its extra scale-selection term must be retained. The next concrete test is
an actual stationary product law with many disjoint annular coefficient
modes: it distinguishes a legitimate signed telescope from a generic
positive mark-energy bound that can accumulate once per scale.

No Hölder estimate, occupation density bound, actual communication theorem,
or GAC8/LFB22 estimate is claimed by this note.
