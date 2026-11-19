# Concave jump dissipation pays a growing forecast metric

Date: 2026-11-19. Author: `/root/kinetic_mollification`.
Status: proved analytic lemma and conditional same-law stopped estimate;
independent audit requested. The metric/carre proposal and its critical
logarithmic schedule are due to `/root`. The decreasing future-source
offset and the detailed source-regularisation interface are developed here.

This improves the generic integrating-factor treatment in
`mollification_time_dependent_metric_ledger.md`, blob
`7fb970a2d57a90d7a02325c41ae86c4e880cdda2`. It uses an additional
positive jump reserve; it does not contradict that note's limitation
when only P<=U is used. A targeted repository search found SCM32 and
the older generic metric/concave-source ledgers, but no existing proof
of the precise gradient-ball estimate below. This is not an exhaustive
claim of novelty across every historical file.

## 1. A full-mark lower bound from one-sided quadratic support

Let U:R^d->[0,infinity) be differentiable at y and globally semiconcave
with coefficient Q>0, meaning

    U(y+z)<=U(y)+p.z+Q|z|^2,     p=grad U(y).          (C1)

Put

    P=|p|^2/(4Q),      u=U(y)+D,       D>0,
    phi(u)=u^beta,                    0<beta<1.       (C2)

Nonnegativity and (C1) at z=-p/(2Q) give P<=U(y). Let a physical
mark w shift the forecast coordinate by cw, with c!=0, and let the
actual even row q(w) have lower bound ell>0. Define the concavity
reserve by the full original mark integral

    Gamma_phi(y)=int [phi(u)+phi'(u)(U(y+cw)-U(y))
                         -phi(U(y+cw)+D)] q(w)nu(dw),
    nu(dw)=|w|^(-d-sigma)dw.                         (C3)

This is nonnegative. When finite, it equals
`phi'(u)L_q U-L_q phi(U+D)`; the one-sided and paired definitions
agree by increment evenness. Extended nonnegative values are allowed
in the purely analytic lower bound.

There is an explicit C_(d,sigma)>0 such that

    Gamma_phi >=C_(d,sigma) ell beta(1-beta)
            |c|^sigma Q^(sigma/2)
                    P^(2-sigma/2) u^(beta-2).          (C4)

Proof. If P=0 the claim is immediate. Otherwise set
`z0=-p/(2Q)`, so |z0|=sqrt(P/Q). For |z-z0|<=|z0|/2,
completing the square in (C1) gives

    U(y+z)<=U(y)-P+Q|z-z0|^2<=U(y)-3P/4.

For any such receiver the concavity remainder is at least

    [beta(1-beta)/2] u^(beta-2)(3P/4)^2.

Indeed the intervening scalar values are at most u, and
`-phi''(r)=beta(1-beta)r^(beta-2)>=beta(1-beta)u^(beta-2)`
there. The stable mass of this ball in z=cw is at least

    ell |c|^sigma |B_1| 2^(-d)(3/2)^(-d-sigma)
                                           |z0|^(-sigma).

Multiplying proves (C4), for example with the numerical prefactor
`(9/32)|B_1|2^(-d)(3/2)^(-d-sigma)`. The ball is an actual set of
full marks; no receiving coefficient or law is changed.

## 2. Exact metric charge and its absorption

For the pure-forecast envelope

    U(t,Y)=inf_(a,v)[g(t,a-c(t)v,v)+Q(t)|Y-a|^2],
    c(t)=T-t,                                       (C5)

at a spatial differentiability point and true contact,

    grad_Y U=2Q(Y-a),
    Q|Y-a|^2=P=|grad_Y U|^2/(4Q),
    partial_t U=T g+(Q'/Q)P.                        (C6)

This exact P, not the generic upper bound U, is used below. Let
`a(t)=(Q'/Q)_+`, `K(t)=|c(t)|^sigma Q(t)^(sigma/2)`, and suppose
the legitimately selected source row gives

    partial_t U+L_q U+R <= s(t)+a(t)P,       R>=0.    (C7)

The negative part of Q'/Q is favorable and may be retained instead.
For pure-Y native envelopes (C7) is the fixed-stage original source
comparison, with its full original receiving-curvature and contact-gap
reserve. It is first an a.e. semiconcave statement, not automatically
a statement along an arbitrary singular law.

Put `gamma=sigma/(2-sigma)` and `m=(4-sigma)/(2-sigma)`.
Young's inequality applied to (C4) yields

    beta a u^(beta-1) P
       <=(1/2)Gamma_phi
         +C_(d,sigma,beta,ell)
             a^m K^(-2/(2-sigma)) u^(beta+gamma).    (C8)

The exponents can be checked directly using
`r=2-sigma/2`, `r/(r-1)=m`, `1/(r-1)=2/(2-sigma)`.
The scalar height power is
`[(beta-1)r-(beta-2)]/(r-1)=beta+gamma`.
The constant is finite at each fixed beta in (0,1); no uniform
beta-to-one limit is asserted.

## 3. The decreasing future-source offset

A direct power of U+epsilon leaves the singular debit
`beta (U+epsilon)^(beta-1)s(t)`. It is unnecessary when s is a
deterministic nonnegative source majorant. Instead define

    D_epsilon(t)=epsilon+int_t^T s(r)dr,
    u_epsilon(t,Y)=U(t,Y)+D_epsilon(t).              (C9)

Its derivative cancels s exactly in (C7), and its positivity permits
the concave chain rule. Equations (C7)--(C9) give

    partial_t(u_epsilon^beta)+L_q(u_epsilon^beta)
        +beta u_epsilon^(beta-1) R+(1/2)Gamma_phi
       <=d_Q(t) u_epsilon^(beta+gamma),
    d_Q(t)=C a(t)^m K(t)^(-2/(2-sigma)).              (C10)

The genuine accumulated source has become the INITIAL height

    [U(0,Y0)+epsilon+int_0^T s(r)dr]^beta.           (C11)

It has not disappeared. The offset is deterministic and is evaluated
at the actual physical stopped time. It is not a future-conditioned
path quantity. Any deterministic positive error majorants can be
included in s before making this cancellation.

## 4. The critical logarithmic sharpening schedule

Take 0<T<=1, c=T-t, L(c)=log(e/c), and

    Q(t)=Q0 c^(-2-2/sigma) L(c)^p,
    p>(2-sigma)/sigma,                  Q0>0.        (C12)

Then

    a(t)=[2+2/sigma+p/L(c)]/c,
    K(t)=Q0^(sigma/2)c^(-1)L(c)^(p sigma/2).

Thus

    d_Q(t)<=C Q0^(-sigma/(2-sigma))
                    c^(-1)L(c)^(-p sigma/(2-sigma)), (C13)

which is integrable up to t=T because the logarithmic exponent is
strictly greater than one. This is the exact critical calculation.
A stronger power Q=Q0 c^(-rho), rho>2+2/sigma, also makes d_Q
integrable; the critical schedule records the smallest power obtained
by this particular estimate. Increasing Q0 decreases the metric
reaction by the displayed negative power.

In particular Q tends to infinity while the additional metric
reaction remains integrable. This is a genuine payment using the
concavity reserve, beyond the generic integrating-factor argument.

## 5. The same-law stopped estimate in its valid smooth scope

Suppose (C10) has been legitimately realized along an ACTUAL law with
the stated jump map and lower bound, either for a smooth source field
or by a source-preserving fixed-stage regularisation. Let tau be its
honest low-strip/source exit, with U<H before tau. Assume s is
integrable and put

    M=H+epsilon+int_0^T s(r)dr,
    D_Q(t)=M^gamma int_0^t d_Q(r)dr.

Before tau, u_epsilon^(beta+gamma)<=M^gamma u_epsilon^beta.
Dynkin applied with the integrating factor exp(-D_Q(t)) gives, for
theta<=t wedge tau,

    E[exp(-D_Q(theta))u_epsilon(theta)^beta]
       +E int_0^theta exp(-D_Q(r))
          [beta u_epsilon^(beta-1)R+(1/2)Gamma_phi]dr
       <=E[u_epsilon(0)^beta].                      (C14)

The endpoint is the literal postjump exit value. One does not replace
it by H. All coefficients and offset factors in that endpoint use
theta, not a later deterministic time. The integrable bound (C13)
makes (C14) uniform as the terminal truncation t<T tends to T.

For a true own zero birth and constant source s=C0, the unweighted
right bound is

    exp(D_Q(T)) (epsilon+C0 T)^beta.                 (C15)

This is a concave-power height budget. It is weaker than O(T) as
T decreases when beta<1; no rare-cohort gain is inferred from it.
The epsilon limit can be taken by the standard nonnegative/Fatou
argument wherever the actual source realization and endpoint passage
have been supplied. There is no epsilon^(beta-1)C0 blowup after (C9).

## 6. The exact nonsmooth regularisation interface

The gradient identity (C6) holds for the UNSMOOTHED envelope at its
differentiability points. If one first mollifies U, the metric source
contains the average of the contact cost P. It is NOT in general
`|grad U_eta|^2/(4Q)`. Gradient variance is an extra positive term.
For example, a concave cusp can have opposite limiting gradients
whose average is zero. Applying (C4) only to the average gradient
does not pay that variance.

The valid order for this proposal is therefore:

1. establish (C10) for u_epsilon^beta at the unsmoothed Alexandrov
   points, including its locally L1 full nonlocal operator;
2. at a FIXED t<=T-delta and epsilon>0, regularise that transformed
   function, not U followed by an unproved gradient substitution;
3. retain the exact positive extremal Jensen defect and then apply
   the SCM32 uniform semiconcave smoothing estimate;
4. construct/evaluate the actual selected row for the regularised
   transformed function, with its true stop and full receivers.

For step 1, on the fixed truncated interval the transformed field is
nonnegative, bounded when g is capped, locally time Lipschitz and
semiconcave with a finite coefficient at most
`Q beta epsilon^(beta-1)`. The semiconcavity/BV argument gives local
L1 of its negative fractional part; bounded tails give Fubini.
The positive costs in (C10) are locally L1 by the source inequality
and nonnegativity. For step 2, all these fixed-stage constants are
finite. SCM32's simpler bounded-Lipschitz semiconcave Jensen bound
already makes the new positive source error uniformly small.

At a point, a minimizing row for the transformed function has no
larger generator value than the row used in (C10). Thus passing to
that selector keeps (C10)'s upper source and its original positive
costs. This is a pointwise extremal comparison before smoothing;
it is not a transfer of a source budget to a different law after
the fact. After smoothing, every declared Jensen/sign/core/tail
error must be paid on the new row's own actual history.

These observations give a legitimate FIXED-TRUNCATION route using
the already established source interfaces. A full theorem selecting
one terminal law while delta, epsilon, mollifier, mark cutoffs and
native classical index vary still requires its compactness/stop
passage to be written. The uniform analytic estimate (C14) is not
by itself that construction. The contact compactness theorem applies
at each fixed alpha and supplies a useful low-contact buffer, but
does not supply an alpha-uniform receiving radius.

## 7. Constant-row and common-label terms remain distinct

The constant-row or conditional-label source from the earlier
forecast lemmas is of size

    C K(t) U^(1-sigma/2).

After the concave transform it can contribute

    C beta K(t) U^(1-sigma/2)u_epsilon^(beta-1).      (C16)

For the schedule (C12), K(t)=Q0^(sigma/2)c^(-1)L(c)^(p sigma/2).
At a positive fixed height this is not integrable near the focus.
The favorable integrability of d_Q does NOT establish integrability
of (C16). A further decay of the actual height, a new signed reserve
estimate, or a selector that avoids the extra term is required.

Accordingly (C10)--(C15) concern a SINGLE legitimately selected-row
envelope. A common conditional row for two separate labels can have
an additional Jensen source. Nor does a full phase envelope with a
velocity penalty automatically satisfy (C4) for its spatial gradient:
an original mark then shifts both output coordinates, and only the
gradient in that actual jump direction is immediately available.

The strongest conclusion here is the paid growing-metric estimate
and the exact source-offset repair, with the stated fixed-stage and
actual-law hypotheses. Uniform common-color communication and the
original unrestricted Hölder theorem remain open.
