# Independent audit: reference-Kato quadratic action and local Holder upgrade

Date: 2026-11-03. Auditor: `/root/alternative_mechanism`.
Verdict: **NO_GAP_FOUND in the explicit additional reference-Kato class
and classical stopped-test convention.** This is not an audit declaring
the unrestricted target solved.

Read completely:

- KQH, `communication_reference_kato_quadratic_holder.md`,
  `e73a5d4ce6ca4801ca17d75a5edf3389830396ff`.
- KQD, `communication_reference_kato_dyadic_holder.md`,
  `5b2b6b9f3c92f63d13b9786ba39c952bc32364d0`.
- QHT, `root_quadratic_reference_classical_holder.md`,
  `a86f8a70fe0223cbfd48a9afce1f98c7caff8ee5`.
- QHD, `root_local_dyadic_additive_holder_upgrade.md`,
  `d9d72ba92d94f6f17b1a8e6c1a011084a4dd6b5c`.

## 1. Uniform restart Kato control is used in the correct measure

The extra premise is a supremum over ALL deterministic reference
starting times and phases of the reference occupation action. It is
not a single-law expectation. Conditioning at each intermediate
reference time supplies exactly the restart bound needed for the
ordered-time induction

    E_R A_h^n <= n! kappa(h)^n.

Nonnegative truncation and monotone convergence cover unbounded b.
The geometric exponential-moment estimate follows when c kappa(h)<1.
Subdivision and the SAME uniform restart bound give every fixed
exponential action moment on a finite horizon. Null-base changes
are harmless only after the stated additive occupation absolute
continuity is used; the candidate does not assume arbitrary rough
laws avoid null sets.

## 2. The random-clock likelihood estimate is exact

With theta=k/a, direct compensated-logarithm algebra gives

 Z_tau^p=Ecal_(2p,tau)^(1/2)
   exp((1/2)int[theta^(2p)-1-2p(theta-1)]a dnu dt).

The factor one half and the power 2p are correct. On the fixed
positive coefficient-ratio interval the drift is nonnegative and
bounded by C_p A_h. Cauchy--Schwarz, followed by the nonnegative
local-exponential supermartingale bound, therefore gives

    E_R Z_tau^p <=(E_R exp(C_p A_h))^(1/2).

This retains the random clock inside its expectation. The Kato
exponential moments then give uniform integrability of the stopped
densities. The compensated log integrand has finite quadratic clock
and finite Taylor drift, proving a strictly positive finite density
and finite-horizon equivalence.

The small-mark drift correction is absolutely integrable jointly
in time and marks by Cauchy--Schwarz against |w|^2 and A_h. Evenness
then makes it zero. The new law has the literal full row k and the
same backward path identity X'=-V, with no continuous martingale.
This is a genuine characteristic realization, not a cutoff limit.

For short intervals, the L2 density bound and E_R A_h^2<=2 kappa(h)^2
correctly give E_P A_h<=C kappa(h). That change of expectation is
indispensable and has been paid. Under P the compensated log has
finite L2 clock; its expectation vanishes, and the stated entropy
formula follows. Pinsker gives the short small-action estimate.
The trivial probability bound covers the complementary action range
without a B-dependent restriction on the comparison horizon.

## 3. Local classical comparison and the analytic upgrade

Full path equivalence gives endpoint and occupation absolute
continuity. Thus the original a.e. equation, Borel representative
repairs, essential norms and own-stopped occupation are used legally.
QHT's fixed phase cutoff has collision error supported on marks
larger than a fixed margin and bounded by CM. Its true exit has
probability O(h) under the original full upper row. The real exit
time and overshooting velocity are retained before the stopped
payoff is compared with the nominal cutoff payoff.

This gives the Kato approximation error

    C(M+H)h+C M sqrt(B) h^(theta/2)

without an original-profile derivative in the final constant.
The backward additive reference is the SAME profile at all times,
states and durations, so QHD's adjacent-time composition is valid.

I independently reconstructed QHD's weighted derivative tail.
The normalized bounded-mark exponent has uniformly polynomially
bounded derivatives, while its characteristic function decays
exponentially in a positive power of frequency. Its density has
uniform Schwartz seminorms. The independent finite large-mark
endpoint has every moment p<sigma. Convolution therefore supplies
weighted L1 gradient bounds for each such p. The initial velocity
derivative includes the induced position shift h(v-v'), which
has exactly the same h^(-1/sigma) scaling.

Outside the larger retained phase ball, normalized displacement is
at least c h^(-1/sigma). The weighted gradient estimate therefore
pays the derivative tail with the extra h^(p/sigma). Taking
(theta/2)sigma<p<sigma makes that error smaller than the local
h^(theta/2) approximation. The two phase-direction dyadic sums yield

    beta_v=theta sigma/2,
    beta_x=theta sigma/[2(1+sigma)].

The time comparison keeps the incoming bounded ballistic position
term h^beta_x. The velocity and integrated-noise terms have exponent
theta/2, so beta_x is the final Euclidean exponent. All geometric
margins and short horizons in this application are fixed structural
ones, as required by the local smoothing argument.

## 4. The unbounded-action example and mixed-norm premise check

For the displayed soft mark cutoff, direct radial integration gives

 b(v)=epsilon^2 |S^(d-1)|
       [|v|^(-p)/(2gamma-sigma)+(|v|^(-p)-1)/sigma]

at 0<|v|<1. Thus its instantaneous quadratic density is unbounded.
Its L1 mark discrepancy diverges when gamma<=sigma, while its
quadratic density is finite when 2gamma>sigma. Under the additive
reference, splitting the velocity integral at radius r^(1/sigma)
gives a uniform r^(-p/sigma) bound when p<d. Time integration is
finite when p<sigma, exactly as assumed. The choice p=sigma/2 and
gamma=3sigma/4 is valid in every d>=1 and 0<sigma<2. Extending the
row by the reference outside Q only decreases b. The likelihood
construction supplies an actual law even from v=0.

The mixed-norm exponent uses the correct kinetic density dimension
D=d(1+2/sigma). Spatial Holder gives the kernel factor r^(-D/p),
and time Holder is integrable precisely when
1-1/q-D/p>0. The supremum over starting phases is preserved by the
uniform additive density bound and translation invariance of its
norm. The resulting B and theta can therefore be inserted in KQD.

## 5. Scope of the supported theorem

The proved final exponent is theta sigma/[2(1+sigma)], with a
constant C(d,sigma,lambda,Lambda,theta)(1+sqrt(B))(M+H), in the exact
retained final cylinder. The fixed-reference Kato premise and its
uniform restart quantifier are essential. They are not consequences
of increment-even ellipticity, original profile fidelity, or a
single expected action budget. No unrestricted-target conclusion
has been inferred from this proper-class theorem.
