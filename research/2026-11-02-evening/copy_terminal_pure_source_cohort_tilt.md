# A genuine source-cohort bridge with conserved base moments

Date: 2026-11-03. Author: /root/copy_current.
Status: candidate auxiliary construction; independent audit requested.
This is the terminal-zero-floor variant of entropy_gate's positive-floor
linear-age integrating factor. It gives an actual path law and a prescribed
recent marginal, not an identification with the original Minty chart.

## PCT1. The original marked law and a restarted actual age

Use the same EOS-selected scalar-position bounded-jump law as FPE/FAT,
with actual phase Z=(X,V), dX=V_1 dt, and the genuine constant annular
source j_A(w)nu(dw). Put lambda_A=int j_A nu>0. The source is even;
zero first moment would suffice for the base-momentum statements.
All marks in this source are bounded. The physical row is K and its
original marked future is the one selected in EOS/SCF.

Fix s and h>0, put c=1/h, choose a fixed ell>0, and set T=s+ell h.
On this slab RESTART the actual age at zero:

    H_t=c int_(s,t] exp[-c(t-r)] dN_r,
    a_t(z)=E_P[H_t | Z_t=z],
    kappa_t=exp[c(t-s)],
    D_t=lambda_A(kappa_T-kappa_t).

This is a new, explicitly specified tag of the SAME actual source. Its
receiving trace, if used, is the FAT trace for this restarted tag. It is
not silently substituted for a tag started at an earlier time.

Define

    L_t=D_t+kappa_t H_t
       =D_s+c int_(s,t] kappa_r(dN_r-lambda_A dr),
    M=lambda_A(exp(ell)-1)=D_s.                         (PCT1)

Because D_t>=0 and H_t>=0, L_t is nonnegative. The integrand and slab
are deterministic and bounded at fixed h, so L is a true martingale,
E_P L_t=M, with L_s=M. For t<T, L_t>=D_t>0. At T its zero set is
exactly the no-source event. Define the actual probability law

    dQ_h=(L_T/M) dP.                                   (PCT2)

Its density process through time t is L_t/M. This construction needs
neither a prescribed-marginal superposition theorem nor a new Markov
selection. In particular Q_h is absolutely continuous with respect to
the original full marked path law.

## PCT2. Exact marginals and both time faces

Let mu_t=Law_P(Z_t), N_t=a_t mu_t, and

    B_t=D_t+kappa_t a_t,
    nu_t=B_t mu_t.

Conditional expectation of PCT1 gives

    Law_Q(Z_t)=nu_t/M,
    nu_s=M mu_s,
    nu_T=kappa_T N_T.                                  (PCT3)

Thus the terminal measure is a PURE recent-source measure with the
specified age profile. No terminal face is discarded. Q_h almost surely
has a source in (s,T), since L_T=0 on paths having none.

The original linear tag equation is

    (partial_t+v_1 partial_x)N
        =L_K^* N-cN+c beta_A,post.

Multiplying by kappa and adding D mu gives exactly

    (partial_t+v_1 partial_x)nu
        =L_K^* nu+c kappa(beta_A,post-lambda_A mu dt).  (PCT4)

The displayed signed phase source has total variation at most 2M over
the slab. Its projections against 1 and v vanish, because the source
mark has zero mean. Consequently nu has conservative base mass and
momentum equations, with the GENUINE two endpoint measures in PCT3.
In the scalar-velocity case the raw negative-hinge potential has Hessian
matrix [[P,-j],[-j,rho]] and is convex. In higher velocity dimension
the same statement applies to the active component V_1.

No positive lower bound for B at the terminal face is claimed. The
positive-floor construction in the companion note is preferable when
such a bound is required throughout the closed slab.

## PCT3. Exact chronological representation with one distinguished source

On the original path, introduce a distinguished mark by the joint law

    E_Q F(path,tau_*)
       =(c/M) E_P sum_(source r in (s,T)) kappa_r F(path,r). (PCT5)

The marginal on paths is PCT2. The distinguished event is an ACTUAL
source event in this representation; it is not an ordinary-time value
assigned at an exceptional receiving state.

Original source compensation together with the EOS/SCF stopped-future
identity yields an equivalent chronological construction:

1. Draw tau_* with density c lambda_A kappa_r/M on (s,T).
2. Up to tau_* use the original marked P law.
3. At tau_* insert one source mark with law j_A(w)nu(dw)/lambda_A.
4. From its actual postphase use the original selected marked future.

For bounded measurable functionals of the prehistory and posthistory,
this is just compensation after first taking the original conditional
postfuture expectation. Monotone classes extend it to full path
functionals. It does not assume independence of the physical future
from the receiving phase.

In the enlarged filtration which reveals the born flag
J_t=1_(tau_*<=t), the distinguished event IS a stopping-time event.
The untagged physical row before and after it is K. While J=0, the
distinguished jump has hazard and mark law

    q_t=c kappa_t/(kappa_T-kappa_t),
    j_A(w)nu(dw)/lambda_A.                             (PCT6)

Its integrated hazard diverges at T, which forces the distinguished
event before T; the event occurs exactly once. There is no claim that
tau_* is a stopping time in the old, unaugmented P filtration.

The unborn and born phase marginals are respectively

    Law_Q(Z_t,J_t=0)=D_t mu_t/M,
    Law_Q(Z_t,J_t=1)=kappa_t N_t/M.                    (PCT7)

In particular the ordinary phase born posterior is
kappa_t a_t/B_t wherever B_t>0. This posterior is not declared to have
an old-chart or pressure trace.

## PCT4. The honest row and its phase projection

The enlarged-filtration predictable row is

    K(t,Z_pre,w)+1_(J_pre=0) q_t j_A(w)/lambda_A.       (PCT8)

Although q_t is unbounded near T, the expected total number of added
events is exactly one. On every slab ending at T-epsilon it is a bounded
finite-rate perturbation. The original small-jump row is unchanged.
Both terms are even, so velocity remains a martingale under the usual
bounded-jump moment localization.

Conditioning PCT8 at an ordinary phase gives the projected row

    K(t,z,w)+(c kappa_t/B_t(z))j_A(w).                 (PCT9)

Indeed the unborn posterior is D_t/B_t and q_t D_t/lambda_A=c kappa_t.
This proves the projected row for the prescribed marginals. It does
not by itself assert that the unflagged phase process is Markov.

Equivalently, if the original source marks but not the distinguished
flag are retained, the direct density change PCT2 changes the physical
predictable row to K+c kappa_t j_A/L_(t-). The two representations give
the same path law and the same ordinary projection PCT9. In all cases
the density/flag construction, not a formal forward equation alone,
pays existence of the asserted law.

## PCT5. Uniform moment payment on the h slab

Assume the original initial phase has the relevant finite polynomial
moments; bounded initial phase suffices. The bounded-jump upper row
gives, conditionally after any bounded stopping time r,

    E_P[sup_(r<=u<=T)(1+|V_u|^p) | F_r]
       <=C_(p,T)(1+|V_r|^p),                           (PCT10)

with the analogous position bound on a fixed ambient horizon. This
follows from the compensated velocity martingale and its bounded
predictable quadratic and higher-jump moment rates, first for p>=2
and then by interpolation. The constant is independent of h.

Using the actual tag sum, apply PCT10 AFTER each source and then
compensate its predictable incoming phase and bounded mark. This gives

    sup_(s<=t<=T) E_P[H_t(1+|X_t|^p+|V_t|^p)]<=C_p,   (PCT11)

on a fixed ambient horizon with fixed initial moments. The age kernel
has integral at most one. Ordinary Holder applied only to H_t would
lose a power of c; PCT11 uses the true source chronology instead.

Consequently nu has uniformly bounded mass and fixed polynomial moments
over the h slab. The same follows directly from PCT3's one distinguished
bounded jump and original pre- and postfuture moment estimates.
These are deterministic-time marginal bounds; no uniform bound on the
supremum of H_t over time is inferred.

For a compact C^2 velocity entropy eta, its base source contains BOTH
the original generator and the signed source from PCT4:

    int B_t L_K eta dmu_t
      +c kappa_t[int eta d beta_A,post/dt-lambda_A int eta dmu_t].

Its total variation rate is O_eta(1+c), and total mass on the slab is
O_eta(1). Cumulative entropy-source functions are O_eta(1+c) pointwise
in time. These are the correct inputs to a raw own-chart calculation;
discarding the original generator term would be incorrect.

## PCT6. Exact scope of the bridge

If the original law has the whole-graph property, Q_h retains it by
absolute continuity. The distinguished postbirth future is the ORIGINAL
selected future, rather than a new-law Palm future inferred from an
unrelated weighted phase measure. The terminal marginal and both moment
equations are prescribed and proved.

The construction does not identify a normal restriction of a current
in the original Minty chart. Nor does the ordinary born posterior in
PCT7 acquire a pressure trace merely from being bounded. In particular,
tagged mixed-pressure terms may still require the same extra-density
or inverse-gap payment as other source-cohort lifts. Those are separate
questions even though the entire tilted population now has a conserved
raw moment chart and an honest chronological realization.

For an age NOT restarted at s, the same terminal choice D_T=0 gives
L_s=H_s+D_s and terminal kappa_T H_T. There is then an additional
initial-age branch of mass E H_s. The distinguished future-source branch
has mass M, and the total mass is M+E H_s. A source before T is forced
only on the future-source branch, not on the inherited-age branch.
This distinction prevents a false renewal assertion for the saved age.

## PCT7. Provenance and the remaining receiving interface

The actual continuation and spine viewpoint has important antecedents.
I read in full `research/2026-10-30-window/cutoff_cohort_volterra_and_reset_germ.md`
(CVR), frozen `1f97f4d468bbab5e517fc7915cbe6a75963b1b65`.
It already proves an actual-cohort Volterra series and a bounded-rate
branching/spine representation. Its CVR5--6 carefully distinguish a
birth-continuation kernel from a phase transition semigroup, and a fresh
premark draw from position strong Markovity after the velocity germ is
revealed. PCT does not bypass either distinction. Its direct density
and flagged Palm construction do not need a global phase semigroup.

I also read `research/2026-11-02-window/direct_separated_source_cohort_current.md`
(SSC), `2e89158b8558371a1dbb67d36855fbd4bcf57466`, and
`research/2026-11-02-window/rank_source_palm_crossing_and_receiving_trace.md`
(RSP), `b3f9a4bd2900df59e681f637a589878c3fe6e01b`. SSC already constructs
a genuine normal source-cohort current with actual birth and exit faces
in a separated partial-rank coordinate. RSP supplies stronger source-Palm
receiving estimates in its explicitly narrower crossing classes. Their
full-chart/Borel receiving gates are not resolved by PCT.

The present refinement is the explicit positive-martingale integrating
factor and terminal-zero-floor choice: it transports a prescribed old
marginal to the prescribed recent marginal through an actual law whose
base mass AND momentum are conserved. It retains a full even added row
and every endpoint. No first construction of source spines or of normal
separated-cohort currents is claimed.
