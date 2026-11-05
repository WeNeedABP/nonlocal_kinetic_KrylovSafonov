# Probe-only microscopic deletion retains its short-duration factor

Date: 2026-10-26. Author: `/root/quantitative_coupling`.
Status: complete conditional auxiliary calculation, self-checked;
separate review requested. No uniform curvature premise is proved.

Complete sources read: LON `linear_original_nearmeeting_20261026.md`,
ONC `original_nearmeeting_crossing_20261026.md`, SPR
`short_probe_residual_cost_20261026.md`, ACF
`fixed_window_additive_crossing_20261026.md`, and RSG
`randomized_supconvolution_initial_gap_20261026.md`.

The full original source laws and their gap/Gamma budgets are retained.
Only the sampled short probe uses a microscopic kernel cutoff. Therefore
its consistency cost is integrated over the probe's duration O(l), not
over the fixed source horizon. This changes the quantitative curvature
benchmark, without supplying the missing regularized observable.

## PDC1. Original observable, source law and truncated probe

Use LON's scalar geometry, original source pair and strict-margin launch
event F_l(A), of probability m_l>=c_*l, with structural launch interval
length H and probe duration at most d_l=l/c. Write the target generator
in ACF's reflected convention as

    A_K = partial_r + v partial_x + L_K.

Let the SAME nonnegative bounded classical observable 0<=g<=1 satisfy
`A_K g=b`, `|b|<=eta`, and retain all original source budgets from ONC4,
with `delta=epsilon_gap+eta*T_star`. In particular, no cutoff error is
added to delta or to the source Gamma budgets.

Write the original kernel as

    K=lambda*nu+J,       J>=0,
    nu(dw)=|w|^(-1-sigma)dw,       0<sigma<2.

For a microscopic radius e>0 define

    J_<e=J 1_(|w|<e),
    K^e=lambda*nu+J 1_(|w|>=e).

This is the actual additive-baseline plus finite-proposal law from SCI;
its exact original ellipticity bounds are retained. Its residual rate
is at most `R_e<=C e^(-sigma)`. The source paths still use K.

All source-law statements have the same actual-approximation scope as
SCI/LON. When starting from a raw target kernel, use a separate source
cutoff kappa<e and its classical consistency error. Fix l and e first,
then make kappa sufficiently small for that individual classical test.
The probe kernel at outer cutoff e is unchanged by this inner cutoff.
Thus the outer e error below is not multiplied by the source horizon;
the ordinary vanishing SCI source-consistency error is still retained.

Suppose the following one-sided second-difference premise holds at every
admitted probe base and for every |w|<e:

    g(r,x,v+w)+g(r,x,v-w)-2g(r,x,v)
                                      >=-M_l |w|^2.       (PDC1.1)

It suffices to impose it on a fixed velocity neighborhood of all alive
probe states and take e below the distance to that neighborhood's edge.
The actual stopping jump and exterior values are retained as in SCI.
No curvature condition is needed at an exterior base after the stop.

Evenness and the stable upper bound give

    L_(J_<e) g >= -C M_l e^(2-sigma).

Consequently the SAME observable along the truncated probe has upper
drift

    A_(K^e) g = b-L_(J_<e)g
                      <=eta+C M_l e^(2-sigma).             (PDC1.2)

This is a direct classical-test calculation. It does not assert that a
sup- or inf-convolution preserves both the curvature and drift premises.

## PDC2. Exact insertion into the original near-meeting comparison

Let P^e denote the law of one sampled truncated probe, conditional on
its launch data and with the original sources unchanged. Let Q denote
the common additive-field probe law used for ACF coarea. The independent
finite-residual proposal clock is suppressed only on [0,d_l], so SPR
gives, for nonnegative stopped observables,

    E_Q G <= exp(R_e*d_l) E_(P^e) G.

The launch record has mass at most m_l. Its initial g value is still
bounded by `delta+C sqrt(m_l*delta/H)` using the ORIGINAL source Gamma.
Optional stopping for PDC1.2 therefore gives

    E_Q[1_launch g(stop)]
      <=exp(R_e*l/c) [delta+C sqrt(m_l*delta/H)
                +(eta+C M_l e^(2-sigma)) (l/c) m_l].       (PDC2.1)

The lower crossing comparison is unchanged: Q is the same additive
common-field law, and its high source is still the full original law.
Combining it with ONC4.3 yields

    9m_l/16 <= C sqrt(m_l*delta/H)
       +exp(C l e^(-sigma)) [delta+C sqrt(m_l*delta/H)
                      +C eta*l*m_l
                      +C M_l e^(2-sigma)*l*m_l].           (PDC2.2)

All constants are structural. The last factor l is essential: this
error occurs only on the sampled probe, whose lifetime is at most l/c.
It must not be replaced by a fixed-horizon source consistency error.

In particular, if

    l e^(-sigma)<=C_0,
    l M_l e^(2-sigma) is sufficiently small,               (PDC2.3)

then the same scalar absorption as ONC5 proves `delta>=c(C_0)*m_l`,
and hence `delta>=c(C_0)*l`. The source term is retained throughout;
`eta<=delta/T_star` and the structural upper bound on l pay it exactly
as in LON4.

## PDC3. The corrected power benchmark

Suppose, conditionally, that the one-sided curvature can be bounded by
`M_l<=C_M l^(-q)` along the same probe scope. Set `e=l^a`. A bounded
suppression factor and a vanishing normalized curvature cost require

    1-a*sigma>=0,
    1-q+a*(2-sigma)>0.                                  (PDC3.1)

For q>=1 such an a exists exactly when `q<2/sigma`; for q<1 any
sufficiently small positive a works. In the interesting cases q>=1,
one can choose

    (q-1)/(2-sigma)<a<=1/sigma.

Thus:

- `M_l=O(l^(-1))` is affordable for every 0<sigma<2.
- `M_l=O(l^(-2))` is affordable when 0<sigma<1, by choosing
  `1/(2-sigma)<a<=1/sigma`.

These are conditional scales, not constructed regularizations. In a
near-extremal contradiction with `delta/l->0`, PDC2.2 would then close.

For a fixed finite curvature constant M, take
`e=B l^(1/sigma)` with fixed B>0. The suppression exponent is bounded,
and the normalized error is `C B^(2-sigma) M l^(2/sigma)`.
Choosing a sufficiently small structural multiple of
`min(1,(1+M)^(-sigma/2))` for l, also respecting all geometric and
microscopic margins, therefore gives the derivative-dependent bound

    delta >= c (1+M)^(-sigma/2).                         (PDC3.2)

The constant depends on the fixed admitted margins but not on M.
This is valid for all 0<sigma<2. Since M is not uniformly controlled,
it is not the target oscillation estimate.

## PDC4. An averaged one-sided budget and the finite-variation variant

Uniform curvature may be replaced by a nonnegative measurable M(r,x,v)
satisfying PDC1.1 pointwise in the relevant scope. Define its ACTUAL
truncated-probe occupation cost

    B_(l,e)=E_(P^e)[1_launch integral_(launch)^stop M(r,Z_r)dr].

Then the last error inside the bracket of PDC2.2 is exactly bounded by
`C e^(2-sigma) B_(l,e)`. In particular, the sufficient averaged premise
is `B_(l,e)<=C m_l*l*M_l`. A bound under an unrelated source law or
under Q alone cannot be substituted without an additional comparison.

When 0<sigma<1, a pure velocity Lipschitz premise
`|g(v+w)-g(v)|<=L_l |w|` instead gives

    |L_(J_<e)g|<=C L_l e^(1-sigma).

Its normalized short-probe cost is `C l L_l e^(1-sigma)`. Thus
`L_l=O(l^(-1))` would be affordable for every sigma<1 and every
positive a<=1/sigma. This uses finite first variation, not a favorable
curvature sign. The same actual-probe occupation qualification applies
to an averaged Lipschitz budget.

## Remaining obligation

No uniformly controlled observable satisfying the needed upper backward
drift AND both original low/high receiving comparisons is constructed
here. RSG explains why generic sup-convolution has the wrong drift and
can raise a low fiber, whereas inf-convolution may destroy the high
trace. Their small-fiber-mean counterexamples are snapshot diagnostics;
the actual PDE might still supply a solution-specific repair.

The useful gain is the sharper short-probe benchmark: for sigma<1 a
curvature budget of order l^(-2), or a Lipschitz budget of order l^(-1),
would suffice in the precise actual-law sense above. Producing that
budget while preserving the original drift and receiving values remains
the substantive unresolved step.
