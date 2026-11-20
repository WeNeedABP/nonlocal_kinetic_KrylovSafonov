# Full phase concave metric payment: fixed velocity precision and a signed Riccati option

Date: 2026-11-19. Author: `/root/kinetic_mollification`.
Status: new auxiliary analytic extension and terminal-construction interface;
independent audit requested. The fixed-B split was proposed by `/root`.
The signed decreasing-B identity in Section 4 was derived here.

The analytic foundation is `mollification_concave_metric_payment.md`,
blob `d85d2f59f7b635d8ed00986321c704eb4a6d58da`. Its one-envelope
terminal realization candidate is
`mollification_terminal_focal_single_law.md`, blob
`0224cc3c5bae660860b5608200f4567bfc05aa78`. The current note does
not replace either frozen scope or claim a uniform overlap theorem.

## 1. The exact full phase contact and jump geometry

Let g>=0 and write

    U(t,Y,V)=inf_(a,v)[g(t,a-cv,v)
                         +Q(t)|Y-a|^2+B(t)|V-v|^2],
    c(t)=T-t,       Q(t)>0, B(t)>0.                  (F1)

At differentiability points and true contacts, define

    p_Y=grad_Y U=2Q(Y-a),
    p_V=grad_V U=2B(V-v),
    P_Y=|p_Y|^2/(4Q),     P_V=|p_V|^2/(4B).

The complete quadratic support and U>=0 give

    P_Y+P_V<=U.                                      (F2)

An ACTUAL original mark w changes the output by J_cw=(cw,w). Along
this d-dimensional jump plane the quadratic coefficient and gradient are

    K=Qc^2+B,         p_J=c p_Y+p_V,
    P_J=|p_J|^2/(4K)<=P_Y+P_V<=U.                  (F3)

The last inequality is weighted Cauchy--Schwarz. Applying the same
gradient-ball proof in the mark variable w yields, for u=U+D>0,

    Gamma_beta >=C_(d,sigma) ell beta(1-beta)
             K^(sigma/2) P_J^(2-sigma/2) u^(beta-2). (F4)

Here Gamma_beta is the FULL concavity reserve under the actual
increment-even row q>=ell, with the physical output shift J_cw.
The spatial gradient alone does not occur in (F4); the cancellation
between c p_Y and p_V is real and is handled next.

The exact deterministic metric charge is

    D_metric=(Q'/Q)P_Y+(B'/B)P_V.                    (F5)

All original contact/receiver identities are unchanged: shifting input
and output together preserves both penalties, so the receiving gap is
still nonnegative with no positive penalty defect.

## 2. Fixed B: the cancellation sector has an integrable price

First keep B constant and let a=(Q'/Q)_+; Q'>=0 for the schedule below.
If Qc^2>=B and

                         P_Y>=4 B U/(Qc^2),          (F6)

then |c p_Y|>=2|p_V|. Thus

    P_J>=Qc^2 P_Y/[4(Qc^2+B)]>=P_Y/8.             (F7)

On this sector (F4) absorbs the spatial metric charge by the same
Young inequality as in the pure-Y proof. On the complementary sector,

    beta a u^(beta-1)P_Y
                       <=4 beta a B/(Qc^2) u^beta.   (F8)

If Qc^2<B, use P_Y<=U and the same upper bound, with a harmless
smaller constant. Therefore the following bound is valid everywhere:

    beta a u^(beta-1)P_Y
       <=(1/2)Gamma_beta
         +C a^((4-sigma)/(2-sigma))
                  (Qc^2)^(-sigma/(2-sigma)) u^(beta+gamma)
         +4 beta a B/(Qc^2) u^beta,
    gamma=sigma/(2-sigma).                           (F9)

No output direction has been silently replaced by a physical jump.
The only new term is the displayed linear height reaction.

Use the critical schedule, with L(c)=log(eT/c),

    Q=Q0 c^(-2-2/sigma)L(c)^p,
    p>(2-sigma)/sigma.                              (F10)

The first coefficient in (F9) is the previously integrable d_Q.
The second satisfies

    a B/(Qc^2)
       =(B/Q0)[2+2/sigma+p/L(c)]
                               c^(2/sigma-1)L(c)^(-p), (F11)

which is integrable up to c=0. Explicitly its integral is at most

    (B/Q0)(2+2/sigma+p)(sigma/2)T^(2/sigma).          (F12)

Thus a fixed positive B can maintain velocity precision while Q grows
to infinity. Increasing Q0 makes both metric reaction coefficients
small, at this fixed B. This uses the concavity reserve and the precise
contact gradient geometry; the generic estimate D_metric<=aU would
miss the improvement.

## 3. Original source and the focal full phase observable

Suppose the original source has deterministic majorant S>0. As before,
put u=U+S(T-t). The decreasing offset cancels S BEFORE the concave
transform. The selected one-envelope source therefore gives

    partial_t(u^beta)+P^-(u^beta)+positive costs
        <=d_Q(t)u^(beta+gamma)
                            +4 beta a B/(Qc^2)u^beta. (F13)

On the honest low strip U<H this is a linear reaction with integrable
coefficient

    d_Q(t)(H+ST)^gamma+4 beta a B/(Qc^2).

The original accumulated source remains in the initial height
`[U(0,Y0,V0)+ST]^beta`. All weighted original curvature and gap
costs remain available under the same source-preserving passage.

For fixed B>0 the terminal observable is

    U(T,X,V)=inf_v[g(T,X,v)+B|V-v|^2].               (F14)

Continuity at the focus is simpler than in the B=0 case: every
near-minimizer satisfies |v-V|<=sqrt(L0/B) when g<=L0, and a-Y
tends to zero as Q grows. On a surviving low strip it satisfies the
sharper, uniform estimate

    |v-V|<=sqrt(H/B),
    |x_contact-X|<=sqrt(H/Q)+|c|sqrt(H/B) ->0.       (F15)

Consequently at t=T the original CONTACT position is exactly the
actual physical X, while the contact velocity remains within
sqrt(H/B) of the actual center V. A bounded actual V event now gives
a contact velocity bound uniform in alpha when H,B are fixed in the
normalized native scale. This removes the B=0 escaping-fiber issue
on that event, without pretending that it already gives a receiving
cohort of adequate mass.

The terminal-law candidate's proof extends to state (Y,V), with
actual jumps J_cw and fixed spatial convolution in both chart variables.
The transformed field is bounded continuous through T; at every fixed
preterminal truncation it is time Lipschitz and semiconcave. The row
selected from its smoothed full J_c second difference is continuous in
phase, even in w, and uniformly stable. Fixed-annulus martingale passage
uses the same paired core bound and the same stable path tightness.
Unlike the pure-Y case, its terminal row generally depends on BOTH
X and V and does NOT reduce to a row depending only on X.

This is an extension of that construction candidate, not an assertion
that every Borel full phase row has a unique or communicating law.
The buffered stops, positive cost limits, and continuous selector
parameter retain exactly the hypotheses written there.

## 4. A signed decreasing-B option that avoids the cancellation price

The fixed-B reaction in (F9) can also be removed by deliberately keeping
the negative part of the velocity metric derivative. Assume Q'>=0 and
define B by

    B'/B^2=-2Q'/(c^2Q^2),
    1/B(t)=1/B(0)+2int_0^t Q'(s)/(c(s)^2Q(s)^2)ds. (F16)

For the critical schedule the integral is finite through T, because

    Q'/(c^2Q^2)
       =Q0^(-1)[2+2/sigma+p/L(c)]
                                 c^(2/sigma-1)L(c)^(-p). (F17)

Hence B decreases to a strictly positive B(T). In particular contact
velocity coercivity is not lost at the focus.

Using p_J=c p_Y+p_V, the exact metric charge in (F5) is now

    D_metric=Q'/(4c^2Q^2)[|c p_Y|^2-2|p_V|^2]
             <=Q'/(2c^2Q^2)|p_J|^2
             =2(Q'/Q)K/(Qc^2) P_J.                 (F18)

The vector inequality is exact:
`2|a+b|^2-(|a|^2-2|b|^2)=|a+2b|^2>=0`.
Thus the actual jump-direction reserve (F4) pays the ENTIRE signed
metric charge, without a separate low-gradient height reaction.

Its Young remainder is at most

    C d_Q(t)[1+B/(Qc^2)]^2 u^(beta+gamma).           (F19)

The exponent two is exact: the effective slope factor has power
`(4-sigma)/(2-sigma)`, while K^(sigma/2) contributes the power
`-sigma/(2-sigma)`; their difference is two.

For example choose B(0)=kappa Q(0)T^2, kappa>0 fixed. Then B is
nonincreasing and Qc^2=Q0 c^(-2/sigma)L(c)^p is nondecreasing,
so B/(Qc^2)<=kappa. Formula (F19) is therefore integrable with the
same critical logarithmic condition as before. Moreover B(T) remains
comparable to Q0 T^(-2/sigma), with constants depending only on
sigma,p,kappa. Both initial and terminal velocity precision can be
made large by choosing Q0 large, while the metric reaction decreases
like Q0^(-sigma/(2-sigma)) at a fixed height.

This is a concrete signed matrix-metric mechanism. It is stronger than
discarding B' or multiplying the entire height by a generic integrating
factor. It still does not provide a common-color communication theorem.

## 5. Native scaling and exact remaining gates

All formulas are homogeneous. In raw native variables replace g by
alpha g and Q,B by alpha Q,alpha B. Then u, P_Y,P_V,P_J scale by
alpha, the concave height and every transformed source/cost by
alpha^beta. Neither the source nor a normalized receiving threshold
can be removed by switching conventions.

At fixed normalized H, choosing B large gives the usual native
logarithmic contact separation in velocity. At a fixed RAW threshold
independent of alpha, obtaining a fixed raw separation may instead
require velocity precision exponential in 1/alpha. That dependency
must be retained in any coefficient, observation or overlap estimate.

The strongest new conclusions are: a fixed positive velocity penalty
is compatible with the concave growing-Q payment; a signed decreasing
velocity penalty can pay the charge directly along actual jump
directions; and their focal observables retain exact original contact
positions with the velocity bound (F15).

For a final receiving argument one still needs an actual common spatial
component at the appropriate physical times for the ACTUAL selected
rows, and a same-history lower bound for the original receiving reserve.
A positive overlap of some auxiliary forecast-only laws is not yet an
overlap of these full phase rows. A terminal equality of positions is
not an ordinary-time curvature budget. These distinctions are retained.
