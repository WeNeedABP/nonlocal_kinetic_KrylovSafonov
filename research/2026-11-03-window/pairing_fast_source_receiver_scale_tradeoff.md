# Fast source selection cannot retain a fixed direct receiver scale

Date: 2026-11-03. Author: /root/intrinsic_pairing.
Status: exact source-rate/receiver tradeoff and multiscale small-mark bound;
independent audit requested. This identifies a limitation of importing the
fixed broad source from FCW/BVW into HGT's fast-source approximation.
It is not a counterexample to regularity or to all possible feedback-based
communication mechanisms.

## FRT1. A broad uniform receiver has a bounded legal rate

In scalar velocity let a deterministic source channel be

    j_r(w)=nu Gamma_r(w),
    Gamma_r(w)=1_(|w|<r)/(2r).

If j_r is part of an original row K(w)<=Lambda|w|^(-1-sigma), then inspection
near |w|=r gives the NECESSARY bound

    nu<=2 Lambda r^-sigma.                           (FRT1)

For the particular below-half-lower-floor construction of NIB/BVT,

    nu r^sigma<=lambda,                              (FRT2)

and NIB takes equality. This is the exact rate/radius relation, not a
dimensional heuristic. The source can include arbitrarily small marks
without changing its finite rate; its rate is nevertheless constrained
by the density at the edge of its uniform receiver ball.

Given two departure velocities u_0,u_1 with gap a=|u_1-u_0|, the exact common
mass of their conditional uniform-ball POSTvelocity laws is

    int min{Gamma_r(v-u_0),Gamma_r(v-u_1)}dv
                            =(1-a/(2r))_+.            (FRT3)

Thus a common minorant of probability mass at least theta>0 requires

    r>=a/[2(1-theta)].                               (FRT4)

In particular a fixed common receiver interval for all departures in a
fixed velocity compact requires a nonshrinking r. A scalar multiplication
of the source or its connector cannot enlarge that support.

## FRT2. The exact block-success cost at that receiver scale

Partition a fixed physical horizon T into N blocks of length ell=T/N.
Let q=nu ell be the mean source count in one block. For a fixed receiver
scale satisfying FRT4, FRT1 gives

    q<=C_(Lambda,sigma,theta) ell a^-sigma.            (FRT5)

Hence q tends to zero as N grows when the velocity gap a is fixed. The
event of at least one genuine source in EVERY block has exact probability

    c_N=(1-exp(-q))^N
             <=[C T a^-sigma/N]^N.                  (FRT6)

The whole-path conditioning law consequently has sup-event distance
1-c_N from P and density bound c_N^-1. It is not near identity; the cost
is much larger than a fixed exponential in N for large N.

This contrasts with HGT/NIB's near-identity selection, where q grows and

    r_N^sigma=lambda ell/q,
    r_N=(lambda T/(Nq))^(1/sigma)->0.                 (FRT7)

At a fixed genuine fidelity parameter K, FSG/GCR gives an actual opposite-
label velocity gap a_K>0 whenever the two surviving positions lie in its
fixed spatial clearance tube. For N large enough that 2r_N<a_K, FRT3 says
that even at a common physical base the two immediate source POSTvelocity
kernels have ZERO common mass. A fortiori this fast channel cannot supply
FCW's fixed broad simultaneous receiver by the same one-source argument.

Allowing K to grow may shrink the lower bound a_K; that fact alone does
not produce an upper bound on the actual velocity gap or a common receiver.
No uniform lower overlap follows from r_N>=a_K without further geometry.

## FRT3. The positive hinge mass collapses even after counting all births

For one actual uniform-ball mark, the unweighted positive physical hinge
coefficient from BVW is

    E_z(u)=(r-|z-u|)_+^2/(4r).

Its exact total vertical mass and signed-derivative variation are

    int E_z(u)dz=r^2/6,
    int |partial_z E_z(u)|dz=r/2.                    (FRT8)

There are exactly N designated first events under the all-block conditioned
law. Their TOTAL positive hinge mass is therefore N r_N^2/6, namely

    (lambda T)^(2/sigma) N^(1-2/sigma)q^(-2/sigma)/6 ->0
                                               for every fixed sigma<2.
                                                               (FRT9)

The total derivative variation N r_N/2 need not vanish for every q; a
sufficient power choice is q=N^a with a>sigma-1. The distinction matters:
small current mass does not automatically give small boundary variation.

Using ALL original events of this channel instead of just the first events
does not repair its quadratic scale. Under P their expected number is
T nu=Nq, so their expected total hinge mass is

    (T nu)r_N^2/6=(lambda T/6)r_N^(2-sigma)->0.        (FRT10)

Under Q_N with c_N>=1/2, positive path-functional domination changes this
bound by at most a factor two. Direct compensation gives the same scale
plus the still smaller extra-event contribution m_N r_N^2/6.

Thus replacing "first source" by "many actual small sources" does not
restore a fixed direct vertical connector. The original row's other marks
remain present and may be essential; FRT10 does not delete them.

## FRT4. A genuine small-source martingale, with no state-law replacement

The selected first marks have conditional law Gamma_r at their actual
stopping times under Q_N. Their conditional mean is zero, including after
the all-block time conditioning. Therefore their cumulative increment

    M_t^first=sum_(k:tau_k<=t) W_(tau_k)

is a Q_N martingale, with

    E_QN[M^first]_T=N r_N^2/3,
    E_QN sup_t |M_t^first|^2<=4N r_N^2/3.             (FRT11)

For the original whole channel under P, its zero-mean cumulative sum has

    E_P[M^channel]_T=T nu r_N^2/3,
    E_QN sup_t |M_t^channel|^2
                    <=C T nu r_N^2.                 (FRT12)

The last estimate uses Q_N<=2P; it does not require treating the channel
sum as a martingale in an incorrectly projected Q_N filtration. The
time-integrated position contribution is bounded pathwise by T times the
velocity maximum, so it has the corresponding T^2 multiple of these
squared bounds.

These statements concern the actual cumulative SOURCE INCREMENTS. Removing
them from a feedback path and reusing the old future would change the state
seen by the residual row. No coupling to a newly solved residual process,
terminal density, or Borel-set overlap is inferred. The small-residual
diagnostics in this repository explicitly warn against that inference.

## FRT5. A multiscale collection below epsilon has the same obstruction

Consider ANY predictable family of actual even source channels whose
selected physical jump intensity j_tot(t,w) satisfies

    0<=j_tot(t,w)<=Lambda |w|^(-1-sigma),
    supp j_tot(t,.) subset {|w|<=epsilon}.

This includes countably many scales if they form a genuine partition or
thinning of actual marks. Counting the same physical mark multiple times
as distinct control increments would be a different, artificial process.

The compensated sum of these selected increments is a square-integrable
martingale M^epsilon under the original law. Evenness gives zero annular
drift. Its quadratic characteristic has the pathwise bound

    <M^epsilon>_T
       <=T int_(|w|<=epsilon)w^2 Lambda |w|^(-1-sigma)dw
       =[2Lambda T/(2-sigma)]epsilon^(2-sigma).       (FRT13)

Hence, for any actual change of law Q with ||dQ/dP||_infty<=C_lik,

    E_Q sup_t |M_t^epsilon|^2
       <=[8 C_lik Lambda T/(2-sigma)]epsilon^(2-sigma).
                                                               (FRT14)

The bound is uniform in the number of scales, their predictable selection,
their total event count, and their order. It requires a fixed sigma<2 and
a fixed physical horizon. In particular all-small-scale composition with
bounded likelihood cannot produce order-one DIRECT velocity displacement.

The same conclusion follows in a discrete first-event schedule. If stage j
uses radius r_j<=epsilon, duration t_j and a mean count q_j>=1, then FRT1
implies r_j^sigma<=C t_j/q_j. For disjoint physical stages of total duration
at most T,

    sum_j r_j^2
       <=epsilon^(2-sigma) sum_j r_j^sigma
       <=C T epsilon^(2-sigma).                    (FRT15)

Thus even an arbitrarily long dyadic cascade of high-probability FIRST
events has vanishing total source variance when every retained radius
tends to zero. This supplements, rather than assumes, the continuous
compensator argument.

## FRT6. A quantitative common-receiver consequence for direct compositions

Suppose two direct source-increment output laws have the form

    mu_i=Law(u_i+Y_i),  |u_1-u_0|=a>0,
    E|Y_i|^2<=v_i.

At the midpoint of u_0,u_1, split any common submeasure between the two
half-lines. Chebyshev gives the exact useful bound

    ||mu_0 wedge mu_1||
       <=P(|Y_0|>=a/2)+P(|Y_1|>=a/2)
       <=4(v_0+v_1)/a^2.                            (FRT16)

No independence between the two Y_i is needed for this marginal statement.
For composed even source increments governed by FRT14 it implies

    common direct receiver mass
       <=C C_lik Lambda T epsilon^(2-sigma)/a^2.      (FRT17)

A fixed direct minorant theta>0 therefore needs either a nonshrinking mark
scale, a likelihood cost at least of order epsilon^(-(2-sigma)), or a
physical horizon at least of order epsilon^(-(2-sigma)). HGT's likelihood
is bounded and tends to one, and its comparison is on a fixed horizon, so
neither compensation is supplied by that construction.

FRT17 applies to the accumulated source kernel itself, including the
literal convolution Gamma_r^{*N}. It is NOT an upper bound on the overlap
of the full feedback kinetic endpoint laws. The residual original dynamics
may amplify or reorganize source perturbations; a rigorous argument using
that effect would be new and is not excluded here.

## FRT7. What a compensating multiscale argument would have to add

There are three concrete ways to leave the scope of this obstruction:

1. Retain an actual NONSHRINKING source scale. Its finite rate can create a
   broad receiver, but FRT6 prevents near-identity all-short-block success
   at that scale. Its actual cohort/current interface must be paid separately.
2. Use the residual ORIGINAL dynamics between small source events. FRT14
   deliberately does not compare feedback futures after a state change.
   A same-field communication or source-to-active-density estimate would
   have to use those futures, with their actual histories and original U.
3. Change the time/likelihood normalization. The effective quadratic source
   coefficient is nu r^2/3, of order r^(2-sigma). Making it order one by
   acceleration or multiplication costs r^(-(2-sigma)). That is not a
   uniform fixed-horizon current estimate. With EWR's fixed exponential
   weight, the effective weighted quadratic budget is at most
   C epsilon^(2-sigma)/a_0, where a_0 is its fixed time-decay parameter.

A kinetic rescaling can make r equal to one, but a fixed incoming velocity
gap a then becomes a/r. It does not make both original departure states lie
in one fixed common receiver compact. Separate source-centered rescalings
likewise use DIFFERENT physical receiving coordinates and cannot be merged
as if they were the same original U(t,x,v).

The limit sigma->2 can change the small-mark quadratic calculation; this
note keeps sigma fixed, as the unrestricted target requires. A new argument
using a simultaneous near-local limit must retain its own parameter costs.

## FRT8. Consequence for the present research interface

HGT's global chart/current transfer remains valid. Its small source clock
is achieved by filling the early prefix and removing only rare late-unborn
gaps. Most designated first events occur INSIDE the filled prefix, so they
are ordinary internal velocity events of that normal current, not newly
created positive phase-boundary births. Prefix current mass concentration
does not turn them into a uniformly broad positive source subcurrent.

FRT1--17 show quantitatively why FCW/BVW's fixed broad-ball receiver cannot
be imported merely by naming HGT's frequent first events. Direct all-small-
scale composition does not repair that particular loss. The next genuine
opportunity is a proof using a nonshrinking original channel or the actual
residual dynamics, while retaining the original-profile fidelity and exact
cohort/current boundary. This note does not settle those possibilities.

## Frozen sources and derivation ledger

- NIB, alternative_near_identity_block_conditioning_and_current_transfer.md,
  04b48a7b0b0181166032b649127b8db50910bbad: exact radius, rate, success,
  likelihood and actual mark chronology.
- HGT, pairing_rare_gap_hybrid_population_chart_transfer.md,
  038f85d9f5412a958d99e8f9310c53f8ec7eed3c: hybrid source/current construction.
- BVW, ../2026-11-02-evening/copy_ball_source_original_profile_vertical_work.md,
  66125a0cf98f6a1cb2d527af75f5b072eef5fa71: exact physical hinge and derivative.
- GCR, ../2026-11-02-evening/copy_good_slab_crossing_restart_and_caps.md,
  72799dea76fafcb9f7b5ecb7fc4a7c8cc463beef: fixed-K same-time velocity clearance.

The overlap formula, block-likelihood tradeoff, quadratic/multiscale bounds,
and common-receiver consequence are derived explicitly above. They diagnose
one concrete attempted bridge; they do not claim failure of the target.
