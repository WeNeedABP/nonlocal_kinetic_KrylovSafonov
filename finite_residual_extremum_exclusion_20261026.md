# Near-extremal exclusion for an additive kernel plus finite residual

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary synthesis, self-checked; independent audit pending.
This is a quantitative positive result in d=1. It is not asserted for an
arbitrary infinite-activity state-dependent residual, and it does not by
itself supply the target's full oscillation iteration or approximation
interface.

Complete inputs read:

- FWP, `fixed_window_proximity_20261026.md`, frozen
  `93b273ec4bf598c9ff8e1c2d9c026871eccfac9e`;
- RLM, `sharp_single_reset_likelihood_20261026.md`, frozen
  `b43f2fa25dced7ab73272ad5b1c5f6265a262265`;
- SLR, `steering_likelihood_rates_20261026.md`, frozen
  `d263c16848ce7fe5350c42a29ea1678e6433c9bc`;
- ACF, `fixed_window_additive_crossing_20261026.md`, frozen
  `353c00d074207104a0c98cd6889cec545b47fb1b`;
- SPR, `short_probe_residual_cost_20261026.md`, frozen
  `13ee6e8aff0c8fe5ef695632228688666473af9d`.

## FRE1. Statement and actual-law hypotheses

Use the same bounded classical observable, backward/forward convention,
inner stopping cylinder, and actual jump-law hypotheses as FWP and ACF.
In particular 0<=g<=1 on every sampled state, and along an original
trajectory its drift is b with |b|<=eta. Assume

    K(r,x,v,v+w)=k_add(r,w)+J(r,x,v,w),
    J>=0,        sup_(r,x,v) integral J(r,x,v,w)dw<=R<infinity,

where k_add is increment even, additive in (x,v), and has structural
stable upper and lower bounds. The full K has the target bounds too.
Every original residual jump stays in the source paths. Probes use the
actual additive-plus-finite-jump realization of ACF5/SPR1.

Start two source paths at the same physical time t_star>=1/2, with
|x_i|<=1/2, |v_i|<=1/2, and |x_0-x_1|<=r_0/2. Suppose

    g(start_0)<=epsilon,       1-g(start_1)<=epsilon,
    delta=epsilon+eta T_star in (0,1).

Here r_0 and T_star=65r_0 are the structural constants of FWP. They may
be decreased once, structurally, to meet the additive-noise bound below.
There is a structural constant C_F such that these hypotheses imply

    delta>exp[-C_F(1+R)log(2+R)].                    (FRE1.1)

Equivalently, normalized opposite extrema at these nearby spatial
starts cannot both be that accurate when the residual rate is R. The
statement is a two-source exclusion, not a claim of an arbitrary-point
heat-kernel lower bound or of generic observation-measure regularity.

## FRE2. Maintain proximity and retain a likelihood-capped source law

For 0<l<=l_0, run FWP preparation and maintenance through G+H, H=r_0,
WITHOUT its final observation reset. Let Q_l denote that source law and
P the original pair law. All active reset stages are sequential. The
FWP good event has Q_l-probability at least 11/16 and provides

    |X_0(r)-X_1(r)|<l for all r in [G,G+H],
    |V_i(r)|<3/4, and no common exit before G+H.      (FRE2.1)

The deterministic likelihood estimate in SLR2 applies also after the
observation stream is omitted. RLM4 therefore gives, for the full stopped
likelihood R_l=dQ_l/dP,

    E_P R_l^2<=A_l,
    log A_l<=C_0 l^(-1)[1+log(1/l)].                (FRE2.2)

Take the actual path event B_l={R_l<=16A_l}. Markov's inequality under
Q_l, using E_Q_l R_l=E_P R_l^2<=A_l, gives

    Q_l(B_l^c)<=1/16,
    E_Q_l[1_B_l F]<=16A_l E_P F                    (FRE2.3)

for every nonnegative measurable source-path functional F. Thus the
finite measure mu_l=1_B_l Q_l has mass at most one, and its maintained
proximity event has mass at least 10/16=5/8.

This restriction is made ONLY on the source law. It is not a new source
dynamics, and no stopped martingale identity is applied to it. Given a
source realization sampled from mu_l, the auxiliary probe uses fresh
independent noise and its full original generator. Revealing the entire
source realization, including the cap event, is an independent
enlargement for that probe. It does not change the probe martingale
identity or its stopping-time interpretation relative to the revealed
source curves.

## FRE3. Actual gaps and energies on this same source law

Under P both physical coordinates have their original generators. The
bounded nonnegative gap supermartingale and stopped square identity give
for i=0,1, with gap_0=g and gap_1=1-g,

    E_P sup_(r<=T_star) gap_i(r)
                       <=delta[1+log(1/delta)],
    E_P integral_0^(T_star) Gamma_K(g)(r,X_i,V_i)dr
                       <=3delta.                  (FRE3.1)

All common stopping jumps and possible overshoots are retained, exactly
as in RLM5. The values after a common stop mean the stopped values.
The finite-measure source budgets in ACF1, restricted to [G,G+H], obey
by FRE2.3

    M_i<=16A_l delta[1+log(1/delta)],
    E_i<=48A_l delta.                              (FRE3.2)

The unchanged second coordinate permits sharper bounds, but they are
unnecessary for this quantitative exclusion.

## FRE4. Apply the source-specific crossing estimate

Choose once R_src=3/4, receiving marks in [7/8,15/16] and its reflection,
and additive-field tolerance e_probe=1/64. Then

    c=7/8-1/64-3/4=7/64>0,
    15/16+1/64<1.

Choose r_0 still smaller if necessary so that the additive failure bound
q_Z<=C Lambda H e_probe^(-sigma) in ACF3 is at most 1/8. Also fix a
structural l_0<=r_0/256 small enough for all ACF spatial margins and
`l_0/c<=H/2`.

ACF and SPR apply verbatim to the finite measure mu_l: each expectation
is linear in the source law; its total mass is at most one, so the noise
failure contribution is at most q_Z; and its good mass is at least 5/8.
The same actual low/high receiving trace is compared at the crossing.
Consequently

    5/8 <=1/8+M_1+C sqrt(E_1/H)
          +exp(R l/c)[M_0+C sqrt(E_0/H)+eta l/c].   (FRE4.1)

No spatial modulus of g or of a source/receiving measure occurs here.
In particular, the likelihood cap does not need to preserve any
translation estimate.

## FRE5. An explicit rate-dependent threshold

Set

    l_R=min(l_0,c/(1+R)).

Then exp(R l_R/c)<=e, and a structural C_1 satisfies

    l_R^(-1)[1+log(1/l_R)]
                     <=C_1(1+R)log(2+R).

Thus FRE2.2 implies A_(l_R)<=exp[C_2(1+R)log(2+R)]. Also eta<=delta/T_star.
Substitute FRE3.2 in FRE4.1. Its right side beyond 1/8 is at most

    C_3 { A_(l_R) delta[1+log(1/delta)]
                           +sqrt(A_(l_R) delta)+delta }. (FRE5.1)

The fixed H and T_star have been included in the structural constant.
Choose C_F>C_2 sufficiently large. For every R>=0 and
`0<delta<=exp[-C_F(1+R)log(2+R)]`, the expression FRE5.1 is less than
1/4. Indeed `(1+R)log(2+R)>=log2`, and an exponential with exponent
`-(C_F-C_2)(1+R)log(2+R)` absorbs both the displayed linear logarithmic
factor and all fixed constants. The function delta[1+log(1/delta)] is
increasing on (0,1), so smaller delta only improves this bound.
FRE4.1 would then give 5/8<3/8, a contradiction. This proves FRE1.1.

## FRE6. Why ordinary classical truncation does not close the full class

For a general target kernel, replace its state-dependent residual below
epsilon by the additive baseline. The resulting residual rate has an
upper bound C epsilon^(-sigma). Even if a classical g has a finite
velocity Hessian bound B on the relevant enlarged compact set, the
discarded symmetric increment error is only bounded by

    |(L_K-L_truncated)g|
                          <=C B epsilon^(2-sigma). (FRE6.1)

The sufficient near-extremal threshold supplied by this proof is of
order exp[-C epsilon^(-sigma)log(2+epsilon^(-sigma))]. A polynomial
consistency error such as FRE6.1 is not, by this bound alone, smaller
than that threshold as epsilon tends to zero. Thus the argument does
not justify taking a full-class cutoff limit merely because every
individual classical g has finite derivatives. This is a limitation
of the proved estimates, not a lower bound on the true truncation error
or a counterexample to another approximation scheme.

The exact remaining obligation is a source-specific crossing comparison
that retains the infinite-activity state-dependent residual, or a new
estimate whose quantified error can be paid uniformly in the cutoff.
