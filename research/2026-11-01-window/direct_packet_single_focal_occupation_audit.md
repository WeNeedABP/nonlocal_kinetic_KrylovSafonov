# Independent audit and robust extensions of single-focal occupation

Date: 2026-11-01. Auditor: `/root/direct_route/audit_ock`.
Candidate: `direct_packet_single_focal_occupation.md`, blob
`301aa286b2b6ea6ab6e046f3026e60701b949876`.
The inherited PTC source
`../2026-10-28-continuation/source_power_terminal_projection_concentration.md`
was read in full. The reset proof is independently reconstructed in
`direct_packet_spatial_reset_gain.md`, blob
`5e99708e729dcac0a5957bb1fa62d98b72c9023b`.

Verdict: **PASS for SFO1--6 under the stated dense-packet hypotheses and
the inherited PTC concentration input.** The occupation conclusion is
correctly restricted to d=1. No material gap was found. The extensions
in Sections 5--6 below are new deductions from the audited reset bound,
not assertions that the candidate already contains them.

## 1. The conserved frequency and all-history coercivity are exact

At physical time s, backward free motion obeys d eta/ds=-xi. Thus
zeta=eta+(s-tau)xi is constant on each flight. The change at a write
(n,m) is precisely m+(s-tau)n. The source support hypothesis therefore
conserves zeta for every accepted history, and taking total variation
of the signed packet retains that support.

Starting from (t,xi,0), its value is (t-tau)xi. Set
L=T+|tau|, which is positive and bounds both all flight lengths and
|s-tau| for s in [0,t]. On each flight project onto zeta/|zeta|. Either
the projected spatial slope is at most |zeta|/(2L), so the projected
velocity phase stays at least |zeta|/2, or the affine slope is large
enough to give the displayed coercive lower bound. This proves SFO6
without a bound on any individual spatial or velocity frequency.

For n accepted events, convexity of h^(1+sigma) gives the denominator
(n+1)^sigma after summing the flight lengths. Different histories can
have entirely different frequencies; the coercive bound holds for each
of them before integration and does not swap an optimizing frequency
choice with a Fourier-measure integral.

## 2. Killing removal and accepted-count optimization are legitimate

The accepted event probability before the next death or the horizon is
at most q, giving the geometric count tail q^n. Removing death replaces
the trajectory weight by an accepted-only trajectory measure times
exp(-integral death_rate). This is justified first after frequency and
finite-count localization. An unrestricted accepted-only process could
explode, but no such existence assertion is needed for histories with
at most n events. Each such history has finitely many finite states and
is covered by the localization limit.

Combining the coercive hazard with the count tail and optimizing the
integer cutoff gives an exponential in

    (1-q)a0^(1/(1+sigma)) t (|zeta|/L)^(sigma/(1+sigma)).

Small values of this expression are covered by increasing a fixed
prefactor. For t>=a and tau in a bounded set the result is the uniform
off-focus bound SFO2. At the focus itself no positive decay exponent
is supplied; using |f|<=1 there is essential.

## 3. The singular-measure Fourier energy estimate needs no density

PTC5 supplies a uniform spatial concentration exponent beta>0 for the
actual stable kinetic law on t in [a,T]. Its hypotheses include the
actual predictable stable bounds, increment evenness, no continuous
velocity martingale, zero symmetric-truncation drift, and X'=V. The
candidate retains these hypotheses. The use here is of this inherited
theorem, not a new proof of its original selected-jump input.

The Gaussian estimate follows by Fubini for any probability measure mu:

    integral exp(-xi^2/R^2)|mu_hat(xi)|^2 dxi
       =sqrt(pi) R integral exp(-R^2(x-y)^2/4)mu(dx)mu(dy).

Fubini is valid because the Gaussian is integrable and the two measures
are finite. A ball of radius 1/R and dyadic spatial annuli then give a
bound C R^(1-beta); the Gaussian tail beyond distance one is harmless.
This derivation remains valid when mu is singular.

The candidate applies PTC to the actual positive majorant law supplied
by PPM. One can alternatively apply PTC directly to the original actual
law and obtain its Fourier shell bound without invoking existence of an
additional physical majorant law. Off-focus decay still follows from
the positive frequency majorant. This alternative is sufficient for the
whole occupation proof and avoids any extra existence input.

## 4. Focal-strip integration and the Sobolev conclusion

In d=1 the shell has length O(R). Put rho=sigma/(1+sigma) and
delta_R=R^(-1)(K log R)^(1/rho). On the strip |t-tau|<=delta_R,
the PTC shell bound gives C delta_R R^(1-beta). Outside it, changing
variables u=R|t-tau| in the pointwise exponential bound gives

    C integral_((K log R)^(1/rho))^infinity exp(-c u^rho)du.

This is at most C R^(-beta) for sufficiently large structural K. The
polynomial factor from the incomplete gamma tail is absorbed by increasing
K. The same strip estimate holds if the strip covers the whole time
interval, since its actual length is still at most 2 delta_R.

Thus the stated shell gain R^(-beta)(1+log R)^(1/rho) is correct.
Dyadic summation with weight R^(2b) converges for 2b<beta; bounded
frequencies use |f|<=1. Plancherel on time and space then supplies an
actual L2([a,T];H^b) density. It is not assumed in the Gaussian estimate.
Indeed SFO2 itself gives smooth spatial densities at every nonfocal
terminal time. It allows a singular marginal at the one focal time.

In dimension d, the same PTC argument only gives R^(d-beta) per time
and R^(d-1-beta) after the focal strip. The d=1 restriction on the
occupation gain is therefore justified and must not be dropped.

## 5. New robust extension: bounded oblique writes preserve the gain

Exact conservation can be weakened. Assume, for one fixed tau,

    |m+(s-tau)n|<=L_0

on every per-mark variation support, with finite L_0. Spatial frequencies
n can still be arbitrarily large and dense. Set zeta_0=(t-tau)xi and
Z=|zeta_0|. To enter |zeta|<Z/2 requires total displacement at least
Z/2, hence at least ceil(Z/(2L_0)) accepted events. Its probability is
at most q to that power.

On the complement, each flight has its own constant zeta_j with
|zeta_j|>=Z/2. The proof of SFO6 applies to that flight with the same
L=T+|tau|. Repeating the kill/count optimization yields

    |f(t,xi,0)|
      <=q^(ceil(Z/(2L_0)))+C exp(-c Z^rho),
    Z=|(t-tau)xi|,             t in [a,T].             (SFA1)

For L_0=0 use the exact conserved-frequency estimate. For finite L_0
the first term is exponentially small in Z and can be absorbed into
a larger C exp(-c' Z^rho), using the trivial bound one at small Z.
Therefore SFO3--4 remain valid, with constants also depending on L_0.

This is an all-orders, genuinely mark-dependent class with unbounded
dense spatial writes and a bounded thickness around one oblique Fourier
plane. It is broader than exact single-focus support. No assertion is
made for a union of unrelated focal planes with uncontrolled oblique
increments.

## 6. New robust extension: an oblique gamma moment gives a power gain

More generally, for gamma>0 assume the uniform per-mark moment

    L_gamma=sup_(s,w) integral |m+(s-tau)n|^gamma
                                        mu_(s,w)(dn,dm)<infinity.

Write theta=M_gamma/a0 with M_gamma=L_gamma. The unconditional moment
of the next accepted oblique increment, counted as zero if death or
the horizon occurs first, is at most theta. To see this, its weighted
rate is at most theta lambda and its first-event density contains
exp(-integral lambda). One does not divide by the possibly tiny
accepted probability. For the i-th accepted increment L_i, SRG2 gives

    E[|L_i|^gamma 1_(N>=i)]<=theta q^(i-1).

Subadditivity for gamma<=1 and Minkowski for gamma>=1 therefore yield

    E(sum_(i<=N)|L_i|)^gamma <=theta C_(q,gamma),
    C_(q,gamma)=1/(1-q),                      0<gamma<=1,
    C_(q,gamma)=(1-q^(1/gamma))^(-gamma),      gamma>=1.

Markov's inequality bounds entry into |zeta|<Z/2 by
2^gamma theta C_(q,gamma) Z^(-gamma). On its complement use the same
flight coercivity as in Section 5. Thus

    |f(t,xi,0)|
       <=min(1,C exp(-c Z^rho)+C_gamma Z^(-gamma)),
    Z=|(t-tau)xi|.                                    (SFA2)

All constants are uniform for t in [a,T], tau in a bounded interval,
and a uniformly bounded L_gamma. Both n and m may individually be
unbounded, and the per-mark Fourier measures may be arbitrarily dense.

Now assume d=1 and gamma>1/2, and reduce the inherited beta if needed
to 0<beta<1. On the shell R<=|xi|<=2R use PTC inside the strip

    |t-tau|<=delta_0,
    delta_0=R^(-1+beta/(2gamma)).

Its contribution is at most

    C delta_0 R^(1-beta)
                        =C R^(-beta(1-1/(2gamma))).

Outside this strip, square SFA2 using (a+b)^2<=2a^2+2b^2. The polynomial
contribution is bounded by

    C R^(1-2gamma) integral_(delta_0)^infinity u^(-2gamma)du
       =C R^(1-2gamma) delta_0^(1-2gamma)/(2gamma-1)
       =C R^(-beta(1-1/(2gamma))).

The exponential contribution is smaller than every inverse power of R,
since R delta_0=R^(beta/(2gamma)). Enlarging constants covers bounded
R and focal strips that contain the whole time interval. We obtain

    integral_a^T integral_(R<=|xi|<=2R)|f(t,xi,0)|^2 dxi dt
       <=C R^(-beta_eff),
    beta_eff=beta(1-1/(2gamma))>0.                    (SFA3)

Hence the spatial occupation density belongs to L2([a,T];H^b(R)) for
every 0<=b<beta_eff/2. This proves the proposed robust single-focus
occupation gain. The calculation needs gamma>1/2: at the endpoint the
outer time integral is logarithmic and supplies no positive shell power
by this argument. No optimality assertion for that threshold is made.

## 7. Version and inherited-result reconciliation

The author subsequently supplied candidate version
`6705132e55f1e68d9babb958f7ca9c92d31987f6`. It applies PTC directly
to the original law as described in Section 3 and adds an explicit
reconciliation with the inherited exact single-focal Holder theorem
`focal_kernel_exact_holder.md`, blob
`b76783d4bd6fa256cbd3e6757b4735d948f180ff`.
The complete updated SFO text was inspected; the core coercive-hazard,
focal-strip, and Sobolev proofs are unchanged and the PASS verdict
continues to apply. This audit does not independently re-audit that
inherited Holder theorem.

Accordingly, exact single-focus SFO is a quantitative across-focus
occupation estimate, not a newly solved Holder regime. Sections 5--6
above concern controlled oblique defects and remain separate deductions
beyond exact focal support. Neither they nor the reset gate settle the
unrestricted measurable-kernel Holder target.
