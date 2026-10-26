# Sharp value and energy rates for the actual steering records

Date: 2026-10-26. Author: `/root/crossing_geometry`.
Status: direct corollaries of separately reviewed sources; author checked.
These are auxiliary estimates, not a resolution of the Holder target.

## SLR0. Frozen inputs and scope

The following complete sources were read and their displayed conclusions
are used with exactly their actual-law and stopping hypotheses:

- OCG: `one_coordinate_geometric_steering_20261026.md`, blob
  `0d7cdbfeb77664d6d9e3ed111b870007e93ef84b`; separate full audit
  `one_coordinate_geometric_steering_audit_20261026.md`, blob
  `2f66f3ea0169456c64a47dbd00616315e726f0dd`.
- FWP: `fixed_window_proximity_20261026.md`, blob
  `93b273ec4bf598c9ff8e1c2d9c026871eccfac9e`; separate full audit
  `fixed_window_proximity_audit_20261026.md`, blob
  `e16254822f0217a0b75a79179c2f50c92bc3d003`.
- RLM: `sharp_single_reset_likelihood_20261026.md`, blob
  `b43f2fa25dced7ab73272ad5b1c5f6265a262265`; its full independent audit
  checks RLM1--8, including the repaired true-submartingale statement.
- RTC: `bounded_total_tag_likelihood_20261026.md`, blob
  `27b90f3edf161462e8d37acca550a2c3ff334d16`; its full independent audit
  checks RTC1--5, including aggregate ratios and overlapping stream counts.

Both steering protocols reset only coordinate 0. Coordinate 1 retains its
original generator under the ACTUAL controlled law, not merely under a
reference law. This allows a better common-U rate than one would get by
transferring its energy through the likelihood. All statements below
concern the full successful record, with no likelihood-cap restriction.

Assume normalized low/high gaps with 0<delta=epsilon+eta T_star<1,
including the actual microscopic generator consistency error in eta.
The delta=0 case follows separately by absolute continuity of every
finite-control law and the original optional-stopping bound.

## SLR1. OCG supports polynomial proximity scales

For OCG set

    A_l=product_preliminary (1+M_k) times (1+M_final).

OCG6 proves a deterministic sum of logarithms of these ratio bounds,
not merely a bound on actual entropy. Consequently there are structural
C,p>0 such that

    A_l<=C l^(-p).                                    (SLR1.1)

The stages are sequential and nonoverlapping. RLM4 gives E_P R^2<=A_l.
The bounded original terminal low gap has expectation <=delta, so

    E_Q f(tau,X_0,V_0)<=sqrt(A_l delta)
                                 <=C sqrt(delta l^(-p)). (SLR1.2)

Coordinate 1's actual terminal high gap and actual original energy remain
bounded by delta and 3delta, respectively, as in OCG7.2. The same
receiving-velocity compensator still costs Cdelta/l. Thus on the SAME
unrestricted successful OCG record,

    E_Q[1_success {f(S,X_1,U)-f(S,X_0,U)}]
       >=c_*-C sqrt(delta l^(-p))-delta-C sqrt(delta/l). (SLR1.3)

In particular take

    l=delta^a,    0<a<min(1,1/p).

Both square-root errors vanish: their powers are (1-ap)/2 and (1-a)/2.
No likelihood cap is necessary, so no new path restriction is introduced
into the spatial comparison problem. RLM5 also gives first-coordinate
total actual energy

    <=C(1+n) sqrt(A_l delta)+2eta T_star,

where n=O(log log(1/l)); it tends to zero at the same polynomial scales.
This strengthens OCG's entropy-only subpolynomial-width conclusion.

## SLR2. FWP gaps and actual energies decay exponentially in log(1/delta)

The FWP preparation uses O(log log(1/l)) tags, and maintenance plus
observation uses at most m+1<=C/l tags. Therefore the deterministic total
tag count is N_l<=C_N/l. The OCG preparation ratio bound, the fixed
maintenance mark radius, and its rate O(l^(-1)log(1/l)) give a structural
polynomial bound for the AGGREGATE addition on the whole construction,

    (j_preparation+j_maintenance+j_observation)/K_0
                                    <=M_l<=C_M l^(-p_0),

for some finite p_0>0. At most one preparation or maintenance stage is
active; observation may overlap maintenance and is included in this sum.
For example p_0 can be enlarged beyond 2+beta d to absorb the harmless
logarithmic factors. Ratios and counts remain uniform in the admitted
microscopic cutoffs.

RTC2 applies directly to these overlapping streams and gives

    E_P R^2<=A_l:=(1+M_l)^(N_l),
    log A_l<=C l^(-1)(1+log(1/l)).                    (SLR2.1)

Put L=log(1/delta) and take l=L^(-a) for any fixed 0<a<1. Then

    log A_l=O(L^a log L)=o(L),
    E_Q f(tau,X_0,V_0)<=sqrt(A_l delta)
                           =exp[-L/2+o(L)].          (SLR2.2)

The actual first-coordinate square identity from RTC4 further gives

    E_Q integral Gamma_(K_0+j)(f)
       <=(1+2N_l)sqrt(4A_l delta/3)+2eta T_star
       =exp[-L/2+o(L)]+O(delta).                     (SLR2.3)

Thus any fixed power of 1/l multiplying this energy or its square root
still tends to zero. In particular the entropy-only restriction a<1/2
for vanishing first-coordinate energy is no longer needed: a<1 suffices.

Coordinate 1 is unchanged, and the final observation hazard is bounded
independently of l. Its common-U squared comparison is Cdelta by FWP7.1.
The same fixed-window successful record consequently satisfies

    E_Q[1_success {f(S,X_1,U)-f(S,X_0,U)}]
        >=c_*-exp[-L/2+o(L)]-delta-C sqrt(delta).      (SLR2.4)

Here |X_0-X_1|<=l, the clock belongs to a fixed positive-length interval,
and success mass is at least c_*>0. This is still a positive LOWER bound
for a signed spatial increment. An upper comparison for that SAME actual
record, using the source-specific information without introducing an
unproved spatial modulus, remains the substantive target bottleneck.

## SLR3. What the likelihood improvement does not prove

These rates do not supply translation compactness of the observation
measures or a uniform spatial modulus of the classical solutions.
They do not identify close positions pointwise. Every source, stopping,
overshoot, admitted-mark and microscopic-limit convention remains the
one stated in OCG/FWP and RLM/RTC. Separate LLM review of the inputs is
additional mathematical scrutiny, not formal verification.
