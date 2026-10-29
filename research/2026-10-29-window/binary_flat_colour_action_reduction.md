# Exact flat-colour action reduction and the remaining transition debit

Date: 2026-10-29. Author: /root/binary_current.
Status: proved actual-law reduction; the transition debit in FCR7 is UNPAID.
This is not a full coefficient-row approximation theorem and does not resolve
the authoritative Holder problem. No generator or actual law is replaced in
the estimates below.

Frozen dependencies read at source:

- MRP, ../../sharp_profile_relaxed_martingale_realization_20261027a.md,
  24bf43568433987c8b6f000bae1ca60d227d8b25.
- OLU, binary_original_law_spatial_tag_upgrade.md,
  dff516979027fa63cb85d0d789f7e5fd17514f06.
- FSR, binary_first_source_sharp_age_rate.md,
  6fb7eaad472123708ea8e09d8c73de2dd1147381.
- ARO, ../2026-10-28-window/label_rigidity_all_order_replacement_obstruction.md,
  e64f66c8ba86dc2d9ed2bb1798ed6630f41fe3d7.
- SIR, ../2026-10-28-window/small_solution_increment_linear_replacement_obstruction.md,
  43add3410485bcfefaa6169f6ac33e087d80f3f0.

## FCR1. Original law, original unclipped martingale

Use forward physical time, with X'=V and actual even jump compensator
k_t(w) nu(dw)dt, nu(dw)=|w|^(-d-sigma)dw, lambda<=k<=Lambda.
Let M_t=U(t,Z_t) be the ORIGINAL true square-integrable sharp-profile
martingale. Retain its initial binary tag I. On one fixed finite horizon
assume exactly the MRP bounds

    sup_(0<=t<=T) E|M_t-I| <= C alpha,
    E[M]_T <= C alpha.                                      (FCR1.1)

The initial error can be nonzero. All constants below can depend on the
fixed horizon, the MRP constants and the displayed fixed colour levels.
The argument does not discard a possible continuous part of M. When the
classical phase-field formula is used, write

    Delta_w U(t,z)=U(t,x,v+w)-U(t,x,v),
    Gamma_k U=int |Delta_w U|^2 k nu.

The phase-level statements are first statements for the classical laws
used in the original realization. The stochastic composition and level
crossing statements remain valid for the limiting martingale, including
its continuous quadratic variation. No unretained phase derivative of
the limiting profile is asserted.

## FCR2. A fixed smooth clip has an actual source of order alpha

Fix 0<eta<1/4. Choose a smooth nondecreasing map Psi:R->[0,1], equal
to zero on (-infinity,eta], equal to one on [1-eta,infinity), with
finite first and second derivative bounds depending only on eta. Put

    F(t,z)=Psi(U(t,z)),       Y_t=Psi(M_t).

Ito's formula gives Y=N+B, with a martingale N and predictable finite
variation part

    dB_t = (1/2) Psi''(M_(t-)) d[M]^c_t
        + int R_Psi(M_(t-),Delta_w U(t,Z_(t-))) k_t(w)nu(dw)dt,
    R_Psi(m,h)=Psi(m+h)-Psi(m)-Psi'(m)h.                 (FCR2.1)

Taylor's theorem gives |R_Psi(m,h)|<=||Psi''||inf h^2/2 for all m,h.
Consequently

    E TV(B;[0,T]) <= C_eta E[M]_T <= C_eta alpha.        (FCR2.2)

Also |Psi(m)-i|<=C_eta |m-i| for i=0,1, so the fixed clip remains
near its ORIGINAL tag in actual L1. This clipping is auxiliary: its
Holder prefactor need not be 1+O(alpha). All sharp-modulus classifiers
and all OLU/FSR information limits continue to use U or the original
sharp clip. We do not apply NBM with an unjustified sharp prefactor to F.

In a classical law, because U obeys the original backward martingale
equation, the ordinary drift density of F is exactly the jump remainder
in FCR2.1. Thus the actual integral of the absolute classical clipping
source is bounded by FCR2.2. The formula includes all original marks.

## FCR3. The whole scalar replacement debit is paid on flat colour states

Let

    E_eta = {(t,z): eta<U(t,z)<1-eta}.

Outside E_eta, F is exactly zero or exactly one, and its first derivatives
in physical time and phase vanish. This remains true at the boundary
levels because Psi is smooth and constant on the adjacent half-line.
Hence at such a classical state the original drift density of F is L_k F.
All its receiving increments have one sign. In particular

    lambda |L_1 F| <= |L_k F| <= Lambda |L_1 F|.          (FCR3.1)

Here L_1 is the unit scalar stable generator, with the same symmetric
truncation/half-centred convention as L_k. At a flat state the gradient
compensation vanishes; either the first-difference or half-centred
formula gives FCR3.1. All integrals are finite for the classical field.

Let c_t be ANY predictable scalar in a fixed interval
0<c_-<=c_t<=c_+<infinity. Then pointwise on E_eta^c,

    |(c_t L_1-L_k)F|
       <= (c_+/lambda+1)|L_k F|.                       (FCR3.2)

Combining FCR3.2 with the SAME original-law source bound FCR2.2 proves

    E int_0^T 1_(E_eta^c)(t,Z_t)
                     |(c_t L_1-L_k)F(t,Z_t)|dt
       <= C_(eta,c_+,lambda) alpha.                    (FCR3.3)

No density estimate, reference process, or occupation transfer has been
used. In particular the actual one-colour examples ARO and SIR, when
their values lie wholly below eta, become identically zero after this
fixed clip and do not obstruct FCR3.3. Their original unclipped fields
still obstruct the broader replacement assertions they were designed
to test.

There is an exact action-preserving scalar on these flat states:

    c_F(t,z)=L_k F(t,z)/L_1 F(t,z)  if L_1 F!=0,
             any fixed number in [lambda,Lambda] otherwise.        (FCR3.4)

It is jointly Borel when the classical original data are Borel, belongs
to [lambda,Lambda], and obeys L_(c_F)F=L_kF there. This is a one-function
ACTION identity. It does not identify the original jump law with the
law of c_F, and it preserves neither the generator on other tests nor
the original unclipped martingale after a hypothetical change of law.

## FCR4. A weighted active-mark certificate on the same pure states

At a flat state, |Delta_w F| has one sign before taking the absolute
value. For any R<infinity and any scalar c in [lambda,Lambda],

    int_(|w|<=R) |k(w)-c|^2 |Delta_w F| |w|^(-d)dw
       <= (Lambda-lambda)^2 R^sigma
                                   int |Delta_w F|nu(dw)
       <= C R^sigma |L_k F|.                           (FCR4.1)

Thus the original-law integral of the left side over E_eta^c is O(alpha).
For a fixed tau>0 the same argument gives the unweighted critical square
cost on the active set {|w|<=R, |Delta_wF|>=tau}, bounded by
C R^sigma tau^(-1)|L_kF|, and hence by C R^sigma tau^(-1) alpha after
actual integration.

This does not give the CWH row hypothesis. It is weighted by the actual
field increment or restricted to an active set, and is an original-law
average rather than a uniform bound after arbitrary rare histories.
In particular it does not pay the unweighted entropy of coefficient
labels which move the process inside one colour class.

## FCR5. Exact convex level-crossing budgets retain the martingale equation

For a in [eta,1-eta], apply Meyer--Ito to (M-a)_+. Its increasing
compensator A^a consists of half the continuous local time at a and the
compensator of the nonnegative jump crossing remainder

    R_a(m,h)=(m+h-a)_+-(m-a)_+-1_(m>a)h.                (FCR5.1)

The convention at m=a can be fixed consistently; the standard predictable
left-derivative version gives the displayed formula. The jump remainder
is nonnegative in either endpoint convention. By localization and square
uniform integrability,

    E A^a_T = E(M_T-a)_+ - E(M_0-a)_+.

The positive-part map is 1-Lipschitz. Compare each endpoint to the SAME
initial tag I, whose law is unchanged in time. Therefore

    0<= E A^a_T <= E|M_T-I|+E|M_0-I| <= C alpha,         (FCR5.2)

uniformly over the whole displayed level interval. This is an exact
martingale statement, not an estimate from the clipped field's source
alone. In particular

    E int_0^T int R_a(M_(t-),Delta_w U) k_t(w)nu(dw)dt
       <= C alpha                                      (FCR5.3)

for every such a, together with the analogous continuous-local-time
bound. Nonnegative integrands permit integration in a without an
additional uniform-integrability assertion.

These budgets are compatible with a rare excursion which enters the
transition band and performs many tiny oscillations while it is there.
They count crossing overshoots and continuous local time; they do not
bound the total variation of a general linear generator replacement.

## FCR6. The transition set is rare under the ORIGINAL tagged law

If eta<M_t<1-eta then |M_t-I|>=eta. Thus

    E int_0^T 1_(E_eta)(t,Z_t)dt <= C T alpha/eta.        (FCR6.1)

The same conclusion at a deterministic time follows from FCR1.1. The
small source and energy bounds for Psi(M) remain valid with the original
law and original two anchors retained. Neither FCR6.1 nor FCR5.2 controls
an unbounded positive density on this exceptional set. In particular an
argument multiplying its occupation by a nonexistent uniform generator
bound would be invalid.

## FCR7. The exact remaining action-quotient obligation

For every admissible scalar c, FCR3.3 gives the concrete reduction

    E int_0^T |(c_t L_1-L_k)F(t,Z_t)|dt
       <= C_eta alpha
          + E int_0^T 1_(E_eta)(t,Z_t)
                         |(c_t L_1-L_k)F(t,Z_t)|dt.     (FCR7.1)

The last term is the only unproved debit in this reduction. Its
probability weight, the full original quadratic variation, every fixed
intermediate convex-level budget, the exact unclipped martingale, and
the two sharp anchors are all still available. FCR7.1 does not infer its
smallness from those inputs.

A genuinely new positive proof would have to estimate this transition
action under the same law, or pay an explicit signed version sufficient
for comparison. An equivalent attempt with a finite-channel reference
must estimate its action on F on E_eta, rather than the full coefficient
row norm. If a different comparison law is constructed, its source and
occupation transfer are additional obligations; FCR3.4 does not provide
them. A proof of FCR7.1 with a vanishing final term would be progress on
a solution-adapted response, but its composition with the original
sharp-profile comparison still must preserve the exact hypotheses of
that comparison. No such final composition is claimed here.
