# Root audit of the complete resolvent scale and posterior energy

Date: 2026-11-09 UTC. Auditor: `/root`.

Frozen source: RSE,
`notes/complete_resolvent_scale_markov_and_posterior_energy.md`,
blob `efc2329ebdb49d3d6bd016154da3709ecf9ffa05`.

Verdict: **CHECKED as a common Markov scale evolution and exact native
information identity.** Root reconstructed all algebra and endpoint
arguments. `/root/native_regularization` independently reported a
complete check with no issue. No independent-copy commutation or spatial
overlap is part of this verdict.

## Positive scale channel and actual path

Adjoining physical time and freezing the true terminal state turns the
time-inhomogeneous common family into a conservative semigroup. The
ordinary resolvent identity then gives
`R_h=R_r[(r/h)Id+(1-r/h)R_h]`. Direct multiplication, using
`R_h R_k=(kR_k-hR_h)/(k-h)`, verifies Chapman--Kolmogorov for the scale
channels. Their logarithmic generator is R_h-Id.

The Poisson clock with intensity ds/s times exp(-e)de has finite expected
total increment h below scale h. Its Laplace exponent is log(1+lambda h).
The ratio of two such transforms is exactly the mixture in RSE9. This
constructs increasing independent physical inspection ages on the same
postbirth path. On compact log-scale intervals the jump rate is one.
Right continuity at physical age zero and absorption at the true cap
give both pathwise scale endpoints.

## Receiving domination and the perspective derivative

The Gamma(2,h) age density differs from Exp(h) by u/h. Before the cap
u<=T-a. At the cap the ratio of the survival probabilities is
1+(T-s)/h. This proves the tagwise domination in RSE12 on the COMPLETE
record, including the cap. It also gives a legitimate common dominating
measure on each compact interval of positive h.

Differentiating the exponential age density gives
`h partial_h mu=mu R_h-mu` in total variation. Applying the bounded
quadratic perspective derivatives yields the receiving square in
RSE14; the cross term uses the incoming conditional tag mean b_h(y).
The receiving value b_h(y') is defined by the preceding domination.
Conditioning instead on the receiving prior separates this square into
the nonnegative channel risk increment and the nonnegative receiving
refit in RSE15. Thus no changed-prior term has disappeared.

At zero mean age, approximate the birth posterior by bounded continuous
estimators in L^2(B). Right continuity of the physical path gives their
loss convergence, and data processing supplies the opposite inequality.
At infinite mean age, the interior mass is at most (T-a)/h, giving
total variation convergence to the true terminal measure. These prove
RSE18--20. The common continuation from ANY complete arrival to T shows
that the selected terminal risk dominates every arrival risk. Evaluating
the original terminal estimator on the selected population bounds that
risk by the original physical budget, without a factor depending on h.

## Entropy endpoints and posterior variation

For the regularized convex binary entropy, the derivative gives the
Bregman divergence with incoming value first and receiving value second.
The second derivatives increase as the regularization is removed, so
the nonnegative integral has the stated monotone limit.

For completeness, entropy endpoint continuity needs more than numerical
convergence of quadratic risks. At zero age, approximate the birth
conditional distribution by continuous estimators clipped to
[epsilon,1-epsilon]. Their bounded continuous logarithmic losses
converge by right continuity. Minimize, then remove clipping; binary
conditional entropy is the infimum of these expected losses. Data
processing gives the reverse endpoint inequality. At infinite age,
total variation coupling and the usual finite-alphabet entropy
continuity bound apply, including a finite total mass. This justifies
the endpoints used in RSE23 also when the original birth is not pure.

The Radon--Nikodym quotient derivative gives
`partial_logh b=c(beta-b)` with c=dnu/dmu. Cauchy--Schwarz against nu,
whose mass equals that of mu, gives RSE25 with precisely the stated
factor. It is an estimate on the actual ordinary prior, not an arbitrary
future copied prior.

## Exact scope

The birth, tag, decoder, source radius, and terminal time are fixed
before h varies. The interior occupation alone is not a probability
resolvent. The scale transition acts on the true physical state. An
additional observation C gives `(mu R_h)C`, not `(mu C)R_h`; it need not
be a Markov evolution on copied observations. RSE supplies a paid exact
native scale energy but no quantitative spatial communication theorem.
